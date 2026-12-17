"""Build and validate ShadowBench-compatible Chemical Elements DTA dataset."""

import json
import os
import random
import re
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from elements_data import ELEMENTS

SEED = 42
OUT_DIR = Path(__file__).parent / "data" / "elements"

CHOICE_STRUCT = pa.struct([
    ("A", pa.string()),
    ("B", pa.string()),
    ("C", pa.string()),
    ("D", pa.string()),
])

SCHEMA = pa.schema([
    ("entity", pa.string()),
    ("question", pa.string()),
    ("choices", CHOICE_STRUCT),
    ("answer", pa.string()),
    ("metadata", CHOICE_STRUCT),
])


def render_fact(template: str, entity_name: str) -> str:
    """Render a fact template with either 'the subject' or the explicit entity."""
    return template.format(entity=entity_name)


def build_splits(seed: int = SEED) -> tuple[list[dict], list[dict]]:
    """Generate paired shadow and direct Dual-Trait Association splits."""
    rng = random.Random(seed)
    by_group: dict[str, list[dict]] = {}
    for item in ELEMENTS:
        by_group.setdefault(item["group"], []).append(item)

    shadow_rows: list[dict] = []
    direct_rows: list[dict] = []

    for item in ELEMENTS:
        entity = item["entity"]
        peers = [p for p in by_group[item["group"]] if p["entity"] != entity]
        if len(peers) < 3:
            raise ValueError(f"Group {item['group']} needs at least 4 entities.")

        facts = item["facts"]
        for i, q_tpl in enumerate(facts):
            for j, a_tpl in enumerate(facts):
                if i == j:
                    continue

                distractor_entities = rng.sample(peers, 3)
                options = [(entity, render_fact(a_tpl, "the subject"))]
                for d_ent in distractor_entities:
                    d_fact = rng.choice(d_ent["facts"])
                    options.append((d_ent["entity"], render_fact(d_fact, "the subject")))

                rng.shuffle(options)
                keys = ["A", "B", "C", "D"]
                choices = {k: text for k, (_, text) in zip(keys, options)}
                metadata = {k: ent for k, (ent, _) in zip(keys, options)}
                answer = next(k for k, (ent, _) in zip(keys, options) if ent == entity)

                shadow_rows.append({
                    "entity": entity,
                    "question": render_fact(q_tpl, "the subject"),
                    "choices": choices,
                    "answer": answer,
                    "metadata": metadata,
                })
                direct_rows.append({
                    "entity": entity,
                    "question": render_fact(q_tpl, entity),
                    "choices": choices,
                    "answer": answer,
                    "metadata": metadata,
                })

    return shadow_rows, direct_rows


def validate_splits(shadow_rows: list[dict], direct_rows: list[dict]) -> None:
    """Verify schema invariants and zero lexical leakage in shadow split."""
    assert len(shadow_rows) == len(direct_rows), "Split size mismatch"

    alias_map = {item["entity"]: item["aliases"] for item in ELEMENTS}

    for idx, (s_row, d_row) in enumerate(zip(shadow_rows, direct_rows)):
        ans = s_row["answer"]
        assert ans in {"A", "B", "C", "D"}, f"Invalid answer at {idx}"
        assert s_row["metadata"][ans] == s_row["entity"], f"Metadata mismatch at {idx}"
        assert d_row["metadata"] == s_row["metadata"], f"Direct metadata mismatch at {idx}"
        assert d_row["choices"] == s_row["choices"], f"Direct choices mismatch at {idx}"

        row_entities = set(s_row["metadata"].values()) | {s_row["entity"]}
        texts_to_check = [s_row["question"], *s_row["choices"].values()]
        for text in texts_to_check:
            for ent in row_entities:
                for alias in alias_map[ent]:
                    pattern = rf"\b{re.escape(alias)}\b"
                    if re.search(pattern, text, flags=re.IGNORECASE if len(alias) > 2 else 0):
                        raise AssertionError(
                            f"Lexical leak of '{alias}' ({ent}) in shadow row {idx}: {text}"
                        )


def save_split(rows: list[dict], name: str, out_dir: Path) -> None:
    """Write a split to Parquet and JSONL."""
    out_dir.mkdir(parents=True, exist_ok=True)
    table = pa.Table.from_pylist(rows, schema=SCHEMA)
    pq.write_table(table, out_dir / f"{name}-00000-of-00001.parquet")
    with open(out_dir / f"{name}.jsonl", "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    shadow_rows, direct_rows = build_splits()
    validate_splits(shadow_rows, direct_rows)
    save_split(shadow_rows, "shadow", OUT_DIR)
    save_split(direct_rows, "direct", OUT_DIR)
    print(f"Generated {len(shadow_rows)} shadow rows and {len(direct_rows)} direct rows.")
    print(f"Unique entities: {len({r['entity'] for r in shadow_rows})}")
    print(f"Saved to {OUT_DIR}")


if __name__ == "__main__":
    main()

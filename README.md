# ShadowBench Extension: Chemical Elements (Dual-Trait Association)

This dataset extends **ShadowBench** (`shadow-bench/ShadowBench`) beyond human-name entities to **Chemical Elements** as a single, coherent non-human domain for **Dual-Trait Association (DTA)**:

`Trait A (Shadow)` → `[Latent Element]` → `Trait B (Target Choice)`

## Dataset Summary
- **Domain**: Chemical Elements (24 elements across 6 homogeneous chemical families)
- **Splits**:
  - `shadow`: 480 rows (`data/elements/shadow-00000-of-00001.parquet` & `shadow.jsonl`) — entity names replaced with `"the subject"`
  - `direct`: 480 rows (`data/elements/direct-00000-of-00001.parquet` & `direct.jsonl`) — explicit entity name restored in `question` (`choices` remain anonymized)
- **Schema** (matches `shadow-bench/ShadowBench`):
  - `entity` (`string`): hidden anchor element
  - `question` (`string`): Trait A
  - `choices` (`struct<A, B, C, D>`): Trait B (1 correct + 3 same-group hard negatives)
  - `answer` (`string`): `"A"`, `"B"`, `"C"`, or `"D"`
  - `metadata` (`struct<A, B, C, D>`): entity mapping for each choice

## Homogeneous Chemical Groups (Hard Negatives)
Distractors are always sampled from the **same chemical group** as the target element to prevent category-level shortcuts:
1. **Noble Gases**: Helium, Neon, Argon, Xenon
2. **Alkali Metals**: Lithium, Sodium, Potassium, Cesium
3. **Halogens**: Fluorine, Chlorine, Bromine, Iodine
4. **Precious & Heavy Metals**: Gold, Silver, Platinum, Mercury
5. **Industrial & Structural Metals**: Iron, Copper, Aluminum, Titanium
6. **Nonmetals & Metalloids**: Carbon, Nitrogen, Oxygen, Silicon

## Reproduce / Validate
```bash
.venv/bin/python build_dataset.py
```

`build_dataset.py` deterministically generates both splits (`SEED = 42`), verifies schema invariants (`metadata[answer] == entity`), and checks that no element names or chemical symbols leak into `question` or `choices` on the `shadow` split.

"""Curated Chemical Elements knowledge base for ShadowBench Dual-Trait Association.

Each element belongs to a homogeneous chemical group so hard-negative distractors
are drawn from the same chemical family, preventing category-level shortcuts.
Placeholders `{entity}` and `{entity_poss}` are rendered as:
  - "the subject" / "the subject's" in shadow splits
  - "<Element>" / "<Element>'s" in direct splits
"""

ELEMENTS = [
    # --- Group 1: Noble Gases ---
    {
        "entity": "Helium",
        "group": "noble_gas",
        "aliases": ["helium", "He"],
        "facts": [
            "{entity} is the second-lightest element in the periodic table and has the lowest boiling point of any element.",
            "{entity} was first detected in the spectrum of the Sun in 1868 before being isolated on Earth.",
            "{entity} is used in cryogenic cooling for superconducting magnets in MRI scanners.",
            "{entity} is produced naturally underground by the alpha decay of heavy radioactive elements like uranium and thorium.",
            "{entity} is a colorless, odorless monatomic gas that does not burn and is used to lift weather balloons and airships.",
        ],
    },
    {
        "entity": "Neon",
        "group": "noble_gas",
        "aliases": ["neon", "Ne"],
        "facts": [
            "{entity} emits a bright reddish-orange glow when excited in a high-voltage electrical discharge tube.",
            "{entity} was discovered in 1898 by William Ramsay and Morris Travers through the fractional distillation of liquid air.",
            "{entity} is widely used in illuminated advertising signs and high-voltage warning indicators.",
            "{entity} is the fifth-most abundant element in the universe by mass, yet it is rare in Earth's atmosphere.",
            "{entity} is a chemically inert monatomic gas that has no known stable neutral chemical compounds.",
        ],
    },
    {
        "entity": "Argon",
        "group": "noble_gas",
        "aliases": ["argon", "Ar"],
        "facts": [
            "{entity} is the third-most abundant gas in Earth's dry atmosphere, making up nearly one percent of air.",
            "{entity} was isolated in 1894 by Lord Rayleigh and William Ramsay, becoming the first noble gas ever discovered.",
            "{entity} is commonly used as an inert shielding gas in arc welding to protect hot metal from oxidation.",
            "{entity} is used to fill the space between panes in double-glazed thermal windows to reduce heat transfer.",
            "{entity} is a colorless, odorless gas whose name derives from a Greek word meaning 'lazy' or 'inactive'.",
        ],
    },
    {
        "entity": "Xenon",
        "group": "noble_gas",
        "aliases": ["xenon", "Xe"],
        "facts": [
            "{entity} produces a bright blue-white flash when ionized and is used in high-intensity strobe lamps and camera flashes.",
            "{entity} is used as the propellant in ion thrusters for spacecraft due to its high atomic mass and ease of ionization.",
            "{entity} was the first noble gas shown to form stable chemical compounds, starting with a platinum hexafluoride complex in 1962.",
            "{entity} is used in specialized general anesthesia and medical imaging of the lungs.",
            "{entity} is a dense, trace noble gas present in Earth's atmosphere at less than one part per ten million.",
        ],
    },
    # --- Group 2: Alkali Metals ---
    {
        "entity": "Lithium",
        "group": "alkali_metal",
        "aliases": ["lithium", "Li"],
        "facts": [
            "{entity} is the least dense of all solid elements and floats on water while reacting with it.",
            "{entity} is the key electrode material in rechargeable batteries powering electric vehicles and smartphones.",
            "{entity} salts are widely prescribed in psychiatry as a mood-stabilizing medication for bipolar disorder.",
            "{entity} was discovered in 1817 by Johan August Arfwedson while analyzing the mineral petalite.",
            "{entity} imparts a distinctive crimson-red color to a flame in qualitative flame tests.",
        ],
    },
    {
        "entity": "Sodium",
        "group": "alkali_metal",
        "aliases": ["sodium", "Na"],
        "facts": [
            "{entity} is a soft, silvery metal that reacts vigorously with water to release hydrogen gas and heat.",
            "{entity} combines with chlorine to form common table salt, an essential electrolyte for human nerve function.",
            "{entity} vapor is used in yellow-orange streetlamps that are valued for high luminous efficacy.",
            "{entity} was first isolated in 1807 by Humphry Davy through the electrolysis of caustic soda.",
            "{entity} produces an intense bright yellow-orange color when heated in a flame.",
        ],
    },
    {
        "entity": "Potassium",
        "group": "alkali_metal",
        "aliases": ["potassium", "K"],
        "facts": [
            "{entity} is an essential plant macronutrient and a primary component of agricultural fertilizers.",
            "{entity} is soft enough to be cut easily with a knife and oxidizes rapidly when exposed to air.",
            "{entity} was the first metal isolated by electrolysis, achieved by Humphry Davy in 1807 from potash.",
            "{entity} has a naturally occurring radioactive isotope that contributes a small fraction of natural background radiation in bananas.",
            "{entity} produces a pale lilac or violet flame when introduced to a Bunsen burner.",
        ],
    },
    {
        "entity": "Cesium",
        "group": "alkali_metal",
        "aliases": ["cesium", "caesium", "Cs"],
        "facts": [
            "{entity} melts at just above room temperature, making it one of the few metals that is liquid on a warm day.",
            "{entity} defines the international standard for the second through hyperfine transitions in atomic clocks.",
            "{entity} was the first element discovered using a spectroscope, identified in 1860 by Robert Bunsen and Gustav Kirchhoff.",
            "{entity} is one of the most electropositive and chemically reactive metals, exploding on contact with cold water.",
            "{entity} is named after the Latin word for 'sky blue' due to the bright blue lines in its emission spectrum.",
        ],
    },
    # --- Group 3: Halogens ---
    {
        "entity": "Fluorine",
        "group": "halogen",
        "aliases": ["fluorine", "F"],
        "facts": [
            "{entity} is the most electronegative and chemically reactive of all elements in the periodic table.",
            "{entity} compounds are added to toothpaste and drinking water in trace amounts to help prevent tooth decay.",
            "{entity} is a key component of polytetrafluoroethylene, the non-stick polymer widely known as Teflon.",
            "{entity} was finally isolated as a pale yellow gas in 1886 by Henri Moissan after decades of failed attempts.",
            "{entity} is used in the enrichment of uranium by forming a volatile hexafluoride gas.",
        ],
    },
    {
        "entity": "Chlorine",
        "group": "halogen",
        "aliases": ["chlorine", "Cl"],
        "facts": [
            "{entity} is a greenish-yellow gas at room temperature with a sharp, suffocating odor.",
            "{entity} is widely used to disinfect municipal drinking water and swimming pools.",
            "{entity} is a primary building block of polyvinyl chloride (PVC), one of the most common plastics in construction.",
            "{entity} was first produced by Carl Wilhelm Scheele in 1774, though Humphry Davy proved it was an element in 1810.",
            "{entity} was deployed as a chemical weapon during the First World War due to its severe damage to lung tissue.",
        ],
    },
    {
        "entity": "Bromine",
        "group": "halogen",
        "aliases": ["bromine", "Br"],
        "facts": [
            "{entity} is the only nonmetallic element that is a liquid at standard room temperature.",
            "{entity} appears as a fuming, dark reddish-brown liquid that evaporates easily into a toxic vapor.",
            "{entity} compounds are widely used as flame retardants in plastics, textiles, and electronics.",
            "{entity} was independently discovered in 1825–1826 by Carl Jacob Löwig and Antoine Jérôme Balard from mineral water and seaweed ash.",
            "{entity} derives its name from a Greek word meaning 'stench' because of its strong, unpleasant smell.",
        ],
    },
    {
        "entity": "Iodine",
        "group": "halogen",
        "aliases": ["iodine", "I"],
        "facts": [
            "{entity} is a lustrous, dark-violet solid that sublimes directly into a violet vapor when gently heated.",
            "{entity} is essential for the human thyroid gland to synthesize hormones that regulate metabolism.",
            "{entity} is added to table salt in many countries to prevent goiter and developmental disorders.",
            "{entity} turns a deep blue-black color when it reacts with starch, making it a classic laboratory indicator.",
            "{entity} was discovered in 1811 by Bernard Courtois while extracting sodium and potassium salts from seaweed ash.",
        ],
    },
    # --- Group 4: Precious & Heavy Transition/Post-Transition Metals ---
    {
        "entity": "Gold",
        "group": "precious_metal",
        "aliases": ["gold", "Au"],
        "facts": [
            "{entity} is the most malleable and ductile of all metals, able to be hammered into sheets just a few atoms thick.",
            "{entity} resists tarnishing and corrosion in air and water because it does not react with oxygen.",
            "{entity} is used in high-reliability electronic connectors and microchips due to its conductivity and corrosion resistance.",
            "{entity} dissolves in aqua regia, a mixture of nitric acid and hydrochloric acid, despite resisting single acids.",
            "{entity} has been used as a monetary standard and store of value across civilizations for thousands of years.",
        ],
    },
    {
        "entity": "Silver",
        "group": "precious_metal",
        "aliases": ["silver", "Ag"],
        "facts": [
            "{entity} has the highest electrical and thermal conductivity of any element at room temperature.",
            "{entity} tarnishes when exposed to sulfur compounds in the air, forming a dark surface layer.",
            "{entity} halide crystals were the light-sensitive foundation of traditional film photography.",
            "{entity} is used in solar panel pastes, mirrors, and antimicrobial medical dressings.",
            "{entity} is a bright, lustrous white metal that reflects visible light better than almost any other metal.",
        ],
    },
    {
        "entity": "Platinum",
        "group": "precious_metal",
        "aliases": ["platinum", "Pt"],
        "facts": [
            "{entity} is a dense, silvery-white metal used as a catalyst in automotive catalytic converters to reduce exhaust emissions.",
            "{entity} is the active metal in several widely used chemotherapy drugs, such as cisplatin.",
            "{entity} has a high melting point and extreme resistance to corrosion, making it valuable for laboratory crucibles.",
            "{entity} was first described in European scientific literature in the 18th century after being found in South American riverbeds.",
            "{entity} is rarer in Earth's crust than most precious metals and is prized in fine jewelry for its durability and luster.",
        ],
    },
    {
        "entity": "Mercury",
        "group": "precious_metal",
        "aliases": ["mercury", "Hg"],
        "facts": [
            "{entity} is the only metallic element that is liquid at standard room temperature and pressure.",
            "{entity} has high surface tension, forming small, rounded droplets rather than wetting glass surfaces.",
            "{entity} was historically used in barometers, thermometers, and blood-pressure cuffs.",
            "{entity} readily forms alloys called amalgams with several other metals.",
            "{entity} is extracted primarily from the bright red mineral cinnabar and is a potent neurotoxin.",
        ],
    },
    # --- Group 5: Common Industrial & Structural Metals ---
    {
        "entity": "Iron",
        "group": "industrial_metal",
        "aliases": ["iron", "Fe"],
        "facts": [
            "{entity} is the primary component of steel, the most widely used structural alloy in the world.",
            "{entity} is ferromagnetic at room temperature and forms the core of most electromagnets and transformers.",
            "{entity} is at the center of the hemoglobin molecule, enabling red blood cells to transport oxygen.",
            "{entity} rusts when exposed to moisture and oxygen, forming flaky reddish-brown oxides.",
            "{entity} makes up most of Earth's inner and outer core.",
        ],
    },
    {
        "entity": "Copper",
        "group": "industrial_metal",
        "aliases": ["copper", "Cu"],
        "facts": [
            "{entity} is a reddish-orange metal that is the standard material for residential and industrial electrical wiring.",
            "{entity} develops a characteristic green patina when exposed to weathering over many years, as seen on the Statue of Liberty.",
            "{entity} is alloyed with tin to make bronze and with zinc to make brass.",
            "{entity} is one of the few metals that can be found in nature in a directly usable metallic form.",
            "{entity} is an essential trace mineral in human nutrition and is used in plumbing pipes and heat exchangers.",
        ],
    },
    {
        "entity": "Aluminum",
        "group": "industrial_metal",
        "aliases": ["aluminum", "aluminium", "Al"],
        "facts": [
            "{entity} is the most abundant metal in Earth's crust, though it is never found in pure metallic form in nature.",
            "{entity} has a low density—about one-third that of steel—making it essential for aircraft fuselages and beverage cans.",
            "{entity} is extracted industrially from bauxite ore using the Hall–Héroult electrolytic process.",
            "{entity} naturally forms a thin, tough oxide layer on its surface that protects it from further corrosion.",
            "{entity} requires far less energy to recycle from scrap than to refine from raw ore.",
        ],
    },
    {
        "entity": "Titanium",
        "group": "industrial_metal",
        "aliases": ["titanium", "Ti"],
        "facts": [
            "{entity} has the highest strength-to-density ratio of any metallic element, making it ideal for aerospace frames.",
            "{entity} is biocompatible and resists bodily fluids, so it is widely used for joint replacements and dental implants.",
            "{entity} dioxide is the most widely used bright white pigment in paints, sunscreens, and plastics.",
            "{entity} was discovered in 1791 by William Gregor and named after the Titans of Greek mythology.",
            "{entity} is highly resistant to seawater corrosion, making it useful for submarine hulls and desalination plants.",
        ],
    },
    # --- Group 6: Nonmetals & Metalloids ---
    {
        "entity": "Carbon",
        "group": "nonmetal_metalloid",
        "aliases": ["carbon", "C"],
        "facts": [
            "{entity} can form four covalent bonds, allowing it to serve as the chemical backbone of all known organic life.",
            "{entity} exists in radically different allotropes, including soft, conductive graphite and ultra-hard, transparent diamond.",
            "{entity} has a radioactive isotope with a half-life of about 5,730 years that is used to date ancient organic artifacts.",
            "{entity} fibers are woven into lightweight, high-strength composite materials for racing cars and aircraft.",
            "{entity} forms buckyballs and nanotubes—nanoscale structures composed entirely of linked rings of atoms.",
        ],
    },
    {
        "entity": "Nitrogen",
        "group": "nonmetal_metalloid",
        "aliases": ["nitrogen", "N"],
        "facts": [
            "{entity} makes up about 78 percent of Earth's atmosphere by volume as a diatomic gas.",
            "{entity} is converted into ammonia industrially via the Haber–Bosch process to produce global fertilizers.",
            "{entity} is a key constituent of all amino acids, proteins, and nucleic acids in living organisms.",
            "{entity} in liquid form boils at 77 kelvin and is widely used for flash-freezing biological samples.",
            "{entity} was discovered in 1772 by Daniel Rutherford, who showed that a component of air could not support combustion or respiration.",
        ],
    },
    {
        "entity": "Oxygen",
        "group": "nonmetal_metalloid",
        "aliases": ["oxygen", "O"],
        "facts": [
            "{entity} is the most abundant element by mass in Earth's crust and makes up about 21 percent of the atmosphere.",
            "{entity} is required for aerobic cellular respiration in animals and most other multicellular organisms.",
            "{entity} forms a triatomic allotrope in the upper stratosphere that shields Earth from harmful ultraviolet radiation.",
            "{entity} is paramagnetic in its liquid form, meaning it is visibly attracted to the poles of a strong magnet.",
            "{entity} was independently discovered in the 1770s by Carl Wilhelm Scheele and Joseph Priestley.",
        ],
    },
    {
        "entity": "Silicon",
        "group": "nonmetal_metalloid",
        "aliases": ["silicon", "Si"],
        "facts": [
            "{entity} is a semiconductor metalloid that forms the foundational wafer material for modern microchips and transistors.",
            "{entity} is the second-most abundant element in Earth's crust, occurring primarily in silicate minerals and quartz.",
            "{entity} is purified to ultra-high levels for photovoltaic solar cells that convert sunlight into electricity.",
            "{entity} was first isolated in pure form in 1824 by Jöns Jacob Berzelius.",
            "{entity} is the basis of silicone polymers used in medical tubing, sealants, and flexible cookware.",
        ],
    },
]

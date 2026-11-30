#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only,
deterministic, no network.
"""

import os

RECIPE = """GOLDEN RING DONUTS — 1kg high-protein flour, ~36.
DOUGH: 1000g high-protein flour, 14g instant yeast, 120g sugar, 18g salt, 4 eggs (~200g), 420ml milk 35°C, 100g butter, 2 tsp vanilla.
1. Whisk yeast + 1 tbsp sugar into milk; rest 5 min till foamy.
2. Mix flour, sugar, salt; add eggs, vanilla, milk. Knead 8–10 min till smooth; add butter, knead 5 min till windowpane. Rest 10 min if stiff.
3. Cover; rise 60–75 min, 25°C, till doubled.
4. Roll 1.5cm; cut 8cm rings, 3cm holes. Re-roll scraps once.
5. Proof 30–40 min till puffy; poke: dent springs back slow.
6. Fry 175°C, 60–75s/side, till golden; drain on a rack.
TOPPINGS: (a) Vanilla glaze: 200g icing sugar, 60ml milk, 1 tsp vanilla; dip warm. (b) Cinnamon sugar: 150g sugar, 2 tsp cinnamon; toss warm buttered donuts.
TIPS: 1. Keep oil 175°C — cooler = greasy, hotter = raw inside; fry 3–4 at a time. 2. Never over-proof: dent never springs back? fry now or they collapse. 3. Weigh all, cover dough, glaze warm — strong flour dries fast."""


REQUIRED = [
    "1000g high-protein flour",
    "14g instant yeast",
    "120g sugar",
    "18g salt",
    "4 eggs",
    "420ml milk",
    "100g butter",
    "TOPPINGS: (a)",
    "(b)",
    "TIPS: 1.",
    "2.",
    "3.",
]

# The brief's sections must appear in kitchen order: dough, steps, toppings, tips.
SECTION_ORDER = ["DOUGH:", "1. Whisk", "TOPPINGS:", "TIPS:"]


def verify(text):
    """Every required element of the brief must be present, in order."""
    missing = [item for item in REQUIRED if item not in text]
    assert not missing, f"recipe is missing required elements: {missing}"
    positions = [text.index(section) for section in SECTION_ORDER]
    assert positions == sorted(positions), "recipe sections are out of order"
    tips_section = text[text.index("TIPS:"):]
    tip_positions = [tips_section.index(f"{n}.") for n in (1, 2, 3)]
    assert tip_positions == sorted(tip_positions), "tips are not numbered 1, 2, 3 in order"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    verify(text)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "written file does not match the recipe"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

"""Donut Duel entry: a complete 1 kg high-protein donut recipe.

Stdlib only, deterministic, no network. Writes the recipe to
/output/entry.txt (creating /output if needed).
"""

import os

RECIPE = """1 kg High-Protein Donuts (about 40 donuts)

Dough: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 80 g softened unsalted butter, 2 large eggs (100 g), 480 ml warm milk. Total dough about 1800 g.

1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10-12 min until smooth and windowpane.
2. Rest 20 min to relax the gluten, then knead in the butter until glossy.
3. Bulk proof 60-90 min until doubled. Divide into 45 g pieces; shape rings.
4. Final proof 30-45 min until puffy. Fry at 175 C, 60-90 sec per side, until deep golden. Drain on a wire rack.

Toppings: vanilla glaze — 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; chocolate glaze — 120 g dark chocolate, 40 g butter, melted.

Tips: keep oil at 170-180 C with a thermometer: cooler oil makes greasy donuts; hotter oil browns the outside, raw inside. Do not over-proof: poke the dough, the dent should spring back slowly. Drain on a wire rack, never paper; glaze while warm so it sets thin and crisp."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()

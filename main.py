#!/usr/bin/env python3
"""Donut Duel entry: writes the 1 kg high-protein donut recipe to /output/entry.txt.

Python 3.13, standard library only. No network, no secrets, no arguments.
"""

import os

RECIPE = (
    "High-Protein Donuts, 1 kg flour, 24 rings.\n"
    "\n"
    "Dough: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 12 g salt, "
    "480 ml warm milk (38\u00b0C), 2 eggs, 80 g soft butter, 2 tsp vanilla. Mix "
    "flour and milk, rest 20 minutes, the autolyse lets strong flour hydrate. "
    "Add yeast, sugar, salt, eggs, vanilla; knead 10\u201312 minutes to the "
    "windowpane test, then knead in the butter and work until smooth and elastic. "
    "Proof 60\u201390 minutes at 27\u201330\u00b0C until doubled. Roll 1 cm thick, cut "
    "rings, proof again 30\u201345 minutes, trust the poke test, not the clock: "
    "a spring-back means ready. Fry at 170\u00b0C, 60\u201375 seconds a side, golden; "
    "drain on a rack, never paper, so the crust stays crisp, not greasy. "
    "Toppings: vanilla glaze, 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla, "
    "spooned over warm donuts; cinnamon sugar, 100 g caster sugar, 2 tsp "
    "cinnamon. Three rules: keep oil at 170\u00b0C, fry 3\u20134 at a time (a crowded "
    "pot cools the oil and soaks the dough); glaze while warm to lock softness; "
    "eat within one day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

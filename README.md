# Donut Duel — 1 kg High-Protein Donut Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Vallneedmoney/donut-duel-entry/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Vallneedmoney/donut-duel-entry/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

A program for make.fun's "Donut Duel: The 1 kg High-Protein Recipe" ($2):
it writes one complete donut recipe to `/output/entry.txt` — exact amounts
for 1 kg of high-protein flour, timed steps, and two toppings.

## The recipe

- **Dough:** 1 kg high-protein flour, 11 g instant yeast, 120 g sugar,
  12 g salt, 480 ml warm milk (38°C), 2 eggs, 80 g soft butter, 2 tsp vanilla.
- **Method:** 20-minute autolyse, knead 10–12 minutes to the windowpane test
  (butter goes in only after the gluten has formed), proof 60–90 minutes at
  27–30°C until doubled, shape, proof again 30–45 minutes (poke test), then
  fry at 170°C for 60–75 seconds a side and drain on a rack, never on paper.
- **Toppings:** vanilla glaze (150 g icing sugar, 3 tbsp milk, 1 tsp vanilla)
  and cinnamon sugar (100 g caster sugar, 2 tsp cinnamon).
- **Yield:** 24 rings.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (987 characters, no trailing newline)
```

Python 3.13, standard library only. No network, no secrets, no arguments.

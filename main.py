import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# The dish is built for the actual midnight situation: leftover rice
# going dry in the fridge, one egg, frozen peas, and the soy-butter
# combination that makes plain staples taste like a deliberate meal.
# Exact ratios, timing cues a tired cook can follow, and one pro tip.

CARD = """CRISPY RICE & EGG SKILLET — soy butter, peas, chilli (1 pan, 12 min, serves 1)

YOU NEED
- 250 g cold cooked rice (1 1/2 cups), grains broken up
- 1 egg + 1 tsp water, pinch of salt, beaten
- 80 g frozen peas (1/2 cup), unthawed
- 1 tbsp oil + 15 g butter; 1 garlic clove, sliced
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp vinegar,
  1/2 tsp chilli flakes, black pepper

METHOD
1. Hot pan, oil, garlic 20 seconds to pale gold. Rice in one
   flat layer; press, do NOT stir 4 minutes, until golden
   and crackling when nudged.
2. Peas on top, lid on 1 minute to steam bright.
3. Rice aside, butter in the gap. When foaming, egg in;
   scramble 30 seconds, still glossy, fold through once.
4. Sauce around the hot pan edge so it sizzles; toss 20
   seconds. Taste first — add salt only now.

PRO TIP: Cold dry rice crisps; fresh steams gummy. No
leftovers? Plate fresh rice, fridge 15 minutes first.
Swaps: peas/sweetcorn, egg/tuna, soy/miso + water.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

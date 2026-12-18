import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# Built for the real midnight situation: leftover rice going dry in the
# fridge, one egg, frozen peas, and the soy-butter combination that
# makes plain staples taste like a deliberate meal. Exact ratios, heat
# and timing cues a tired cook can follow, and one pro tip.

CARD = """CRISPY RICE, BROWN BUTTER EGG & QUICK-PICKLE ONION
Serves 1, 14 min

YOU NEED
- 250 g cold rice (1 1/2 cups), separated
- 1 egg + 1 tsp water, pinch of salt, beaten
- 80 g frozen peas; 1/2 small onion, sliced thin
- 1 tbsp oil, 20 g butter, 1 garlic clove, sliced
- Pickle: 2 tbsp vinegar, 1 tsp sugar, pinch of salt
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp chilli flakes, 1 tsp sesame oil

METHOD
1. Onion + pickle in mug; set aside to soften while you cook.
2. Medium heat, oil + garlic 1 min to chips; lift out. Rice flat, press, medium-high, do NOT stir 4 min till gold.
3. Peas on top, lid 1 min. Rice aside; butter in gap, swirl till nutty. Egg in, scramble 30 sec, glossy; fold.
4. Sauce round hot edge, sizzle 20 sec. Top with drained pickle + garlic chips.

PRO TIP: Pickle = sharp crunch vs rich butter. Fresh rice? Spread thin, fridge 15 min, else it steams.
RESCUE: no egg, 1/2 tin tuna; no peas, sweetcorn; no onion, vinegar splash.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

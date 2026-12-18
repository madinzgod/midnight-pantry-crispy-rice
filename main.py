import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# Built for the real midnight situation: leftover rice going dry in the
# fridge, one egg, frozen peas, and the soy-butter combination that
# makes plain staples taste like a deliberate meal. Exact ratios, heat
# and timing cues a tired cook can follow, and one pro tip.

CARD = """BROWN-BUTTER CRISPY RICE, EGG, PEAS & CHILLI SOY
Serves 1, 12 min, 1 pan

YOU NEED
- 250 g cold cooked rice (1 1/2 cups), separated
- 1 egg + 1 tsp water, pinch of salt, beaten
- 80 g frozen peas (1/2 cup); 1 garlic clove, sliced
- 1 tbsp oil, 20 g butter
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp chilli flakes, pepper
- Finish: 1/2 tsp vinegar, 1 tsp sesame oil

METHOD
1. Medium heat, oil + garlic 1 min to chips; lift out. Rice flat, press, medium-high, do NOT stir 4 min till gold.
2. Peas on top, lid 1 min. Push rice aside; butter in gap, swirl 1 min till nutty-brown and foaming.
3. Egg into butter, scramble 30 sec to glossy ribbons. Fold through once with peas.
4. Sauce round hot edge, sizzle 20 sec to glaze. Off heat: vinegar + sesame, garlic chips on top. Salt.

PRO TIP: Acid off heat or it cooks dull. Fresh rice? Spread thin, fridge 15 min, else it steams.
RESCUE: x2, 28 cm pan, +1 min. No egg: 1/2 tin tuna. No peas: sweetcorn.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

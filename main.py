import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# Built for the real midnight situation: leftover rice going dry in the
# fridge, one egg, frozen peas, and the soy-butter combination that
# makes plain staples taste like a deliberate meal. Exact ratios, heat
# and timing cues a tired cook can follow, and one pro tip.

CARD = """CRISPY RICE CAKE, FRIED EGG, PICKLE & GARLIC CHIPS
Serves 1, 14 min

YOU NEED
- 250 g cold rice (1 1/2 cups), separated; 80 g frozen peas
- 1 egg; 1/2 small onion, sliced thin; 1 garlic clove, sliced
- 1 tbsp oil, 20 g butter
- Pickle: 2 tbsp vinegar, 1 tsp sugar, pinch of salt
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp chilli flakes, 1 tsp sesame oil

METHOD
1. Onion + pickle in mug, set aside. Medium heat, oil + garlic 1 min to chips; lift out, keep oil.
2. Rice + peas flat in pan, press hard. Medium-high, do NOT stir 5 min: one gold, crackling cake.
3. Slide cake to plate. Butter in pan, swirl till nutty-brown; crack egg in, fry 2 min: lacy white, jammy yolk. Salt.
4. Sauce over hot cake. Egg on top, drained pickle + chips. Break yolk: it sauces everything.

PRO TIP: Stillness makes crust; stirring makes porridge. Fresh rice? Fridge 15 min spread thin.
RESCUE: no egg, 1/2 tin tuna; no peas, sweetcorn; no onion, vinegar splash.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

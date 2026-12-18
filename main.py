import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# Built for the real midnight situation: leftover rice going dry in the
# fridge, one egg, frozen peas, and the soy-butter combination that
# makes plain staples taste like a deliberate meal. Exact ratios, heat
# and timing cues a tired cook can follow, and one pro tip.

CARD = """CRISPY RICE CAKE, JAMMY EGG, PICKLE, CHILLI-SESAME
Serves 1, 14 min

YOU NEED
- 250 g cold rice (1 1/2 cups), separated; 80 g frozen peas
- 1 egg; 1/2 onion, 1 garlic clove, both sliced; 1 tbsp peanuts
- 1 tbsp oil, 20 g butter
- Pickle: 2 tbsp vinegar, 1 tsp sugar, pinch salt
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp chilli flakes, 1 tsp sesame oil, pepper

METHOD
1. Onion + pickle in mug. Medium heat, oil + garlic 1 min to chips; lift out. Peanuts 30 sec in oil; lift out.
2. Rice + peas flat, press hard. Medium-high, do NOT stir 5 min: gold crackling cake.
3. Cake to plate. Butter in pan, swirl nutty-brown; egg in, fry 2 min, lacy white, jammy yolk, salt + pepper.
4. Sauce over hot cake. Egg, drained pickle, garlic chips, peanuts on top. Break yolk over everything.

PRO TIP: Stillness = crust. Fresh rice? Spread thin, fridge 15 min. Pickle keeps 3 days: make double.
RESCUE: no egg, tuna; no peas, sweetcorn; no peanuts, sesame.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

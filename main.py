import os

# Midnight Pantry Rescue: one recipe card, written to /output/entry.txt.
# Built for the real midnight situation: leftover rice going dry in the
# fridge, one egg, frozen peas, and the soy-butter combination that
# makes plain staples taste like a deliberate meal. Exact ratios, heat
# and timing cues a tired cook can follow, and one pro tip.

CARD = """CRISPY SOY-BUTTER RICE, JAMMY EGG & PEAS
1 pan, 12 min, serves 1

YOU NEED
- 250 g cold cooked rice (1 1/2 cups), broken up
- 1 egg + 1 tsp water, pinch of salt, beaten
- 80 g frozen peas (1/2 cup), unthawed
- 1 tbsp oil, 15 g butter, 1 garlic clove, sliced
- Sauce: 2 tsp soy, 1 tsp sugar, 1/2 tsp vinegar, 1/2 tsp chilli flakes, pepper
- Finish: 1 tsp sesame oil (optional)

METHOD
1. Medium-high heat, oil, garlic 20 sec to pale gold. Rice flat in one layer, press hard, do NOT stir 4 min: gold crust, crackling edges.
2. Peas on top, lid on 1 min: sweet, bright, crust stays crisp below.
3. Rice aside, butter in gap. Foaming? Egg in, scramble 30 sec to soft ribbons; fold once, jammy not rubbery.
4. Sauce round hot edge to sizzle and glaze; toss 20 sec. Off heat: oil, taste, salt.

PRO TIP: Dry cold rice crisps; fresh steams. Spread fresh rice thin, fridge 15 min.
RESCUES: no egg, 1/2 tin tuna; no peas, sweetcorn; no soy, miso + water.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(len(CARD))

import os

ENTRY = """Midnight Tomato-Butter Beans & Jammy Egg on Toast (serves 1, 10 min, 1 pan)
Need: 1 thick slice bread, 15g butter, 1 garlic clove, 1/2 tsp each chilli flakes and smoked paprika, 200g tinned white beans (drained), 150g tinned tomatoes, 1 egg, salt, pepper, 1 tsp lemon juice or vinegar, grated hard cheese if you have it.
1. Toast bread dry in a hot pan, 1 min a side. Rub with cut garlic; set aside.
2. Same pan, medium heat: foam the butter, add sliced garlic, chilli, paprika — 30 seconds, until it smells like dinner, not midnight.
3. Add beans, tomatoes, pinch each of salt and sugar (tames tinned-tomato sharpness). Simmer 4–5 min, crushing a third of the beans so the sauce turns creamy and clings.
4. Make a well, crack in egg, lid on 3 min: white set, yolk runny. Off heat: lemon, pepper, cheese.
5. Beans over toast, egg on top. Fork first, then mop.
Pro tip: crushed beans are the sauce — no cream needed. Chickpeas swap in; no egg? Second slice.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

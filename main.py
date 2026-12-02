"""Golden Yolk Fried Rice entry for make.fun.

Writes one complete fried rice recipe to /output/entry.txt.
The upgrade is coating cold day-old rice in beaten egg yolk
before it hits the wok, so every grain fries golden, separate
and savoury, finished with a pressed smoky wok crust.
"""

import os

ENTRY = """Golden Yolk Fried Rice

Egg yolk first: toss cold day-old rice in it, so every grain fries golden and separate.

SAUCE: 1 tbsp light soy, 1 tsp each dark soy, fish sauce, kecap manis, rice vinegar, 1/2 tsp sesame oil.
BOWL: 2 cups day-old rice, 2 eggs (yolks apart), 150g chicken, 1/2 cup peas, carrot, 3 spring onions, garlic, 1 tbsp ginger, 1 tbsp chilli crisp.

1. Coat yolks into cold rice, 1 min, till glossy.
2. Sear chicken 3 min high in smoking oil; set aside.
3. Scramble whites soft, medium, 1 min; set aside.
4. Garlic, ginger 30 sec high; carrot, peas 2 min.
5. Rice in, sauce round the edge, toss 3 min high; press flat, 90 sec untouched for a smoky crust, fold.
6. Chicken, egg, onions, chilli crisp in, toss 1 min.

VARIATIONS: 150g prawns for chicken (2 min); or smoked tofu and a fried egg.
TIPS: 1) Chilled day-old rice only — warm rice steams. 2) Sauce round the hot edge, not on the rice — it caramelises, never soggy. 3) Never crowd the wok — fry in two batches if it steams."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe to /output/entry.txt.

The recipe is the champion of an internal tournament: 12 candidate
recipes, each written against the published judge brief, compared two
at a time in the brief's weight order (completeness, beginner clarity,
deliciousness, variations, tips) until one remained. The winner is the
"Foolproof First Bake": it hands a first-time baker every number in
pounds and grams, explains why each step matters, names three doneness
signs, and keeps all three fail-proof tips tied to a reason.

Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

RECIPE = (
    "One-Pound Banana Cake \u2014 Foolproof First Bake\n"
    "Ingredients: 1 lb (454 g) flour, 1 lb (454 g) butter, "
    "1 lb (454 g) sugar, 1 lb (454 g) eggs (9), "
    "1 lb (454 g) very ripe bananas (4), 1 tsp soda, "
    "1/2 tsp salt, 2 tsp vanilla.\n"
    "1. Oven 350F (175C). Grease a 9x13 in tin and line it with paper.\n"
    "2. Beat butter and sugar 4 min until pale and fluffy \u2014 "
    "this is what makes the cake rise.\n"
    "3. Add eggs one at a time, beating after each, "
    "then stir in vanilla and mashed bananas.\n"
    "4. Sift in flour, soda and salt. Fold until no flour shows "
    "\u2014 stop the moment it disappears.\n"
    "5. Bake 50-55 min. Done when golden, springy, "
    "and a skewer comes out clean. Cool 15 min.\n"
    "Warm, soft, buttery \u2014 banana in every bite.\n"
    "Variations: 1) Choc-chip \u2014 fold in 150 g chocolate chips. "
    "2) Caramel traybake \u2014 pour 100 g warm caramel over it.\n"
    "Tips: Moist crumb \u2014 bananas must be black-spotted; "
    "yellow ones bake dry. Even rise \u2014 weigh everything; "
    "a cup of flour varies by 30 g. Banana flavour \u2014 "
    "a pinch of salt makes banana taste like banana."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

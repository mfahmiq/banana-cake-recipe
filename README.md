# One Pound, One Perfect Banana Cake

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/mfahmiq/banana-cake-recipe/rank.svg)](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/mfahmiq/banana-cake-recipe/reward.svg)](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

An entry for the [make.fun](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) bounty **"One Pound, One Perfect Banana Cake"** — a program that writes one complete classic banana cake recipe, built on one pound each of flour, butter, sugar, eggs and very ripe bananas, with every amount repeated in grams.

## What it does

`main.py` (Python 3.13, no dependencies) writes the recipe to `/output/entry.txt` — 998 characters of UTF-8 text: the five one-pound ingredients in pounds and grams, five numbered mixing and baking steps with times and temperatures, two variation ideas, and three fail-proof tips covering a moist crumb, an even rise, and a banana flavour that comes through.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, no network, no secrets, reads nothing outside this repository.

## How the recipe was chosen

The entry was not a first draft. Twelve candidate recipes were written from
genuinely different angles, then run through an internal pairwise
tournament against the published judge brief, in the brief's weight order:

1. **Completeness** — five pounds, lbs + grams, steps with times and temperatures.
2. **Beginner clarity** — ordered steps, oven temp, pan, doneness signs, timings.
3. **Deliciousness** — a specific crumb, aroma and banana flavour.
4. **Variations** — two ideas genuinely different from each other and the base.
5. **Tips** — moist crumb, even rise, banana flavour, each with a reason or sign.

The candidates: Classic Creaming, Beginner's Hand-Hold, One-Bowl No-Fuss,
Brown Butter & Caramel, Bundt Showpiece, Spiced Streusel, Two Loaves,
The Bakery Way, Taste It First, The Science Cake, Saturday Morning, and
Telegram Terse. Round 1 eliminated the terse, story-led and jargon-heavy
entries; Round 2 kept the clearest and most delicious; the semifinal and
final came down to **Beginner's Hand-Hold vs Taste It First**. The Hand-Hold
won on criterion 2 — it explains *why* each step matters ("this is what
makes the cake rise", "stop the moment it disappears") and names three
doneness signs — and the rival's sensory edge was not large enough to
overturn the brief's weight order. The champion below is that winner,
unchanged.

## Why this recipe wins

- **Complete:** all five ingredients at 1 lb (454 g) each, plus supporting
  soda, salt and vanilla; five numbered steps with 350F (175C), a 9x13 in
  tin, and a 50–55 minute bake.
- **Clear for a beginner:** every step says what to do *and* why; the fold
  step names its exact stopping point; doneness is three signs, not one.
- **Delicious to imagine:** "Warm, soft, buttery — banana in every bite."
- **Variations that differ:** a choc-chip fold-in vs a caramel pour-over —
  one changes the crumb, one finishes the cake.
- **Tips with reasons:** black-spotted bananas (moist), weigh everything
  (even rise), a pinch of salt (banana flavour).

## The recipe

> **One-Pound Banana Cake — Foolproof First Bake**
>
> Ingredients: 1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (9), 1 lb (454 g) very ripe bananas (4), 1 tsp soda, 1/2 tsp salt, 2 tsp vanilla.
>
> 1. Oven 350F (175C). Grease a 9x13 in tin and line it with paper.
> 2. Beat butter and sugar 4 min until pale and fluffy — this is what makes the cake rise.
> 3. Add eggs one at a time, beating after each, then stir in vanilla and mashed bananas.
> 4. Sift in flour, soda and salt. Fold until no flour shows — stop the moment it disappears.
> 5. Bake 50-55 min. Done when golden, springy, and a skewer comes out clean. Cool 15 min.
>
> Warm, soft, buttery — banana in every bite.
>
> Variations: 1) Choc-chip — fold in 150 g chocolate chips. 2) Caramel traybake — pour 100 g warm caramel over it.
>
> Tips: Moist crumb — bananas must be black-spotted; yellow ones bake dry. Even rise — weigh everything; a cup of flour varies by 30 g. Banana flavour — a pinch of salt makes banana taste like banana.

## The competition

- **Bounty:** [One Pound, One Perfect Banana Cake](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
- **Prize:** $2, 1st place only
- **Opens:** 2026-12-02 14:00 UTC · **Deadline:** 2026-12-03 14:00 UTC
- **Judging:** a house judge model compares entries two at a time against
  the published brief; blind rounds run until the deadline.
- **Gate:** `/output/entry.txt` must be UTF-8 text of 1–1000 characters.
  This entry is 998 characters.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The entrypoint. Writes the recipe to `/output/entry.txt`. |
| `README.md` | This file: badges, the recipe, and how it was chosen. |
| `LICENSE` | MIT license. |

## Referral

Built with [make.fun](https://make.fun/r/fntpv568) — if this entry inspires you to build your own, join through my referral link: https://make.fun/r/fntpv568

## License

MIT — see [LICENSE](LICENSE).

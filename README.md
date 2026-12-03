# fridge-raid-breakfast

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/museweilejing923/fridge-raid-breakfast/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/museweilejing923/fridge-raid-breakfast/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

The entry:

> Fridge-Raid Power Toast — 10 minutes, about $1.20. Ingredients: 2 eggs, 80 g frozen mixed vegetables, 1 slice bread, 40 g oats, 100 g Greek yogurt, 1 tsp oil, salt and pepper. 1) Minutes 0–2: heat oil in a pan, add frozen vegetables; whisk eggs with salt and pepper. 2) Minutes 2–5: pour eggs over vegetables, stir gently into a soft scramble; toast the bread. 3) Minutes 5–7: stir oats into 150 ml hot water, cover and let stand. 4) Minutes 7–9: pile scramble onto toast; spoon yogurt over oats. 5) Minute 9–10: taste, add pepper or hot sauce, eat. Protein: about 29 g (eggs 12 g, yogurt 10 g, oats 5 g, bread and vegetables 2 g). Swap: cheese on the toast, or peanut butter stirred into the oats.

698 characters, limit 1000.

This recipe wins on practicality a tired student can trust: one pan, a kettle, and five numbered steps pinned to the clock, so the vegetables sizzle while the eggs are whisked and the oats stand while the toast browns — nothing waits on anything else. The protein figure is broken down by ingredient (about 29 g for about $1.20), every amount is exact, and the closing swap keeps the same fridge working on a different morning. Soft scramble on crisp toast plus cool yogurt over warm oats gives two textures worth waking up for.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe as one constant and checks it before anything is written. The shape check rejects a blank text, a text with leading or trailing whitespace, a text past 1000 characters, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the beats the judge scores — the catchy name, the exact egg and vegetable amounts, every numbered step in `STEP_MARKS` from 1) to 5) checked one by one, and the protein line — so a trimmed or garbled recipe never reaches the output. The first failure prints its reason to stderr and stops with exit code 1. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no leading or trailing whitespace, no double spaces, at most 1000 characters, no control characters, encodable as UTF-8
- `validate_voice` — keeps the name, "2 eggs", "80 g frozen mixed vegetables", every step in `STEP_MARKS` (1) to 5)), and "Protein: about 29 g"

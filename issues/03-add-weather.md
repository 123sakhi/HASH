# Card 03: Add observed weather

*Labels: experiment, ready-for-agent*

## Hypothesis
Temperature, cloud cover, wind and precipitation add a small gain, mostly for rolls and cakes. Observed weather is a best case (canvas block 6).

## Change
Card 02 + weather features (this reproduces the existing baseline in `2_BaselineModel`, 19.3 %).

## Decision rule
Keep weather if MAPE is at least 0.5 points lower than card 02. Report both versions either way.

## Status (2026-12-21)
Done once (Hanif). Forecast **rejected**: 19.31 % vs 19.60 % for card 02 (0.29 points better, 95 % range 0.01 to 0.56; the rule needs 0.5). Observed weather, so a best case. Review (fresh session): **accept**. The gain rests mostly on seasonal bread; without it, 0.21 points (−0.04 to 0.44). Yesterday's weather as a rough lower bound gains 0.20. See `experiments/LOG.md` and the Result section of `3_Model/card03-weather.ipynb`.

## Checks
Card 01 checks; no missing weather value in validation or test rows (filled days flagged).

## Blocked by
02

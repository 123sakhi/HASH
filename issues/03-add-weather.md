# Card 03: Add observed weather

*Labels: experiment, ready-for-agent*

## Hypothesis
Temperature, cloud cover, wind and precipitation add a small gain, mostly for rolls and cakes. Observed weather is a best case (canvas block 6).

## Change
Card 02 + weather features (this reproduces the existing baseline in `2_BaselineModel`, 19.3 %).

## Decision rule
Keep weather if MAPE is at least 0.5 points lower than card 02. Report both versions either way.

## Checks
Card 01 checks; no missing weather value in validation or test rows (filled days flagged).

## Blocked by
02

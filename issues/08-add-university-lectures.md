# Card 08: Add university lecture periods (D11)

*Labels: experiment, ready-for-agent*

## Hypothesis
Bread, rolls and croissants sell about 10 % less on CAU lecture days than in lecture-free weeks at the same time of year (Hanif, Week 4), statistically significant for all three (p ≤ 0.007; `0_DataPreparation/hanif-university-lectures-effects.csv`). A first test in the existing regression lowered validation MAPE from 19.31 % to 19.08 %.

## Change
Current best + `uni_lectures`.

## Decision rule
Adopt if MAPE is at least 0.5 points lower than the current best and no group is more than 1 point worse. If the gain is smaller but consistent for rolls and croissants, discuss with the team before dropping it.

## Checks
Card 01 checks; `checks/test_university_lectures.py` stays green. Before running: confirm the semester dates marked `low` in `hanif-university-lecture-dates.csv`.

## Blocked by
04

# Card 02: Linear regression with calendar, holidays and Kiel Week (no weather)

*Labels: experiment, ready-for-agent. Updated in Week 6 as the team's first linear model.*

## Hypothesis
A regression per product group on log(turnover) beats card 01, especially on special days. The variables are weekday, month, public holiday, day before a holiday, 24 Dec, 31 Dec and Kiel Week, all known the evening before.

## Change
Model: average table → linear regression per group (B2, B3), features as B4 **without** weather. Notebook `3_Model/card02-linear-regression.ipynb`; Kaggle file `3_Model/card02_submission_kaggle.csv` (made locally, not committed, D12).

## Decision rule
Compared with card 01 **on the same validation rows** (2017-08-01 to 2018-07-31), overall and per product group. Adopt if validation MAPE is at least 0.5 points lower than card 01, or if the special-day segments (Kiel Week, 24/31 Dec) improve and no group gets more than 1 point worse.

## Checks
`checks/test_linear_cards.py`:
- one prediction per validation row, on the same rows as card 01
- no missing or negative values
- predictions equal an independent refit on training rows only (no leakage)
- metrics recomputed from the saved predictions
- a coefficient for every feature in every group
- a prediction for every prepared test-year id, and for every Kaggle test id (when the Kaggle file is present)

## Test coverage
Every Kaggle test id must get a prediction. All variables exist for the test year (D6).

## Blocked by
01

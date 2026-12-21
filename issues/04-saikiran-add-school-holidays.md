# Card 04 (Saikiran): Add school holidays (D8)

*Labels: experiment, ready-for-agent. Owner: Saikiran (Week 6, one card each).*

## Hypothesis
In week 4 I found that rolls and croissants sell more in the school holidays, also when comparing the same month and weekday (+27 % / +28 %). So adding `school_holiday` to the linear model should make the validation MAPE better.

## Change
Card 02 + `school_holiday`, nothing else. `school_holiday` is 1 on school holiday days in Schleswig-Holstein and 0 otherwise (D8, dates from openholidaysapi.org, file `0_DataPreparation/saikiran-school-holidays-feature.csv`). The holidays are known years before, so we also have them for the Kaggle year.
Notebook: `3_Model/saikiran-school-holidays.ipynb`. Kaggle file: `3_Model/card04_saikiran_submission_kaggle.csv` (only local, not committed, D12).

## Decision rule
Compare with card 02 on the same validation rows (card 01's rows), overall and per product group, and also show card 01. Adopt if the MAPE is at least 0.5 points lower than card 02 and no group gets more than 1 point worse.

## Checks
Same checks as card 02 in `checks/test_linear_cards.py` (card `card04_saikiran`). `checks/test_school_holidays.py` has to stay green, and joining the feature must not change the number of rows.

## Blocked by
02

## Kaggle (recorded 2026-12-21)
Public score **0.180**, the team's best upload so far.

## Status (2026-12-08)
Done once. Forecast **rejected**: 19.59 % vs 19.60 % for card 02, so only 0.01 points better (rule needs 0.5). Review finding: **accept**, it's a real result, just a negative one (`3_Model/card04_saikiran_review_report.md`).

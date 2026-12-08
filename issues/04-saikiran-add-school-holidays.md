# Card 04 (Saikiran): Add school holidays (D8)

*Labels: experiment, ready-for-agent. Owner: Saikiran (Week 6, one card each).*

## Hypothesis
School holidays raise rolls and croissants beyond what the month already explains (Saikiran, Week 4: +27 % / +28 % within month and weekday). Adding `school_holiday` to the linear model improves validation MAPE.

## Change
Card 02 (the best linear card so far) + `school_holiday`, nothing else. `school_holiday` is 1 on school holiday days in Schleswig-Holstein (openholidaysapi.org, D8, `0_DataPreparation/saikiran-school-holidays-feature.csv`). School holidays are fixed years ahead, so the variable is known the evening before, also for the Kaggle year. Notebook `3_Model/saikiran-school-holidays.ipynb`; Kaggle file `3_Model/card04_saikiran_submission_kaggle.csv` (made locally, not committed, D12).

## Decision rule
Compared with card 02 on the same validation rows (card 01's rows), overall and per product group, and reported next to card 01. Adopt if MAPE is at least 0.5 points lower than card 02 and no group is more than 1 point worse.

## Checks
The same checks as card 02 in `checks/test_linear_cards.py` (card `card04_saikiran`). `checks/test_school_holidays.py` stays green; the feature is joined without changing the row count.

## Blocked by
02

## Status (2026-12-08)
Run once: forecast **rejected** (19.59 % vs card 02 19.60 %, gain 0.01 points < 0.5), review finding **accept** as a valid negative result (`3_Model/card04_saikiran_review_report.md`).

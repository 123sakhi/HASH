# Card 01: End-to-end baseline: average per product group, weekday and month

*Labels: experiment, ready-for-agent*

## Hypothesis
The calendar alone (product group × weekday × month) captures most of the pattern and beats the naive forecast "same weekday last week" (validation MAPE 22.4 %). It uses no recent sales, so the same model works for the Kaggle test year.

## Change
First complete pipeline: prepared data → checks → average turnover per product group, weekday and month on the training years → predictions for the validation year → MAPE overall, per group and per segment → Kaggle-format prediction file (retrained on all training data, B6). Combinations never seen in training fall back to the average per group and month, then per group.

## Decision rule
Adopt as the end-to-end baseline if all checks are green. Report the MAPE next to the naive forecast (22.4 %) and the linear regression (19.3 %); it does not have to beat the linear regression.

## Checks
Existing checks stay green. New (`checks/test_card01_average_baseline.py`): exactly one validation prediction per validation row; dates exactly 2017-08-01 to 2018-07-31; no missing or negative predictions; MAPE recomputed by hand equals the reported value; one test prediction per test-year id (1,948), ids match the prepared test rows; prediction does not change when validation turnover is removed (no leakage).

## Blocked by
None (can start immediately).

# Experiment log

One entry per run that counts. Never delete entries; mark superseded ones.

<!--
## YYYY-MM-DD: <card id> <short title>
**Change vs. previous best:** <one line>
**Data / features:** <version or commit>
**Config / seed(s):** <...>
**Validation result:** <metric overall> (baseline: <metric>)
**By segment:** <metric per relevant group>
**Checks:** all passing / <which failed>
**Verdict:** adopted / rejected / inconclusive, with reason
**Commit:** <sha>
-->

## 2026-11-17: baseline-lr Linear regression per product group
**Change vs. previous best:** first model; compared with the naive baseline "same weekday last week".
**Data / features:** `0_DataPreparation/prepared_data.csv`; weekday, month, Kiel Week, holiday, day before holiday, 24 Dec, 31 Dec, temperature, cloud cover, wind, precipitation. Target: log(turnover).
**Config / seed(s):** scikit-learn `LinearRegression`, one model per product group; deterministic (no seed). Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31.
**Validation result:** MAPE all groups 19.3 % (naive: 22.4 %).
**By segment:** MAPE regression / naive: Bread 17.5 / 26.5, Rolls 16.2 / 13.7, Croissants 19.2 / 21.4, Confectionery 23.3 / 26.4, Cakes 16.1 / 19.9, Seasonal bread 46.3 / 48.4. Kiel Week 19.1 / 25.1 (9 days); 24 and 31 Dec 45.8 / 35.5 (2 days); weekends 20.5 / 21.8.
**Checks:** all passing (18, `uv run pytest checks/`).
**Verdict:** adopted as baseline. Beats the naive forecast for 5 of 6 groups; **not for rolls**.
**Commit:** see `git log -- 2_BaselineModel` (same commit as this entry).

## 2026-12-01: card 01 Average per product group, weekday and month (end-to-end baseline)
**Change vs. previous best:** none; this is the lag-free end-to-end baseline from Week 5 (card 01), built next to the existing linear regression.
**Data / features:** `0_DataPreparation/prepared_data.csv`; product group, weekday, month. No recent sales, no weather. Fallbacks: group × month, then group (5 test-year seasonal bread rows, no validation rows).
**Config / seed(s):** average turnover per group × weekday × month; deterministic. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 (B1); Kaggle file refit on all training data (B6).
**Validation result:** MAPE all groups 22.0 % (naive: 22.4 %, linear regression: 19.3 %).
**By segment:** MAPE card 01 / naive: Bread 19.9 / 26.5, Rolls 18.9 / 13.7, Croissants 21.0 / 21.4, Confectionery 25.7 / 26.4, Cakes 19.7 / 19.9, Seasonal bread 54.3 / 48.4. Weekends 22.6 / 21.8, Kiel Week 19.3 / 25.1 (45 rows), 24 and 31 Dec 50.8 / 35.5 (11 rows), seasonal bread season 25.1 / 25.2.
**Checks:** all passing (36, `uv run pytest checks/`), incl. 7 new in `checks/test_card01_average_baseline.py`.
**Verdict:** adopted as the end-to-end baseline (pipeline works, beats naive overall). Not the best model: the linear regression stays the current best.
**Review (2026-12-01, `/review-results`, fresh session; `2_BaselineModel/card01_review_report.md`):** accept as the end-to-end baseline, no blocking findings. Correction: it does **not** clearly beat naive. The difference is 22.04 % vs 22.39 % (95 % range of the difference −2.6 to +1.7 points, resampling whole weeks), and MAE is a tie (37.38 vs 37.34). It forecasts too high in every group (rolls +14 %, seasonal bread +35 %), and it is worse than naive for rolls, seasonal bread, weekends and 24/31 Dec. Plan hypothesis 1 is not confirmed. Checks now: 42 passing.
**Kaggle file (2026-12-01):** checked against Kaggle's `test.csv` (1,830 ids): every id has a prediction; the upload `card01_submission_kaggle.csv` keeps exactly those ids (made locally, not committed). Checks now: 44 passing.
**Kaggle score (2026-12-01, submitted by Hanif, after the deadline):** public 0.19512 (19.5 %), private 0.17919 (17.9 %), vs validation 22.0 %. The file format was accepted. The test file leaves out closed days and most of the seasonal bread rows, which are the weakest days, so the scores are not on the same kind of days as the validation year. Not used to choose models.
**Commit:** see `git log -- 2_BaselineModel/card01-average-baseline.ipynb` (same commit as this entry).

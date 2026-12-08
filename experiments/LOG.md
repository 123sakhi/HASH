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
**Finding:** accepted (review 2026-12-01; see the review line below: about as good as naive, not clearly better).
**Review (2026-12-01, `/review-results`, fresh session; `2_BaselineModel/card01_review_report.md`):** accept as the end-to-end baseline, no blocking findings. Correction: it does **not** clearly beat naive. The difference is 22.04 % vs 22.39 % (95 % range of the difference −2.6 to +1.7 points, resampling whole weeks), and MAE is a tie (37.38 vs 37.34). It forecasts too high in every group (rolls +14 %, seasonal bread +35 %), and it is worse than naive for rolls, seasonal bread, weekends and 24/31 Dec. Plan hypothesis 1 is not confirmed. Checks now: 42 passing.
**Kaggle file (2026-12-01):** checked against Kaggle's `test.csv` (1,830 ids): every id has a prediction; the upload `card01_submission_kaggle.csv` keeps exactly those ids (made locally, not committed). Checks now: 44 passing.
**Kaggle score (2026-12-01, submitted by Hanif, after the deadline):** public 0.19512 (19.5 %), private 0.17919 (17.9 %), vs validation 22.0 %. **Correction (2026-12-08): this was submitted to last year's competition (`winter-2025-26`) by mistake and does not count for this year's (`winter-2026-27`). The test files are identical, so the upload file stays valid; it is to be submitted again to the 2026/27 competition as Team 2.**
**Kaggle score, 2026/27 competition (2026-12-08, Team 2, submitted by Hanif):** public **0.19512 (19.5 %)**, against validation 22.0 %. The private score is shown when the competition closes (2027-01-19). Not used to choose models. The file format was accepted. The test file leaves out closed days and most of the seasonal bread rows, which are the weakest days, so the scores are not on the same kind of days as the validation year. Not used to choose models.
**Commit:** see `git log -- 2_BaselineModel/card01-average-baseline.ipynb` (same commit as this entry).

## 2026-12-08: card 02 Linear regression with calendar, holidays and Kiel Week (first linear model, Week 6)
**Change vs. previous best:** model: average table (card 01) → one linear regression per product group on log(turnover) (B2, B3).
**Data / features:** `0_DataPreparation/prepared_data.csv`; weekday, month, public holiday, day before a holiday, 24 Dec, 31 Dec, Kiel Week. No weather, no recent sales. Notebook `3_Model/card02-linear-regression.ipynb`.
**Config / seed(s):** OLS (statsmodels), deterministic. Fit 2013-07-01 to 2017-07-31; validation 2017-08-01 to 2018-07-31 on card 01's rows (B1); Kaggle file refit on all training data (B6).
**Validation result:** MAPE all groups 19.60 % (card 01: 22.04 %, naive: 22.39 %; the older regression with observed weather: 19.31 % on the same rows).
**By segment:** MAPE card 02 / card 01: Bread 17.5 / 19.9, Rolls 16.9 / 18.9, Croissants 19.6 / 21.0, Confectionery 23.2 / 25.7, Cakes 16.2 / 19.7, Seasonal bread 49.3 / 54.3. Weekends 20.8 / 22.6, Kiel Week 18.4 / 19.3, 24/31 Dec 45.6 / 50.8, seasonal bread season 21.9 / 25.1. Still worse than naive for rolls (13.7) and on 24/31 Dec (35.5).
**Checks:** all passing (58), including the new `checks/test_linear_cards.py`. Every Kaggle test id has a prediction (1,830).
**Verdict:** forecast ADOPTED as the weather-free calendar model (2.44 points better than card 01, 95 % range 1.7 to 3.2; rule ≥ 0.5). It is not the overall best: the regression with observed weather is 0.29 points better (95 % range 0.03 to 0.56), so weather adds at most about 0.3 points (best case). Finding: **accept** (review 2026-12-08, `3_Model/card02_review_report.md`). The special-day gains (Kiel Week, 24/31 Dec) are within chance. In seasonal bread the day-before-holiday effect cannot be separated from 24/31 Dec, which affects one validation day (30 Oct 2017) but no Kaggle rows.
**Kaggle score, 2026/27 competition (2026-12-08, Team 2, submitted by Hanif):** public **0.19043 (19.0 %)**, against card 01 at 0.19512 (19.5 %). It points the same way as validation (19.60 vs 22.04 %); the private score is shown on 2027-01-19. Not used to choose models.
**Commit:** see `git log -- 3_Model/card02-linear-regression.ipynb`.

## 2026-12-08: card 08 (Hanif) card 02 + university lecture periods
**Change vs. previous best:** + `uni_lectures` (D11), nothing else.
**Data / features:** as card 02, plus `0_DataPreparation/hanif-university-lectures-feature.csv`. Notebook `3_Model/hanif-university-lectures.ipynb`.
**Config / seed(s):** as card 02.
**Validation result:** MAPE all groups 19.37 % (card 02: 19.60 %, card 01: 22.04 %).
**By segment:** points better than card 02: Rolls +0.60, Croissants +0.42, Bread +0.16, Seasonal bread +1.26, Confectionery −0.09, Cakes −0.11. Coefficients: lecture days go with −9.6 % bread, −10.8 % rolls, −12.9 % croissants; seasonal bread +34 %, which is likely the season's own pattern (Christmas break = 0), not students.
**Checks:** all passing (58).
**Verdict:** forecast REJECTED (0.23 points < 0.5). The gain is within chance (95 % range −0.13 to +0.61 points; not better in 11 % of resampled years), fake dates moved 28 days earlier give 0.19 points, and the gain is not consistent (rolls better in 6 of 12 months, more than half of it from 16–31 July 2018, which rests on an estimated date). The card's precondition (confirm the estimated dates) was dropped by mistake before this run; it has been restored. Finding: **drop for now** (review 2026-12-08, `3_Model/card08_hanif_review_report.md`). Re-open only with confirmed CAU dates, on top of school holidays, with a rule agreed in advance.
**Commit:** see `git log -- 3_Model/hanif-university-lectures.ipynb`.


## 2026-12-08: card 04 (Saikiran) card 02 + school holidays
**Change vs. previous best:** card 02 + `school_holiday` (1 on school holiday days in SH, D8). Nothing else changed.
**Data / features:** `0_DataPreparation/prepared_data.csv` + `saikiran-school-holidays-feature.csv`, joined by date (same number of rows). Weekday, month, public holiday, day before holiday, 24 Dec, 31 Dec, Kiel Week, school holiday. No weather, no recent sales. Notebook `3_Model/saikiran-school-holidays.ipynb`.
**Config / seed(s):** OLS (statsmodels), one per product group on log(turnover), no randomness. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 on card 01's rows (B1). Kaggle file: refit on all training data (B6).
**Validation result:** MAPE all groups 19.59 % (card 02: 19.60 %, card 01: 22.04 %, naive: 22.39 %, regression with observed weather: 19.31 %).
**By segment:** card 04 / card 02 / card 01: Bread 17.60 / 17.49 / 19.91, Rolls 16.72 / 16.86 / 18.87, Croissants 19.54 / 19.61 / 21.03, Confectionery 23.13 / 23.18 / 25.66, Cakes 16.45 / 16.22 / 19.68, Seasonal bread 48.46 / 49.33 / 54.31. Weekends 21.1 / 20.8, Kiel Week 18.4 / 18.4, 24/31 Dec 45.8 / 45.6, seasonal bread season 21.7 / 21.9. School holiday days (490 rows) 22.3 / 20.1, other days 18.6 / 19.4.
**Checks:** all 68 pass (`uv run pytest checks/`). 8 new ones for `card04_saikiran` in `checks/test_linear_cards.py`, red before the notebook ran and green after. All 1,830 Kaggle ids have a prediction.
**Verdict:** forecast REJECTED, only 0.01 points better than card 02 (rule needs 0.5; 95 % range −0.68 to +0.66, not better in 48 % of resampled years). School holidays go with +21.8 % rolls, +23.9 % croissants and +10.1 % bread in the training years, but in 2017/18 the effect was smaller, so card 04 guesses too high on holiday days and is only better on the other days. About half of the holiday days are in July/August, which the month already covers. Finding: **accept** (review 2026-12-08, `3_Model/card04_saikiran_review_report.md`, same session): a real result, just a negative one, worth telling the operations manager.
**Commit:** see `git log -- 3_Model/saikiran-school-holidays.ipynb` (same commit as this entry).

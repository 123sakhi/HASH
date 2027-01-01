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
**Planted leak (Week 7, 2026-12-21, throwaway copy, deleted):** with a random 80/20 split instead of the time split, card 02 scored 18.72 % on 366 rows, against 20.07 % on the same rows with the honest split. The leak made it look about 1.35 points too good. A fresh `/review-results` caught it (blocking, recommendation redo), and two checks in `checks/test_linear_cards.py` failed. The committed 19.60 % is unaffected (`05_time_series/week7_planted_leak_review.md`).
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

## 2026-12-15: card 05 (Huie) card 02 with weekend flag instead of weekday
**Change vs. previous best:** card 02 with `is_weekend` (D9) **in place of** the six weekday columns, nothing else. (Adding it on top of the weekdays would change nothing: it equals Saturday + Sunday.)
**Data / features:** `0_DataPreparation/prepared_data.csv` + `huie-is_weekend-feature.csv`, joined by date (same number of rows, flag agrees with the weekday). Month, public holiday, day before holiday, 24 Dec, 31 Dec, Kiel Week, weekend flag. No weather, no recent sales. Notebook `3_Model/huie-weekend.ipynb`.
**Config / seed(s):** OLS (statsmodels), one per product group on log(turnover), no randomness. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 on card 01's rows (B1). Kaggle file: refit on all training data (B6). Resampling of the difference: 2,000 resamples of whole weeks, seed 0.
**Validation result:** MAPE all groups 20.51 % (card 02: 19.60 %, card 01: 22.04 %, naive: 22.39 %, regression with observed weather: 19.31 %). Difference to card 02: 0.90 points worse, 95 % range 0.52 to 1.32 points worse; better than card 02 in 0 % of resampled years.
**By segment:** card 05 / card 02 / card 01: Bread 22.62 / 17.49 / 19.91, Rolls 16.88 / 16.86 / 18.87, Croissants 19.90 / 19.61 / 21.03, Confectionery 22.58 / 23.18 / 25.66, Cakes 16.29 / 16.22 / 19.68, Seasonal bread 47.70 / 49.33 / 54.31. Saturday 24.8 / 19.4 / 21.6, Sunday 21.4 / 22.2 / 23.6, working days 19.4 / 19.1 / 21.8, Kiel Week 19.0 / 18.4 / 19.3, 24/31 Dec 28.4 / 45.6 / 50.8 (11 rows). Bread on Saturdays 32.8 / 18.4 (forecast 37 % too low), on Sundays 35.6 / 23.1 (21 % too high).
**Checks:** all 67 pass, 10 skipped because `data_private/kaggle_test.csv` is not on this computer (`uv run pytest checks/`). 8 new for `card05_huie` in `checks/test_linear_cards.py` (incl. "no weekday column left"), red before the notebook ran and green after. All 1,948 prepared test-year rows predicted; the Kaggle upload file was not made (no local test file).
**Verdict:** forecast REJECTED by the card's rule: overall worse (20.51 > 19.60) and bread 5.13 points worse (rule allows at most 1). Keep the weekday; card 02 stays the best linear card. In card 02 Saturday goes with +5 % bread and Sunday with −48 % (vs Monday); one flag averages them (−19.5 %) and is wrong on both days. Confectionery (+0.59) and 24/31 Dec (11 rows) look better only because card 02 overestimated Sundays in 2017/18. Finding: **accept** (draft by Huie, 2026-12-15, in the notebook's Result section): a clear negative result. The weekend is not one kind of day; Saturday and Sunday differ strongly for bread, so the plan needs the actual weekday.
**Commit:** see `git log -- 3_Model/huie-weekend.ipynb` (same commit as this entry).

## 2026-12-15: card 09 (Huie) card 02 + time trend
**Change vs. previous best:** card 02 + `trend` (years since 2013-07-01), nothing else.
**Data / features:** `0_DataPreparation/prepared_data.csv`; trend computed from the date in the notebook. Weekday, month, public holiday, day before holiday, 24 Dec, 31 Dec, Kiel Week, trend. No weather, no recent sales. Notebook `3_Model/huie-trend.ipynb`. The trend was found by searching the training years only (two practice years inside 2013-07 … 2017-07, +2.47 points there); the validation year was not looked at before this run.
**Config / seed(s):** OLS (statsmodels), one per product group on log(turnover), no randomness. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 on card 01's rows (B1). Kaggle file: refit on all training data (B6). Resampling of the difference: 2,000 resamples of whole weeks, seed 0.
**Validation result:** MAPE all groups 18.38 % (card 02: 19.60 %, card 01: 22.04 %, naive: 22.39 %, regression with observed weather: 19.31 %). 1.22 points better than card 02, 95 % range 0.05 to 2.42; better in 98 % of resampled years.
**By segment:** card 09 / card 02 / card 01: Bread 19.12 / 17.49 / 19.91, Rolls 11.94 / 16.86 / 18.87, Croissants 19.16 / 19.61 / 21.03, Confectionery 22.99 / 23.18 / 25.66, Cakes 13.62 / 16.22 / 19.68, Seasonal bread 50.83 / 49.33 / 54.31. Weekends 20.0 / 20.8, Kiel Week 22.5 / 18.4 (45 rows), 24/31 Dec 39.2 / 45.6 (11 rows), seasonal bread season 18.6 / 21.9. Sum of forecasts ÷ sum of sales: all 0.91 / 1.04, bread 0.84 / 0.94, rolls 0.94 / 1.09, cakes 0.93 / 1.07; by quarter 0.94 (Q3 2017) falling to 0.79 (July 2018). Trend per year: bread −4.2 %, rolls −5.8 %, croissants −6.6 %, confectionery −0.7 %, cakes −5.4 %, seasonal bread +1.3 %.
**Checks:** all 74 pass, 12 skipped because `data_private/kaggle_test.csv` is not on this computer (`uv run pytest checks/`). 7 new for `card09_huie` in `checks/test_linear_cards.py` (incl. the trend definition), red before the notebook ran and green after. All 1,948 prepared test-year rows predicted; the Kaggle upload file was not made (no local test file).
**Verdict:** forecast REJECTED by the card's rule: 1.22 points better overall (≥ 0.5), but bread (−1.63) and seasonal bread (−1.50) are more than 1 point worse. Card 02 stays the best linear card. The trend overshoots: the decline in 2017/18 was slower than in the training years, so card 09 forecasts 9 % too low overall and bread 16 % too low, getting worse over the year (22 % too low in July 2018); for the Kaggle year the line would go one year further. Finding: **accept** (draft by Huie, 2026-12-15, in the notebook's Result section): the sales level does shift between years and card 02 misses it (rolls +9 %, cakes +7 % too high), but a straight-line trend extrapolates too far, mostly for bread. A gentler way to follow the level would be a new card with its own rule; it would no longer be a fully fresh test on this validation year.
**Commit:** see `git log -- 3_Model/huie-trend.ipynb` (same commit as this entry).

## 2026-12-15: card 10 (Huie) card 02 + frozen trend (gentler follow-up of card 09)
**Change vs. previous best:** card 02 + `trend` (years since 2013-07-01), fitted as in card 09, but held at its value on the last training day when forecasting (validation: 2017-07-31, Kaggle file: 2018-07-31), nothing else.
**Data / features:** `0_DataPreparation/prepared_data.csv`; trend computed from the date. Weekday, month, public holiday, day before holiday, 24 Dec, 31 Dec, Kiel Week, trend. No weather, no recent sales. Notebook `3_Model/huie-frozen-trend.ipynb`. Chosen among three gentle variants in two practice years inside the training data (full 19.64 %, half 19.73 %, frozen 19.90 %, recent 2 years 21.80 %, card 02 22.11 %): frozen needs no extra number and was closest to the actual level. Not a fully fresh test: card 09's validation result was known when the card was written.
**Config / seed(s):** OLS (statsmodels), one per product group on log(turnover), no randomness. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 on card 01's rows (B1). Kaggle file: refit on all training data (B6). Resampling of the difference: 2,000 resamples of whole weeks, seed 0.
**Validation result:** MAPE all groups 17.93 % (card 02: 19.60 %, card 09: 18.38 %, card 01: 22.04 %, naive: 22.39 %, regression with observed weather: 19.31 %). 1.67 points better than card 02, 95 % range 0.72 to 2.63; better in 100 % of resampled years.
**By segment:** card 10 / card 02 / card 01: Bread 18.43 / 17.49 / 19.91, Rolls 11.83 / 16.86 / 18.87, Croissants 18.03 / 19.61 / 21.03, Confectionery 23.06 / 23.18 / 25.66, Cakes 13.18 / 16.22 / 19.68, Seasonal bread 50.65 / 49.33 / 54.31 (56 rows; −1.32 points, 95 % range −3.12 to +0.31). Weekends 19.5 / 20.8, Kiel Week 20.4 / 18.4 (45 rows), 24/31 Dec 40.0 / 45.6 (11 rows), seasonal bread season 18.6 / 21.9. Sum of forecasts ÷ sum of sales: all 0.93 / 1.04, bread 0.86 / 0.94, rolls 0.96 / 1.09, cakes 0.95 / 1.07.
**Checks:** all 80 pass, 14 skipped because `data_private/kaggle_test.csv` is not on this computer. 6 new for `card10_huie` in `checks/test_linear_cards.py`, red before the notebook ran. The independent refit first failed for seasonal bread because the check froze the trend at each group's own last sales day (2016-12-29) instead of the last training day as the card defines it; the check was corrected to the card's definition, the notebook was not changed. The Kaggle upload file was not made (no local test file).
**Verdict:** forecast REJECTED by the card's rule: 1.67 points better overall (≥ 0.5), bread −0.94 (within the limit), but seasonal bread −1.32 points (> 1; within chance on 56 rows, which does not change the verdict). Card 02 stays the best linear card. Freezing the trend removes part of card 09's overshoot but not all: forecasts 7 % too low overall, bread 14 % too low; the decline seems to have stopped in 2017/18. Finding: **accept** (draft by Huie, 2026-12-15, in the notebook's Result section): the level shift between years is real and worth a lot for rolls, croissants and cakes, but bread did not keep falling. Open for the team: whether the rule's per-group limit should account for small groups such as seasonal bread (future rules only).
**Commit:** see `git log -- 3_Model/huie-frozen-trend.ipynb` (same commit as this entry).

## 2026-12-21: card 03 (Hanif) card 02 + observed weather (best case)
**Change vs. previous best:** card 02 + `Temperatur`, `Bewoelkung`, `Windgeschwindigkeit`, `precipitation`, nothing else. Compared with card 02 as the card says (card 10 was adopted later as best card; see the side check).
**Data / features:** `0_DataPreparation/prepared_data.csv` (weather from `wetter.csv`, 26 filled days flagged, D2; precipitation from codes 50–99, D3). Observed weather, so a best case. Notebook `3_Model/card03-weather.ipynb`.
**Config / seed(s):** OLS (statsmodels), one per product group on log(turnover), no randomness. Fit 2013-07-01 to 2017-07-31, validation 2017-08-01 to 2018-07-31 on card 01's 1,841 rows (B1). Kaggle file: refit on all training data (B6). Resampling of the difference: 2,000 resamples of whole weeks, seed 42.
**Validation result:** MAPE all groups 19.31 % (card 02: 19.60 %, card 01: 22.04 %, naive: 22.39 %). It reproduces the older regression with weather exactly. 0.29 points better than card 02, 95 % range 0.01 to 0.56; better in 98 % of resampled years and in 8 of 12 months.
**By segment:** card 03 / card 02: Bread 17.53 / 17.49, Rolls 16.19 / 16.86, Croissants 19.16 / 19.61, Confectionery 23.29 / 23.18, Cakes 16.13 / 16.22, Seasonal bread 46.32 / 49.33 (56 rows). Kiel Week 19.1 / 18.4 (45 rows), 24/31 Dec 45.8 / 45.6 (11 rows).
**Side check (no rule, not a card):** card 10 + weather 17.74 % (card 10: 17.93 %); bread still 14 % and croissants 13.5 % too low.
**Checks:** all 103 pass. 9 new in `checks/test_linear_cards.py` (8 for `card03`, red before the notebook ran, and 1 on complete, flagged weather).
**Verdict:** forecast REJECTED by the card's rule (0.29 < 0.5 points). Weather stays out of the model. Review (fresh session, `3_Model/card03_review_report.md`): **accept**, all numbers reproduced, no leakage beyond the accepted best case. The gain rests mostly on seasonal bread (without it 0.21 points, 95 % range −0.04 to 0.44). With yesterday's weather (known the evening before) the gain is 0.20, so a real forecast would give roughly 0.2 to 0.29 points. Kiel Week got slightly worse (19.1 vs 18.4 %).
**Commit:** see `git log -- 3_Model/card03-weather.ipynb`.

## 2027-01-01: card 07, lever 1 (Huie): first neural network (Step 4, runs 1–3 of 15)
**Change vs. previous best:** model: card 10's linear regressions (one per group) → one neural network for all six groups, same features (weekday, month, product group one-hot; 5 event flags; trend held at the last fit day): 31 inputs.
**Data / features:** `0_DataPreparation/prepared_data.csv` + `huie-trend-feature.csv` (D13). Notebook `3_Model/card07_nn_huie/card07-nn-inputs.ipynb`, code `card07_nn.py`.
**Config / seed(s):** BatchNormalization → Dense 16 ReLU → Dense 16 ReLU → Dense 1; MSE, Adam lr 0.001, batch 32, ≤ 300 epochs, early stopping patience 20 (best weights restored). Target log(turnover) standardised on the fit rows. Seeds 0, 1, 2 (Keras `set_random_seed`, op determinism on). Step a: fit 2013-07-01 to 2016-07-31, early stopping on the holdout year 2016-08-01 to 2017-07-31 (1,832 rows); step b: refit to 2017-07-31 with the best epoch count.
**Holdout result (settings are compared here):** MAPE all groups, mean of 3 seeds **20.15 %** (seeds 22.92 / 19.28 / 18.26, spread 4.66) vs card 10's linear model refit on the same rows 17.62 % and the group average 32.09 %. Best epochs 10 / 43 / 59. Initial loss 1.14 (expected ≈ 1).
**By segment (holdout, network mean / linear):** Bread 20.49 / 18.02, Rolls 15.66 / 12.66, Croissants 21.24 / 18.35, Confectionery 24.88 / 22.97, Cakes 16.15 / 13.63, Seasonal bread 36.26 / 34.35. Sum of forecasts ÷ sales: all 1.01 / 0.98, bread 0.94 / 0.92, seasonal bread 0.73 / 0.84.
**Validation result:** computed and saved for the checks, not looked at (kept for the final comparison, card 07).
**Checks:** `checks/test_card07_nn.py`: 12 pass; 3 fail as expected (Kaggle file, Step 6).
**Verdict:** none yet (no decision at this step). The first network works but is 2.54 points worse than the linear model on the holdout year, in every group, and depends strongly on the seed. Next: + observed weather (runs 4–6).
**Commit:** see `git log -- 3_Model/card07_nn_huie/`.

## 2027-01-01: card 07, lever 1 (Huie): + observed weather (Step 5, runs 4–6 of 15)
**Change vs. previous best:** first network (Step 4) + `Temperatur`, `Bewoelkung`, `Windgeschwindigkeit`, `precipitation` as inputs (35 inputs), nothing else. Observed weather, so a best case.
**Data / features:** as Step 4. Notebook `3_Model/card07_nn_huie/card07-nn-inputs.ipynb`.
**Config / seed(s):** as Step 4, seeds 0, 1, 2. Rule (card 07, fixed before running): keep weather only if its holdout MAPE (mean of 3 seeds) is lower than the first network's by more than the larger seed spread.
**Holdout result:** **19.87 %** (seeds 22.46 / 19.00 / 18.14, spread 4.32) vs first network 20.15 % (spread 4.66): 0.29 points better, needed more than 4.66. Better with each seed (0.46 / 0.29 / 0.12). Best epochs 12 / 42 / 41. Side check: linear model (card 10's) + weather on the holdout year 17.91 % vs 17.62 % without (seasonal bread 43.57 vs 34.35 %).
**By segment (holdout, weather / first):** Bread 19.92 / 20.49, Rolls 15.18 / 15.66, Croissants 21.37 / 21.24, Confectionery 24.89 / 24.88, Cakes 15.55 / 16.15, Seasonal bread 36.50 / 36.26. Sum of forecasts ÷ sales: bread 0.97 / 0.94, seasonal bread 0.76 / 0.73.
**Validation result:** computed and saved, not looked at.
**Checks:** `checks/test_card07_nn.py`: 12 pass; 3 fail as expected (Kaggle file, Step 6).
**Verdict:** weather **not kept** by the lever rule (0.29 < 4.66). Lever 1 choice: the first network (card 10's features). Seed 0 stops early in both settings (best epoch 10 / 12), so the spread comes mostly from the seed, a point for lever 2. Still about 2.5 points worse than card 10's linear model on the holdout year.
**Commit:** see `git log -- 3_Model/card07_nn_huie/`.

## 2027-01-01: card 07, lever 1 (Huie): final comparison with card 10 and Kaggle file (Step 6, runs 7–9 of 15)
**Change vs. previous best:** card 10's linear regressions → the first neural network (lever 1 choice, no weather), same features.
**Data / features:** as Step 4. Notebook `3_Model/card07_nn_huie/card07-nn-inputs.ipynb`.
**Config / seed(s):** as Step 4; seeds 0, 1, 2, each refit to 2017-07-31 with its own best epoch count (10 / 43 / 59). Kaggle: refit to 2018-07-31 with the same epoch counts, trend held at 2018-07-31, submission = mean of the 3 seeds.
**Validation result:** MAPE all groups **19.00 %** (seeds 18.90 / 18.38 / 19.72, spread 1.35) vs card 10 17.93 %, card 02 19.60 %, card 01 22.04 %. 1.07 points worse than card 10.
**By segment (network mean / card 10):** Bread 19.32 / 18.43, Rolls 12.92 / 11.83, Croissants 19.08 / 18.03, Confectionery 24.23 / 23.06, Cakes 14.75 / 13.18, Seasonal bread 49.06 / 50.65 (seed spread 7.52). Sum of forecasts ÷ sales: all 0.98 / 0.93, bread 0.90 / 0.86.
**Checks:** `checks/test_card07_nn.py`: all 15 pass (Kaggle file included). Full suite: 111 pass, 13 fail (other cards' local Kaggle files, not present in this checkout; unrelated).
**Verdict:** forecast **REJECTED** by the card's rule (not 1 point better, not better than the spread; no group more than 2 points worse). Card 10 stays the best card. The network beats card 02 and card 01 and is less too low for bread (10 % vs 14 %). Holdout and validation year agree on the ranking. Kaggle upload file made locally (1,830 ids), not uploaded. Budget: 9 of 15 runs used.
**Commit:** see `git log -- 3_Model/card07_nn_huie/`.
**Review and verdict (2027-01-01):** `/review-results`, not independent (same session), report `3_Model/card07_nn_huie/card07_review_report.md`. All numbers reproduced. New: 24/31 Dec 122.7 % vs card 10 40.0 % (11 rows; both Sundays in 2017, never seen in training); without them 0.58 points worse. Averaged seed forecasts 18.24 %. Kaggle file not to be uploaded (31 Dec 2018 seeds differ 5–12×). Verdict (Huie): **forecast rejected, finding accept.**

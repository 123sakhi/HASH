# Agentic Data Science Canvas

**Project:** HASH: bakery sales forecast
**Team:** Hanif Ahmed Sakhi, Afifa Khalid, Huie Feng, Saikiran Panchireddi
**Version:** 2026-12-01

> Owners: 👤 human decides · 🤖 agent drafts, human approves.
> Keep each block short. Details go in linked files; decisions go in `DECISIONS.md`.

---

## Problem

### 1. Decision 👤
<!-- Who decides what, when and how often? What happens today without this analysis? -->
- **Who:** the branch's operations manager decides; the head baker carries out the plan. Head office is not involved in daily quantities.
- **What:** one quantity per product group (all six groups) for the whole next day.
- **When / how often:** once per day, in the afternoon (about 14:00–15:00) for the next day, so the night shift can start baking in the evening.
- **Assumption:** the exact time is the team's estimate; the client has not specified it (see Open questions).
- **Today without this analysis:** assumed: the manager bakes roughly what sold on the same weekday last week, adjusted by experience. Team assumption, to confirm with the client (see Open questions).

### 2. Questions 👤
<!-- The analysis questions that would change the decision. For each: what the data can answer, and what it cannot. -->
- **Main question:** How much turnover will each of the six product groups make tomorrow?
  - *Data can answer:* daily turnover per product group, 2013-07-01 to 2018-07-31.
  - *Data cannot answer:* number of pieces (no prices, no piece counts); unsold or sold-out goods (only actual sales are recorded, not quantities baked). Price changes over 2013–2019 may shift turnover patterns without any change in demand.
  - The operations manager converts the turnover forecast into pieces using current prices and experience.
- **Sub-questions (all four change the plan; evidence in `FINDINGS.md`):**
  - (a) **Weekday:** how much does turnover differ Monday to Sunday per group? Strong effect (e.g. Sunday bread −40 %, Sunday rolls +48 %).
  - (b) **Season and holidays:** summer vs. winter, seasonal bread season, Christmas/New Year. Very large effects (e.g. cakes on 31 Dec about 7× a normal day), but *data cannot answer reliably:* only ~5 occurrences per holiday; Easter, Pentecost and school holidays not yet checked.
  - (c) **Weather:** do temperature and cloud cover change turnover? Small effects in opposite directions (warmer: rolls +0.6 % per °C, cakes −0.7 % per °C). *Data cannot answer:* effect of a weather **forecast**, which is all that is known at decision time.
  - (d) **Kiel Week:** extra turnover during Kiel Week? Strong for rolls (+21 %) and croissants (+26 %). *Data cannot answer reliably:* only 5 Kiel Weeks.

### 3. Audiences 👤
<!-- Who receives which result, in which form? At least: the decision-maker and the technical reader. -->
- **Operations manager (decision-maker):** a daily table, one row per product group, with the forecast turnover and a range ("between X and Y") that shows how sure the forecast is.
- **Technical reader (course instructors, other teams):** notebooks that run top to bottom, plus a short model report (model card).
- **Course presentation:** slides in `4_Presentation`.

### 4. Success 👤
<!-- Metric(s), the baseline to beat, what is good enough to act on. Which errors are worse than others? -->
- **Metric:** MAPE per product group (main metric, the course grades on it), plus MAE per product group, because MAPE exaggerates errors on small values (e.g. seasonal bread).
- **Baselines to beat:** (1) "same weekday last week" as the minimum bar; (2) the course's linear regression as the next step. A model that does not beat (1) is not worth using.
  - Limit: in the Kaggle test year no recent sales are available, so (1) can only be scored on our own validation period, not on Kaggle (see block 6).
- **Costlier errors:** depends on the product group. For fresh daily goods (bread, rolls, croissants) baking too little is assumed worse than too much. MAPE treats both directions equally, so this shapes how we read and present results, not the training. Client to confirm.
- **Segments reported separately:** weekends, Kiel Week, 24 and 31 December, the seasonal bread season. Limit: only ~5 Kiel Weeks and ~5 New Year's Eves, so these scores are noisy.

---

## Data and method

### 5. Data 🤖
<!-- Sources, unit of observation, period covered, keys, known gaps. Link the data fact sheet. -->
- **Sources:** course sales, weather and Kiel Week files; Schleswig-Holstein public holidays from the Python package `holidays`.
- **Unit:** one row per date and product group; key `id` = `YYMMDD` + group.
- **Period:** training 2013-07-01 to 2018-07-31 (9,334 rows); Kaggle test year 2018-08-01 to 2019-07-30: Kaggle's test file has 1,830 rows (no rows on 10 closed days; seasonal bread only 1 Nov to 28 Dec 2018). Our prepared test year has 1,948 rows, and uploads keep only Kaggle's ids (D12).
- **Gaps:** 38 days without any sales (mostly holidays); confectionery missing on 53 days; seasonal bread only Oct–Jan; 26 days with filled weather.
- **Prepared table:** `0_DataPreparation/prepared_data.csv`, built by `0_DataPreparation/data-preparation.ipynb`.

### 6. Known in advance 👤
<!-- What information is available at the moment the result is needed? Everything else is leakage. -->
- **Moment:** about 14:00 the day before the forecast day.
- **Known then:** calendar (date, weekday, month, holidays), Kiel Week dates, a weather *forecast* for tomorrow, and sales **up to and including yesterday**.
- **Not known then:** today's complete sales, tomorrow's actual weather, tomorrow's sales of any product group.
- **Weather:** our data has only observed weather. We use it and label results as a **best case** (a real forecast is less accurate), and also run the model without weather to see what weather adds at most.
- **Kaggle test year (2018-08-01 to 2019-07-31):** sales are withheld, so recent-sales features (lags) are not available there. A Kaggle model can only use calendar, Kiel Week and weather, or sales from before 2018-08-01. Our own validation must follow the same rule if we want its score to predict the Kaggle score.
- **New features (week 4):**
  - Saikiran: school holidays SH. Idea: more sales in the holidays (people on vacation, tourists in Kiel). 0/1 column `school_holiday`. Dates from openholidaysapi.org (mainland dates, not the islands). Known years before, so no leakage. Kiel Week was never in the holidays.
  - Huie: weekend. Idea: Saturday and Sunday differ strongly from Monday–Friday, which are almost the same (FINDINGS, Week 3). 0/1 column `is_weekend` (1 = Saturday or Sunday). Comes from the calendar, so known in advance, no leakage.
  - Hanif: start of month. Idea: more money right after payday, so more sales on days 1–3. 0/1 column `start_of_month`. Comes from the calendar, so known in advance, no leakage. Result: no clear effect in any product group (−1 % to +2 %, all p > 0.1), see `0_DataPreparation/hanif-start-of-month.ipynb`.
  - Hanif: university lecture periods (CAU). Idea: more students in town during lectures. 0/1 column `uni_lectures`. Fixed years ahead, so no leakage. Result: bread, rolls, croissants about 10 % *lower* on lecture days (significant, p ≤ 0.007; cakes unclear, confectionery not significant); regression MAPE 19.31 → 19.08 %, see `0_DataPreparation/hanif-university-lectures.ipynb`.
- **Leakage check of all features (2026-12-01):** calendar features, Kiel Week, holidays, school holidays, seasonal bread season and weekend are known in advance. Observed weather is not (accepted as best case, see above). Filled weather days use the weather of the day *after* the forecast day (13 training days), see Open questions.

### 7. Data decisions 👤
<!-- Joins, missing values, encodings, exclusions, each with a reason. Link the entries in DECISIONS.md. -->
Decided 2026-11-17 (D1–D7, see `DECISIONS.md`):
- **D1 Missing rows:** keep only existing sales rows; no zeros for closed days or products not offered.
- **D2 Missing weather:** fill temperature, cloud cover and wind by interpolation between neighbouring days; flag `weather_filled`.
- **D3 Weather code:** `precipitation` = 1 for codes 50–99; missing code counts as no precipitation.
- **D4 Holidays:** SH public holidays (`holidays` package), day before a holiday, 24 Dec, 31 Dec. School holidays later.
- **D5 Features:** weekday, month, Kiel Week, holidays, seasonal bread season (Oct–Jan), weather, precipitation, temperature band (cold <10 °C, mild 10–20 °C, warm ≥20 °C; cut points a draft). No lag features yet.
- **D6 Test year:** same features built for 2018-08-01 to 2019-07-31, turnover empty.
- **D7 Output:** `0_DataPreparation/prepared_data.csv`; checks in `checks/test_prepared_data.py`.

Week 4 (team still has to agree):
- **D8 School holidays:** `school_holiday` = 1 for every day in the SH school holidays (weekends too), also for the test year. Notebook: `0_DataPreparation/saikiran-school-holidays.ipynb`.
- **D9 Weekend:** `is_weekend` = 1 if `weekday_num` is 5 or 6 (Saturday, Sunday), else 0; also for the test year. Public holidays on weekdays stay 0 (they have their own flag). Not used next to `weekday` (both together repeat the same information); whether it replaces `weekday` is tested in the main model. Built by Huie.
- **D10 Start of month:** `start_of_month` = 1 on days 1–3 of every month, else 0; also for the test year. No clear effect found, so only a candidate: tested once in the main model, dropped if validation MAPE does not improve. Built by Hanif.
- **D11 University lectures:** `uni_lectures` = 1 on CAU lecture days (Christmas break = 0), else 0; also for the test year. Dates in `0_DataPreparation/hanif-university-lecture-dates.csv` with source and confidence; some are estimated. Candidate for card 08. Built by Hanif.
- **D13 Trend:** `trend` = years since 2013-07-01 (days / 365.25), also for the test year. Two frozen versions, held at the last training day as in card 10: `trend_frozen_valid` (2017-07-31, validation split) and `trend_frozen_kaggle` (2018-07-31, Kaggle file). Use each only with its split. Notebook `0_DataPreparation/huie-trend.ipynb`, file `huie-trend-feature.csv`, checks `checks/test_trend.py`. Built by Huie.

### 8. Checks 🤖
<!-- Checkpoints and the invariants that must hold at each (row counts, keys, date ranges, IDs, baseline). Link checks/. -->
- **Analysis plan:** `issues/plan-bakery-forecast.md` (hypotheses, split, checkpoints; checkpoints proposed 2026-12-01, team to confirm).
Run with `uv run pytest checks/` (42 checks, all passing on 2026-12-01).
- **Features:** school holidays, weekend, start of month each match an independent calendar source (`test_school_holidays.py`, `test_is_weekend.py`, `test_start_of_month.py`).
- **Predictions (card 01):** one prediction per validation row and per test id, predictions recomputed from training rows only (no leakage), metrics recomputed by hand, naive reproduces 22.4 % (`test_card01_average_baseline.py`).
- **Load:** sales file loads with the expected columns (`test_data_loads.py`).
- **Prepared table** (`test_prepared_data.py`): training rows and turnover equal the raw sales file; one row per date and product group; correct date ranges; every test-year day present for groups 1–5; `id` matches date and group; no missing features; turnover > 0 in training and empty in test; weekday, Kiel Week, 24/31 Dec match the calendar and raw file; weather within plausible ranges.

---

## Evidence and action

### 9. Experiments 🤖
<!-- Experiment cards and their status; best result so far vs. baseline. Link experiments/LOG.md. -->
- **Baseline (linear regression per group, `2_BaselineModel/baseline-model.ipynb`):** validation MAPE 19.3 % vs. naive "same weekday last week" 22.4 %. Beats naive for 5 of 6 groups, not for rolls (16.2 % vs. 13.7 %). Details in `experiments/LOG.md`.
- **Experiment cards (Week 5, `issues/`):** 01 average baseline ✅ (22.0 %, accepted after review as the end-to-end pipeline; about as good as naive 22.4 %, not clearly better) · 02 regression with calendar and events · 03 + weather · 04 + school holidays · 05 weekend instead of weekday · 06 + start of month · 08 + university lectures · 07 neural network (Week 8). Cards are a draft for the team to approve.
- **Week 6 linear cards (`3_Model/`):**
  - [card 02](issues/02-linear-regression-calendar-events.md), linear regression with calendar, holidays and Kiel Week (no weather): **19.60 %**. Forecast adopted as the weather-free calendar model, finding **accept**. It beats card 01 by 2.44 points, but not the regression with weather (19.31 %).
  - [card 08 (Hanif)](issues/08-hanif-add-university-lectures.md), card 02 + university lectures: **19.37 %**. Forecast **rejected** (0.23 points < 0.5), finding **drop for now**: within chance, fake dates do almost as well, and it depends on estimated dates.
  - [card 04 (Saikiran)](issues/04-saikiran-add-school-holidays.md), card 02 + school holidays: **19.59 %**. Forecast **rejected** (0.01 points < 0.5), finding **accept**: holidays go with more rolls and croissants, but about half of the holiday days are in July/August, which the month already covers, and in 2017/18 the holiday effect was smaller. So the forecast doesn't get better.
  - [card 05 (Huie)](issues/05-huie-weekend-instead-of-weekday.md), weekend flag instead of weekday: **20.51 %**. Forecast **rejected**, finding **accept** (bread 5.1 points worse).
  - [card 09 (Huie)](issues/09-huie-add-trend.md), card 02 + time trend: **18.38 %**. Forecast **rejected** (bread and seasonal bread more than 1 point worse), finding **accept**.
  - [card 10 (Huie)](issues/10-huie-frozen-trend.md), card 02 + frozen trend: **17.93 %**. Forecast rejected by its rule (seasonal bread −1.32), finding **accept**, then **adopted as best card by Huie (2026-12-15), overriding the rule; confirmed by the team (2027-01-01).** Forecasts bread and croissants about 14 % too low.
  - [card 03 (Hanif)](issues/03-add-weather.md), card 02 + observed weather (best case): **19.31 %**. Forecast **rejected** (0.29 points < 0.5, but probably real: 95 % range 0.01 to 0.56). On card 10 weather adds 0.19 points and does not fix the bread shortfall.
  - Afifa: no card yet.
- **Week 8 neural network ([card 07](issues/07-neural-network.md), `3_Model/card07_nn_huie/`):**
  - Lever 1, inputs (Huie): one network for all six groups on card 10's features (BatchNorm → 16 → 16 → 1, 3 seeds, early stopping on the holdout year 2016-08 to 2017-07, 9 of 15 runs). + weather not kept. Validation **19.00 %** (spread 1.35) vs card 10 17.93 %: forecast **rejected**, finding **accept**. Fails on 24/31 Dec on weekdays never seen in training (122.7 % vs 40.0 %, 11 rows); Kaggle file not uploaded. Review not independent.
  - Levers 2 (learning rate, batch size, epochs), 3 (size), 4 (regularisation): to be claimed.
- **Kaggle (2026/27 competition, Team 2, public score; a check only, never used to choose):** card 01 19.5 %, card 02 19.0 %.
- **Best so far:** card 10 (17.93 %, confirmed by the team 2027-01-01; the first neural network, card 07, is 1.07 points worse), then card 03 with observed weather (19.31 %, best case, rejected) and card 02 (19.60 %). Card 10 bakes too little bread, rolls and croissants on 64 % of days (card 02: 41 %). If a euro of shortfall costs more than about 1.2× a euro of leftovers, card 02 is cheaper for them (`3_Model/hanif-error-measures.ipynb`, Week 7). Next: the team decision call.

### 10. Findings 🤖
<!-- What we learned, how sure we are, and what the data cannot tell. -->
See `FINDINGS.md` (running log, one section per week, with a summary table per factor and product group).

### 11. Recommendation 👤
<!-- What the decision-maker should do, under which conditions. Signed off by the team. -->

---

## Open questions
<!-- Parking lot. Each item names who resolves it. -->
- Price data per product group, to convert turnover into pieces (later improvement). Resolves: team, if the bakery can provide it.
- Exact time of the daily baking decision (assumed 14:00–15:00 the day before). Resolves: team, ideally confirmed with the client.
- How the manager decides today (assumed: same weekday last week plus experience). Resolves: client.
- Whether baking too little is really worse than too much, and for which groups. Resolves: client.
- Filled weather uses the day after the forecast day (interpolation, 13 training days): accept as part of the weather best case, or fill only from earlier days? Resolves: team.
- Recent-sales features: build two model versions (with lags for real use, without lags for Kaggle) or only the Kaggle-compatible one? Resolves: team, when building the model.

## Decision log
See `DECISIONS.md`.

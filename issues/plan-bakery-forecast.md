# Analysis plan: bakery sales forecast

*Status: draft from Week 4, updated in Week 5 (2026-12-01). The checkpoints below are proposed and need the team's confirmation in the Week 5 session before experiment cards are built on them.*

## Decision and questions
Every afternoon the operations manager decides how much of each of the six product groups to bake for the whole next day. We forecast tomorrow's turnover per product group and check which factors (weekday, season and holidays, weather, Kiel Week) change that forecast enough to change the plan.

## Hypotheses
Written before any model result is seen. Each is tested as one experiment card that adds or changes one thing; the decision rule applies to validation MAPE (all groups).

1. **Calendar alone beats the naive forecast.** An average per product group, weekday and month is better than "same weekday last week". *Test:* card 1 vs. naive. *Expected:* lower MAPE. *Rule:* if not, the calendar features are not enough and we rethink before adding more. **Result (card 01, Week 5): not confirmed:** 22.0 % vs naive 22.4 %, a difference within chance, and worse for rolls and seasonal bread. Whether to rethink is for the team (see Open questions).
2. **Holidays and special days help.** Public holidays, the day before a holiday, 24 and 31 December. *Expected:* lower MAPE, especially on these days. *Rule:* keep if overall MAPE drops by at least 0.5 points, or the special-day segment improves without any group getting more than 1 point worse.
3. **Kiel Week helps rolls and croissants.** *Expected:* better Kiel Week segment. *Rule:* as in 2, with the Kiel Week segment.
4. **School holidays help** (D8). *Expected:* lower MAPE for rolls and croissants. *Rule:* as in 2.
5. **Weather helps a little** (temperature, cloud cover, precipitation; observed weather = best case). *Expected:* small gain, mostly rolls and cakes. *Rule:* keep only if MAPE drops by at least 0.5 points; report results with and without weather.
6. **Weekend flag instead of weekday** (D9). *Expected:* no gain or worse for bread and confectionery. *Rule:* replace `weekday` only if MAPE is not worse.
7. **Start of month** (D10). *Expected:* no gain. *Rule:* drop unless MAPE drops by at least 0.5 points.
8. **University lecture periods** (D11, card 08; *added in Week 5, after the Week 4 analysis, so not written before seeing a result*). Week 4 found bread, rolls and croissants about 10 % lower on CAU lecture days (significant, p ≤ 0.007), and a first test in the regression lowered MAPE from 19.31 % to 19.08 %. *Expected:* small gain, mostly rolls and croissants. *Rule:* keep if MAPE drops by at least 0.5 points and no group is more than 1 point worse; discuss with the team if the gain is smaller but consistent.
9. **A non-linear model (neural network, Week 8) beats linear regression.** *Rule:* adopt if MAPE is at least 1 point lower and no group is more than 2 points worse.

## Target and unit
Turnover of one product group on one day (one row = date × product group), forecast at about 14:00 the day before. Forecast in turnover, not pieces.

## Data and known in advance
Sales, weather and Kiel Week files from the course, public holidays, school holidays. Data decisions D1–D10 in `DECISIONS.md` (only existing sales rows, interpolated weather with a flag, missing weather code = no precipitation, holiday flags, test-year rows built with the same features). Known in advance (canvas block 6): calendar, holidays, school holidays, Kiel Week, weather forecast (we use observed weather as a best case). **Not** usable for the Kaggle test year: any recent sales.

## Split and evaluation
- **Split by time, never shuffled** (B1): train 2013-07-01 to 2017-07-31, validate 2017-08-01 to 2018-07-31. The validation year mirrors the Kaggle test year (a full year, August to July).
- All comparisons and tuning use the validation year only.
- The Kaggle test year is predicted only after a model is chosen, by retraining on all training data (B6). It is submitted, never used for choosing.

## Baseline and success
- **Naive baseline:** same weekday last week (validation MAPE 22.4 %).
- **Card 1 baseline:** average per product group, weekday and month (lag-free).
- **Current best:** linear regression per group (19.3 %).
- **Metric:** MAPE per product group and overall; MAE per group as a second view (MAPE exaggerates errors on small values such as seasonal bread).
- **Segments reported separately:** weekends, Kiel Week, 24 and 31 December, seasonal bread season.
- **Good enough:** beats the naive forecast overall and for at least 5 of 6 groups; any model used for the manager must beat the naive forecast for bread, rolls and croissants.

## Checkpoints
Proposed (team to confirm):

| Checkpoint | Checks | Independent source of truth |
|---|---|---|
| Load | sales file has the expected columns and 9,334 rows | dataset README |
| Merge / prepared table | one row per date and product group; training turnover equals the raw file; Kiel Week and 24/31 Dec match the calendar | raw sales file, Python calendar, `kiwo.csv` |
| Features | each feature has one row per day 2013-07-01 to 2019-07-31 and matches an independent calculation | Python `datetime`/`calendar`, holiday sources |
| Split | training ends 2017-07-31, validation is exactly 2017-08-01 to 2018-07-31, no date in both | fixed dates from B1 |
| No leakage | validation predictions do not change if validation turnover is set to empty | the model's own inputs |
| Predictions | one prediction per validation row and per Kaggle test `id`; no missing or negative values; ids match the test-year rows | prepared test-year rows (1,948) and Kaggle's `test.csv` (1,830 ids, kept out of the repo) |
| Metrics | MAPE recomputed by hand on a few rows equals the reported value; naive MAPE reproduces 22.4 % | hand calculation, LOG entry |

## Out of scope
Price data and conversion into pieces, unsold goods, other branches, real weather forecasts (we only have observed weather), intraday planning.

## Open questions
- Lag features: one Kaggle-compatible model only, or a second version with recent sales for real use? *Resolves:* team, Week 6.
- Filled weather days use the day after the forecast day (13 days): accept or fill only from earlier days? *Resolves:* team.
- D8–D11 (school holidays, weekend, start of month, university lectures) still need team agreement. *Resolves:* team, Week 5 session.
- Hypothesis 1 not confirmed (card 01 about as good as naive): rethink the calendar features first, or go on to card 02, since the linear regression (19.3 %) already beats naive? *Resolves:* team, Week 5 session.
- Afifa has no Week 4 feature yet (each member chooses one, block 6). *Resolves:* Afifa and the team, Week 5 session.

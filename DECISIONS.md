# Decisions

Newest first. One entry per decision taken at a stop point.

## 2027-01-01: Card 07, lever 1 (Huie, neural network): rejected, finding accepted
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: validation MAPE 19.00 % (mean of 3 seeds, spread 1.35) vs card 10 17.93 %, so 1.07 points worse (week resampling: 95 % range 0.27 to 2.19 worse; worse in 99.9 % of resampled years); no group more than 2 points worse. Finding: **accept**. Card 10 stays the best card. Lever 1 choice for lever 2: the first network (card 10's features); + observed weather was not kept (holdout 0.29 points better, needed more than the seed spread 4.66). **The Kaggle file `card07_submission_kaggle.csv` is not uploaded as it is.**
**Reason:** The network beats card 02 (19.60 %) and card 01 (22.04 %) and is less too low for bread (10 % vs 14 %), but it is worse than card 10 in five of six groups. The review (`3_Model/card07_nn_huie/card07_review_report.md`) found that it fails on 24/31 December on a weekday never seen in training (122.7 % vs 40.0 % on 11 rows; about 0.5 of the 1.07 points), and that on 31 Dec 2018 (a Monday) the seeds' Kaggle forecasts differ by a factor of 5 to 12.
**Alternatives considered:** use the average of the 3 seeds' forecasts as the score (18.24 %, still worse than card 10; the rule uses the mean of the seeds' MAPEs); upload the Kaggle file as a check anyway (no: 31 Dec 2018 is broken); spend the 6 remaining runs on more input settings (not planned in the card, so not done).
**Decided by:** Huie (2027-01-01), following the review's recommendation. The review was not independent (same session and agent that built the card); a teammate should go through it again.

## 2027-01-01: Card 07 (neural network): best card, lever, budget and early stopping
**Canvas block:** 9
**Decision:** Fixed before any training (details in `issues/07-neural-network.md`):
- **Best card = card 10** (17.93 %). This confirms the 2026-12-15 adoption of card 10; the network is compared against it and starts from its features.
- **Lever owners:** 1 inputs = Huie; 2 learning rate / batch size / epochs, 3 size, 4 regularisation: still to be claimed.
- **Budget: 15 runs per lever owner.** One run = one seed of one setting; early stopping + its refit count as one run.
- **Early stopping on a holdout year** (2016-08-01 to 2017-07-31), fit on 2013-07-01 to 2016-07-31; then refit on all rows to 2017-07-31 with the found epoch count and predict card 01's validation rows. Settings within a lever are compared on the holdout year only.
- **Lever 1 settings (Huie):** first network, then + observed weather (3 seeds each); 9 of 15 runs planned with the Kaggle file.
- **Decision rule:** mean of 3 seeds at least 1 point better than card 10, better by more than the seed spread, no group more than 2 points worse.
**Reason:** Early stopping on the validation year would tune on the rows we are scored on and make the network look better than it is. The refit gives the network the same data as card 10, so the comparison is fair.
**Alternatives considered:** card 11 as best card (not merged, not a fresh test); early stopping on the validation year (leakage into the score); no refit (one year less data than card 10); counting the refit as a second run (only about 2 settings in 15 runs).
**Decided by:** the team (reported by Huie, 2027-01-01); refit and lever 1 settings: Huie.

## 2027-01-01: Trend feature (D13)
**Canvas block:** 6, 7
**Decision:** Huie documents the trend as a feature of its own, see D13: `trend` = years since 2013-07-01 (days / 365.25) for every day 2013-07-01 to 2019-07-31, plus `trend_frozen_valid` (held at 2017-07-31) and `trend_frozen_kaggle` (held at 2018-07-31). File `0_DataPreparation/huie-trend-feature.csv`, notebook `0_DataPreparation/huie-trend.ipynb`, checks `checks/test_trend.py`.
**Reason:** Card 10 (frozen trend) is the adopted best card, and later cards (card 07, neural network) need the same trend from one checked place instead of rebuilding it. The yearly level (training data, year 13/14 = 100) shows why it helps: rolls 83, croissants 88, cakes 86 in 2017/18, mostly from one step between 2014/15 and 2015/16; bread recovered in 2017/18 (+6.0 %), which is why the trend is held, not extended. Comes from the calendar, so known in advance; the frozen columns are held at the last day of their own training data, so no leakage if each is used only with its split.
**Alternatives considered:** keep building the trend inside each model notebook (risk of different definitions, or freezing at the wrong date); one frozen column only (the freeze day depends on the split, so one column would be wrong for one of them); add it to `prepared_data.csv` (team to agree).
**Decided by:** Huie. Team still has to agree.

## 2026-12-21: Card 03 (Hanif, observed weather): rejected
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: 19.31 % vs 19.60 % for card 02, so 0.29 points better (95 % range 0.01 to 0.56; the rule needs 0.5), and no group is more than 1 point worse. Weather is not added to the model.
**Reason:** The gain is small (better in 98 % of resampled years, 8 of 12 months) and rests mostly on seasonal bread (+3.0 points, 56 rows); without it, 0.21 points (95 % range −0.04 to 0.44). With yesterday's weather instead of the observed one, 0.20 points. Review: **accept**. It is a best case, because observed weather is not known the evening before. On card 10 it adds 0.19 points and does not fix the bread shortfall (side check).
**Alternatives considered:** add weather anyway as a best case (would be a deliberate exception, as with card 10; team's call); weather only for rolls and croissants (not tested, a new card).
**Decided by:** Hanif (draft). Team confirms in the decision call.

## 2026-12-15: Adopt card 10 (frozen trend) as the best card, overriding its decision rule
**Canvas block:** 9
**Decision:** Card 10 (card 02 + trend held at the last training day) is **adopted** as our best card and replaces card 02 as the reference for later cards and for the Kaggle submission. This **overrides** card 10's own decision rule, which rejected it (entry below): the rule was fixed before running and is not changed; this is a deliberate exception, recorded as such.
**Reason:** Lowest validation MAPE of all cards: 17.93 % vs 19.60 % for card 02 and 22.04 % for card 01 (1.67 points better than card 02, 95 % range 0.72 to 2.63, better in all 2,000 resampled years). Clearly better for rolls (+5.0 points), cakes (+3.0) and croissants (+1.6). It failed the rule only on seasonal bread (−1.32 points, limit 1), which rests on 56 validation rows and is within chance (95 % range −3.12 to +0.31). Bread is −0.94 points, within the limit.
**Known risks, accepted with this decision:** forecasts are 7 % too low overall and **bread 14 % too low** (card 02: 6 % too low), and too little bread is the costlier direction (block 4). If the decline has stopped, the frozen level stays too low; if sales recover, more so. Not a fully fresh test: the card was written after card 09's validation result was known.
**Alternatives considered:** keep card 02 as the rule says (safer for bread, 1.67 points worse overall); card 09 full trend (18.38 %, also rejected, larger bread gap); a level adjustment only for rolls, croissants and cakes (new card, not tested).
**Decided by:** Huie (2026-12-15). To be confirmed by the team in the decision call, where the adopted cards are compared per product group (Week 6 task).

## 2026-12-15: Card 10 (Huie, frozen trend): rejected, finding accepted
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: 17.93 % vs 19.60 % for card 02, so 1.67 points better (95 % range 0.72 to 2.63), bread −0.94 (within the limit), but seasonal bread −1.32 points (rule allows at most 1). Finding: **accept**. Card 02 stays the best linear card. The rule is applied as written, although card 10 has the lowest MAPE so far and the seasonal bread gap is within chance (56 rows, 95 % range −3.12 to +0.31).
**Reason:** Holding the trend at the last training day keeps the gain for rolls (+5.0), cakes (+3.0) and croissants (+1.6) and removes part of card 09's overshoot, but forecasts are still 7 % too low overall and bread 14 % too low: the decline seems to have stopped in 2017/18. Too little bread is the costlier direction.
**Alternatives considered:** half trend (19.73 % in the practice years, needs an extra number); recent 2 years only (21.80 %); adopt anyway because the seasonal bread gap is within chance (no: the rule was fixed before running). Open for the team: whether future rules should treat small groups (seasonal bread) differently, and whether a level/trend only for rolls, croissants and cakes is worth a new card (no longer a fresh test on this validation year).
**Decided by:** Huie (draft). Team confirms in the decision call.

## 2026-12-15: Card 09 (Huie, time trend): rejected, finding accepted
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: 18.38 % vs 19.60 % for card 02, so 1.22 points better (95 % range 0.05 to 2.42), but bread (−1.63) and seasonal bread (−1.50) are more than 1 point worse (rule allows at most 1). Finding: **accept**. Card 02 stays the best linear card. The rule is applied as written, although the overall MAPE is the lowest so far.
**Reason:** Sales fall over the years (trend per year: bread −4 %, rolls −6 %, croissants −7 %, cakes −5 %), and card 02 misses that (rolls 9 %, cakes 7 % too high). But in 2017/18 the decline was slower, so the straight line overshoots: 9 % too low overall, bread 16 % too low, 22 % too low by July 2018. Too little bread is the costlier direction, and the Kaggle year would extend the line one more year.
**Alternatives considered:** adopt anyway because of the overall gain (no: the rule was fixed before running and bread matters most); trend only for rolls and cakes, a dampened trend or fitting on recent years only (not tested; each would be a new card with its own rule, and no longer a fully fresh test on this validation year).
**Decided by:** Huie (draft). Team confirms in the decision call.

## 2026-12-15: Card 05 (Huie, weekend flag instead of weekday): rejected, finding accepted
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: 20.51 % vs 19.60 % for card 02, so 0.90 points worse (95 % range 0.52 to 1.32 points worse), and bread is 5.13 points worse (rule allows at most 1). Finding: **accept**, a clear negative result. We keep the weekday; card 02 stays the best linear card.
**Reason:** Saturday and Sunday are very different days for bread (+5 % and −48 % compared with Monday in card 02). One weekend flag averages them, so it forecasts bread 37 % too low on Saturdays and 21 % too high on Sundays. Confectionery and 24/31 Dec look better only because card 02 overestimated Sundays in 2017/18.
**Alternatives considered:** add `is_weekend` on top of the weekdays (changes nothing, it equals Saturday + Sunday); weekend flag only for groups without a Saturday/Sunday split (not tested, would be a new card with its own rule).
**Decided by:** Huie (draft). Team confirms in the decision call.

## 2026-12-08: Card 04 (Saikiran, school holidays): rejected, finding accepted
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule: 19.59 % vs 19.60 % for card 02, so only 0.01 points better (rule needs 0.5; 95 % range −0.68 to +0.66). Review finding: **accept**, it's a valid negative result. Card 02 stays our weather-free calendar model.
**Reason:** In the training years school holidays go with more rolls (+22 %) and croissants (+24 %), but in the validation year the effect was smaller. So card 04 guesses too high on holiday days (MAPE 22.3 vs 20.1 %) and is only better on the other days (18.6 vs 19.4 %). About half of the holiday days are in July and August, and the month already covers that. Also, the week 4 effect was calculated including the validation year, so it wasn't a fully fresh test (that would help the card, and it still didn't get better).
**Alternatives considered:** use it only for rolls and croissants (+0.14 and +0.07 points, still chance); test it on a second validation year (still open).
**Decided by:** Saikiran (after the review). Team confirms in the decision call.

## 2026-12-08: Card 08 (Hanif, university lectures): rejected, dropped for now
**Canvas block:** 9
**Decision:** Forecast **rejected** by the card's rule (0.23 points better than card 02; the rule needs 0.5). Review finding: **drop for now**. `uni_lectures` is not added to the model.
**Reason:** The gain is within chance (95 % range −0.13 to +0.61 points), and fake dates moved 28 days earlier do almost as well (0.19). It is not consistent across months, and more than half of it comes from 16–31 July 2018, which rests on an estimated semester end. The card's precondition (confirm the estimated dates) was dropped by mistake before the run; it is restored in the card. The validation year was also used in Week 4 to pick the feature. The Week 4 association (about −10 % bread, rolls, croissants on lecture days) still stands as a finding about past sales; it just does not improve the forecast reliably.
**Alternatives considered:** keep it for its small gain in rolls and croissants (rejected: not distinguishable from chance).
**Decided by:** Hanif (draft, following the review). Team to confirm in the decision call. Re-open only with confirmed CAU dates, on top of school holidays (card 04), with a rule agreed in advance.

## 2026-12-08: Card 02 (first linear model): adopted as the weather-free calendar model
**Canvas block:** 9
**Decision:** Forecast **adopted** by the card's rule: 19.60 % against card 01 at 22.04 % (95 % range of the gain 1.7 to 3.2 points). Review finding: **accept**. It is the base for the Week 6 one-change cards.
**Reason:** Better than card 01 in five of six groups, reproducible, no leakage, and every Kaggle id predicted. The regression with observed weather (19.31 %) stays better by 0.29 points, so weather adds at most about 0.3 points as a best case; that is card 03's question. The special-day gains are within chance.
**Alternatives considered:** use the regression with weather as the base (open: weather is observed, not forecast; card 03).
**Decided by:** Hanif (draft, following the review). Team to confirm.

## 2026-12-08: Week 6 cards: who takes which change
**Canvas block:** 9
**Decision:** Card 02 is the team's first linear model (shared). One change each on top of the best linear card: **Hanif: university lecture periods (card 08, `issues/08-hanif-add-university-lectures.md`)**. **Saikiran: school holidays (card 04, `issues/04-saikiran-add-school-holidays.md`)**, rule as in the card: at least 0.5 points better than card 02, no group more than 1 point worse. **Huie: weekend flag `is_weekend` (D9) added to card 02 (card 05, `issues/05-huie-weekend-instead-of-weekday.md`)**; exact form and decision rule to be fixed in the card before running. **Huie, second card: time trend (card 09, `issues/09-huie-add-trend.md`)**, found by searching the training years only (validation year untouched); rule: at least 0.5 points better than card 02, no group more than 1 point worse. **Huie, third card (after card 09 was rejected): frozen trend (card 10, `issues/10-huie-frozen-trend.md`)**, same rule. Afifa: still to choose (or an interaction such as weekday × product group).
**Reason:** Week 6 task: one card each, recorded here before building.
**Alternatives considered:** start of month (card 06): no effect in Week 4.
**Decided by:** Hanif. Teammates add their own lines. Saikiran (2026-12-08): card 04. Huie (2026-12-15): card 05, card 09 (trend) as a second card, and card 10 (frozen trend) as the gentler follow-up.

## 2026-12-01: Kaggle uploads use exactly the ids of Kaggle's test file (D12)
**Canvas block:** 5, 7
**Decision:** Keep the prepared test year as it is (D6, 1,948 rows), but build every Kaggle upload from the ids in Kaggle's `test.csv` (1,830 rows), in that file's order. The test file lives in `data_private/`, which Git ignores, and is never committed.
**Reason:** Hanif downloaded `test.csv` (Week 5). Every Kaggle id is in our prepared test year, but the file has 118 fewer rows: no rows on 10 days (presumably closed: 31 Oct, 25/26 Dec, 1 Jan, 20 Mar, 3 Apr, 19 Apr, 1 May, 10 Jul, 31 Jul), and seasonal bread only from 1 Nov to 28 Dec 2018 rather than October to January as D6 assumed. An upload with extra rows would not match the competition's rows.
**Alternatives considered:** drop the 118 rows from the prepared table (rejected: the prepared table would then depend on a file that is not in the repo); commit the test file (rejected: competition rules).
**Decided by:** Hanif (draft). Team to confirm.

## 2026-12-01: Card 01 review: accept as end-to-end baseline
**Canvas block:** 9
**Decision:** Accept card 01 (average per product group, weekday and month) as the end-to-end baseline, following the `/review-results` review (`2_BaselineModel/card01_review_report.md`). It is not the best model; the linear regression (19.3 %) stays the current best. Plan hypothesis 1 ("calendar alone beats naive") is recorded as **not confirmed**.
**Reason:** All 42 checks pass, there is no leakage (recomputed independently), and the submission covers all 1,948 test ids. But 22.04 % vs naive 22.39 % is within chance (95 % range of the difference −2.6 to +1.7 points), and MAE is a tie. It forecasts too high in every group, and is worse than naive for rolls, seasonal bread, weekends and 24/31 Dec.
**Alternatives considered:** redo card 01 (not needed, since the pipeline is correct); drop it (no, it is the working pipeline that later cards build on).
**Decided by:** Hanif (draft, following the review). Team to confirm, and to decide whether hypothesis 1 means rethinking the calendar features before card 02.

## 2026-12-01: Week 5 split decision confirmed
**Canvas block:** 4, 8
**Decision:** Keep the split from B1 for all experiment cards: train on 2013-07-01 to 2017-07-31, validate on 2017-08-01 to 2018-07-31 (the last year before the Kaggle test year), never shuffled. The Kaggle test year is only predicted after a model is chosen, by refitting on all training data (B6).
**Reason:** This is the split the course recommends in Week 5. The validation year has the same length and seasons as the test year. The Week 5 review lab showed what a random split does: every validation day was also a training day, and the score looked better than a real forecast.
**Alternatives considered:** random split (leakage, rejected); several validation years (rolling origin), possible later for more stable scores.
**Decided by:** Hanif (draft). Team to confirm in the Week 5 session.

## 2026-12-01: University lecture periods feature
**Canvas block:** 6, 7
**Decision:** Hanif builds `uni_lectures` (0/1), see D11: 1 on CAU lecture days, 0 in the lecture-free time and the Christmas break, for training and test year.
**Reason:** Lecture periods are fixed years ahead (no leakage). Bread, rolls and croissants sell about 10 % less on lecture days than in lecture-free weeks at the same time of year (week of year and school holidays held constant, Christmas weeks left out), significant for all three (p ≤ 0.007, Newey–West p-values that allow for the weekly rhythm); cakes unclear, confectionery not significant; placebo dates give much smaller effects. Adding it to the linear regression lowers validation MAPE from 19.31 % to 19.08 %.
**Alternatives considered:** a summer-only lecture-free flag (overlaps school holidays); exam periods (not tested).
**Decided by:** Hanif. Team still has to agree; some semester dates are estimated (confidence column) and should be checked. Tested as card 08.

## 2026-12-01: Start-of-month feature
**Canvas block:** 6, 7
**Decision:** Hanif builds the start-of-month feature (`start_of_month`, 0/1), see D10: 1 on days 1–3 of every month, 0 otherwise, for training and test year.
**Reason:** Idea: more money right after payday. Comes from the calendar, so known in advance (no leakage). The analysis finds no clear effect (−1 % to +2 % per group, all p > 0.1; same with days 1–5, 1–7 and without December). An end-of-month version looked strong at first but was only the Christmas week.
**Alternatives considered:** days 1–5 or 1–7 (no stronger); end of month (Christmas artefact); bridge days, day after a holiday, Christmas market season (not chosen).
**Decided by:** Hanif. Team still has to agree; kept as a candidate to test once in the main model, expected to be dropped.

## 2026-12-01: Weekend feature
**Canvas block:** 6, 7
**Decision:** Huie builds the weekend feature (`is_weekend`, 0/1), see D9: 1 for Saturday and Sunday, 0 for Monday to Friday, for training and test year. Public holidays on weekdays stay 0.
**Reason:** Weekday is a strong factor, but almost all of it is the weekend: Monday to Friday are nearly flat, Saturday and Sunday differ strongly (e.g. bread Sunday −40 %, rolls Sunday +48 %; FINDINGS, Week 3). One weekend flag needs fewer parameters than seven weekdays. Comes from the calendar, so known in advance (leakage check 2026-12-01: no leakage).
**Alternatives considered:** keep only `weekday` (more detail, more parameters); use both `weekday` and `is_weekend` (rejected: collinear, the weekend flag repeats Saturday + Sunday); count public holidays as weekend (not chosen: holidays have their own flag).
**Decided by:** Huie. Team still has to agree; whether it replaces `weekday` is tested in the main model.

## 2026-11-30: School holidays feature
**Canvas block:** 6, 7
**Decision:** Saikiran builds the school holidays feature (`school_holiday`, 0/1), see D8.
**Reason:** D4 said school holidays later. Dates are known long before, so no leakage. Rain is already in the data (D3).
**Alternatives considered:** rain x product group, day of year as sin/cos, bridge days.
**Decided by:** Saikiran. Team still has to OK the data source.

## 2026-11-17: Baseline model setup (B1–B6)
**Canvas block:** 9
**Decision:**
- B1: train 2013-07-01 to 2017-07-31, validate 2017-08-01 to 2018-07-31; split by time, never shuffled.
- B2: one linear regression per product group.
- B3: predict log(turnover), convert back with exp.
- B4: features weekday, month, Kiel Week, holiday, day before holiday, 24 Dec, 31 Dec, temperature, cloud cover, wind, precipitation. No temperature band (repeats temperature), no seasonal bread flag (repeats month), no holiday type (training holiday rows are all open days).
- B5: no trend over the years.
- B6: after validation, retrain on all training data and predict the Kaggle test year (`2_BaselineModel/predictions_test.csv`).
**Reason:** The validation year mirrors the Kaggle test year (B1). Weekday effects differ in direction between groups (B2). Our effects are percentages, and MAPE is relative (B3). A straight-line trend would continue the 2013–2017 decline although 2017/18 rose again (B5).
**Alternatives considered:** B1 random split (leakage); B2 one model for all groups; B3 turnover directly; B5 linear trend.
**Decided by:** Team HASH ("all as recommended").

## 2026-11-17: Data preparation rules (D1–D7)
**Canvas block:** 7
**Decision:**
- D1: keep only existing sales rows; do not fill missing date/group combinations with 0.
- D2: fill missing temperature, cloud cover and wind by interpolation between neighbouring days; flag them with `weather_filled`.
- D3: `precipitation` = 1 for weather codes 50–99; a missing code counts as no precipitation.
- D4: add Schleswig-Holstein public holidays (package `holidays`), the day before a holiday, 24 Dec and 31 Dec. School holidays later.
- D5: features as listed on the canvas (block 7); no lag features yet.
- D6: build the same features for the Kaggle test year, with empty turnover.
- D7: save `0_DataPreparation/prepared_data.csv`; add checks in `checks/test_prepared_data.py`.
**Reason:** A missing row means not sold or closed, not zero demand (D1). Only 26 days of weather need filling (D2). The dataset documentation says a missing code most likely means no notable weather (D3). Holidays have the largest effects in `FINDINGS.md` (D4). The same preparation for training and Kaggle avoids mismatches (D6).
**Alternatives considered:** D1 fill with 0; D2 drop rows; D3 keep raw codes or drop them; D4 no holidays or school holidays now; D6 build test features later.
**Decided by:** Team HASH ("all as recommended"). Temperature band cut points (10 and 20 °C) are a draft for the team to check.

## 2026-11-17: Recent sales only up to yesterday
**Canvas block:** 6
**Decision:** Features may use sales up to and including yesterday, never today's or later sales.
**Reason:** At 14:00 the day before, today's sales are not complete; using them would be leakage.
**Alternatives considered:** (b) Sales up to today: leakage. (c) No recent sales at all: needed for the Kaggle test year anyway, because its sales are withheld; whether to build both versions is an open question.
**Decided by:** Team HASH (Q11 of /grill-question). Fact checked: the course data withholds sales for 2018-08-01 to 2019-07-31.

## 2026-11-17: Use observed weather as a best case
**Canvas block:** 6
**Decision:** Use the observed weather in `wetter.csv`, label results as a best case, and also run the model without weather.
**Reason:** Only a weather forecast is known at decision time, but no historical forecasts are available. Weather effects are small (FINDINGS, Week 3), so the gap is probably small; the comparison without weather shows what weather adds at most.
**Alternatives considered:** (b) Drop weather: loses small but real effects for rolls and cakes. (c) Find historical forecasts: costly; not available now.
**Decided by:** Team HASH (Q10 of /grill-question).

## 2026-11-17: Report special segments separately
**Canvas block:** 4
**Decision:** Next to the overall MAPE, report scores for weekends, Kiel Week, 24 and 31 December, and the seasonal bread season.
**Reason:** These are the days with the largest effects, where mistakes cost most.
**Alternatives considered:** Overall score only: hides failures on the most important days.
**Decided by:** Team HASH (Q9 of /grill-question). Limit: about 5 Kiel Weeks and 5 New Year's Eves, so segment scores are noisy.

## 2026-11-17: Costlier errors depend on the product group
**Canvas block:** 4
**Decision:** For fresh daily goods (bread, rolls, croissants), baking too little is assumed worse than too much; for other groups no assumption is made. This shapes how results are read and presented, not the training metric.
**Reason:** Empty shelves lose customers; MAPE treats both directions equally.
**Alternatives considered:** (a) Both errors cost the same; (b) too little is always worse.
**Decided by:** Team HASH (Q8 of /grill-question). To confirm with the client.

## 2026-11-17: Baselines to beat
**Canvas block:** 4
**Decision:** Minimum bar: "same weekday last week". Next step: the course's linear regression.
**Reason:** If a model cannot beat the simplest believable rule, it is not worth using.
**Alternatives considered:** Average for the same weekday and month in past years: kept as a possible extra comparison.
**Decided by:** Team HASH (Q7 of /grill-question). Limit: the naive baseline needs last week's sales, so it can only be scored on our own validation period, not in the Kaggle test year.

## 2026-11-17: MAPE plus MAE per product group
**Canvas block:** 4
**Decision:** MAPE per product group is the main metric; MAE per product group is reported next to it.
**Reason:** The course grades on MAPE; MAPE exaggerates errors on small values, MAE shows their real size.
**Alternatives considered:** MAPE only; another metric.
**Decided by:** Team HASH (Q6 of /grill-question).

## 2026-11-17: Audiences and formats
**Canvas block:** 3
**Decision:** Operations manager: daily table per product group with a forecast range. Technical reader: notebooks plus a model card. Course: slides in `4_Presentation`.
**Reason:** The range shows how sure the forecast is, which matters on holidays and Kiel Week.
**Alternatives considered:** A table without a range.
**Decided by:** Team HASH (Q5 of /grill-question).

## 2026-11-17: Current practice assumed to be "same weekday last week"
**Canvas block:** 1
**Decision:** Assume the manager today bakes roughly what sold on the same weekday last week, adjusted by experience.
**Reason:** Simplest believable rule; it also serves as the baseline in block 4.
**Alternatives considered:** Gut feeling only; a fixed standard plan; unknown.
**Decided by:** Team HASH (Q4 of /grill-question). Assumption, to confirm with the client.

## 2026-11-17: Four sub-questions: weekday, season and holidays, weather, Kiel Week
**Canvas block:** 2
**Decision:** Keep all four factors as sub-questions: weekday, season and holidays, weather, Kiel Week.
**Reason:** All four change the plan. Weekday and Kiel Week effects are strong; weather works in opposite directions for rolls and cakes; holidays have very large effects but only a few days of data (see `FINDINGS.md`, Week 3).
**Alternatives considered:** Dropping weather (small effects) or holidays (few cases): rejected, both change the plan for some product groups.
**Decided by:** Team HASH (Q3 of /grill-question).

## 2026-11-17: Forecast turnover, not pieces
**Canvas block:** 2
**Decision:** Forecast turnover per product group for tomorrow. The operations manager converts it into pieces using current prices and experience.
**Reason:** Turnover is what the data contains; there are no prices or piece counts.
**Alternatives considered:** (b) Treat turnover as pieces: rejected, a price change would look like a change in demand. (c) Get price data to convert to pieces: not available now; a useful later improvement if the bakery can provide it.
**Decided by:** Team HASH (Q2 of /grill-question). Limitation noted: forecast is in turnover, and price changes over 2013–2019 may affect the patterns.

## 2026-11-17: The decision the project supports
**Canvas block:** 1
**Decision:** The branch's operations manager decides once per day, around 14:00–15:00, how much of each of the six product groups to bake for the whole next day; the head baker carries out the plan.
**Reason:** The data is daily per product group, and the night shift needs the plan before it starts baking in the evening.
**Alternatives considered:** Head baker or head office decides; decision late in the evening; several decisions per day. Not chosen: head office is not involved in daily quantities, and the night shift needs the plan earlier.
**Decided by:** Team HASH (Q1 of /grill-question). The exact time is an assumption, see Open questions on the canvas.




<!--
## YYYY-MM-DD: <short title>
**Canvas block:** <number>
**Decision:** <what was decided>
**Reason:** <why>
**Alternatives considered:** <what else, and why not>
**Decided by:** <names>
-->

# Findings

Short overview at the top; full numbers in the collapsed notes at the bottom (never rewritten, one new section per week). All effects are in **turnover**, not pieces.

## Progress
- ✅ Project setup, Weeks 1–3 analysis, project question (Q1–Q11)
- ✅ Data preparation: `0_DataPreparation/prepared_data.csv` (decisions D1–D7, 12 checks passing)
- ✅ Baseline model: validation MAPE **19.3 %** vs. naive 22.4 % (`2_BaselineModel`, decisions B1–B6)
- ✅ Week 4: three new features (school holidays, weekend, start of month), sales over time for all six groups, and a written plan (`issues/plan-bakery-forecast.md`)
- ✅ Week 5: a list of 8 experiments (`issues/`); the first and simplest one is built and is off by 22.0 % on average (it also makes the Kaggle file); review lab done (9 planted errors found, one check each, in `05_time_series/`); Kaggle test file downloaded and checked (1,830 ids, all covered by our forecast; closed days and seasonal bread outside 1 Nov to 28 Dec are not in it); first Kaggle score for card 01: public 19.5 %, private 17.9 % (validation 22.0 %), on last year's competition by mistake; resubmitted to the 2026/27 competition as Team 2 on 8 Dec: public 19.5 %
- ✅ Week 6: first linear model (card 02, 19.6 %, adopted; Kaggle public 19.0 % vs card 01 19.5 %); Hanif's card 08 (university lectures) rejected and dropped for now; Kaggle Team 2 formed
- ✅ Week 6 cards: 04 (Saikiran, school holidays, rejected), 05/09/10 (Huie: weekend flag, trend, frozen trend; card 10 adopted by Huie as best card, 17.9 %, team to confirm)
- 🔄 Week 7: error measures vs the bakery's costs (`3_Model/hanif-error-measures.ipynb`), card 03 weather (19.3 %, rejected), README section for the operations manager (draft), planted-leak test: a random split on a throwaway copy of card 02 was caught by both the review (blocking; it made the score look 1.35 points too good) and two checks; the copy was deleted (`05_time_series/week7_planted_leak_review.md`)
- ✅ Decision call (2026-12-21): final model card 11 (17.6 %, Kaggle about 20 %), fixed as card 12 (17.6 %, no trend, Kaggle 18.6 %)
- ⏳ Next: Afifa's card, Week 8 neural network
- ⬜ Presentation

## Week by week (one line per week)
- **Week 1:** Seasonal bread is only sold from late October to early January, and sales grow from about 35 to about 90 a day by early December.
- **Week 2:** The weekday matters a lot: Monday to Friday are similar, but on Sundays bread sells 40 % less while rolls sell 48 % more.
- **Week 3:** Kiel Week brings about a quarter more rolls and croissants, New Year's Eve brings 7 times the usual cakes, and the weather hardly matters.
- **Week 4:** School holidays and summer bring more rolls and croissants, university lecture days bring about 10 % fewer, the start of the month makes no difference, and all products sold less in 2015/16.
- **Week 5:** Our simplest forecast (average of the same weekday and month) is off by 22 % on average, about as good as "same as last week" (22.4 %; the difference is within chance) but worse than our regression (19.3 %).
- **Week 6:** A linear model with weekday, month, holidays and Kiel Week is off by 19.6 % on average, clearly better than "the usual for this weekday and month" (22.0 %), but weather would still add about 0.3 points; adding university lecture days does not reliably help.
- **Week 7:** The model with the lowest error (card 10, 17.9 %) bakes too little bread, rolls and croissants on almost two of three days; if a sold-out shelf costs more than about 1.2 times as much as leftovers, the simpler card 02 is the cheaper forecast.
- **Week 7 (weather):** Knowing the real weather makes the forecast only a little better (19.3 % instead of 19.6 %): rainy days go with about 6 % less bread, warm days with a few more rolls and fewer cakes. That is too small to keep by our rule, and with a weather forecast it would be smaller still.
- **Week 7 (final model):** The team's model (weekday, month, special days, weather, school holidays and the sales trend) is off by 17.6 % on average, our best so far, but it still plans about 13 % too little bread.
- **Week 7 (Kaggle check):** On the new year our final model did worse on Kaggle (about 20 %) than the simpler models, probably because it assumed sales would keep falling. A version that assumes "same level as last year" (card 12) is just as good on our data and scored 18.6 % on Kaggle; Saikiran's simpler card 04 scored 18.0 %, the best, so sales in the Kaggle year were probably not lower than the year before.
- **Week 7 (too little bread):** Our forecasts aim at a typical day, so each fresh product is short on about half of the days, and bread sales are rising again. Baking a little more (bread about +6 %, croissants +10 %) lowered the bakery's cost by about 8 % in two of three test years, if running out costs twice as much as leftovers. In a year when sales fell, it cost more, and that only shows afterwards.

## Baseline results (validation year 2017-08 to 2018-07, MAPE regression / naive)
- Bread **17.5** / 26.5 · Rolls 16.2 / **13.7** · Croissants **19.2** / 21.4 · Confectionery **23.3** / 26.4 · Cakes **16.1** / 19.9 · Seasonal bread **46.3** / 48.4
- Beats the naive forecast for 5 of 6 groups; **rolls: naive is better**
- Weak spots: seasonal bread (46 %), 24/31 Dec (46 %, only 2 days)
- Learned effects match the findings (e.g. Sunday bread −48 %, Kiel Week rolls +23 %, cakes on 31 Dec +608 %)

## Project questions (details in `DECISIONS.md`)
- **Q1 Decision:** operations manager, daily at ~14:00, plans tomorrow's baking for 6 product groups
- **Q2 Forecast:** turnover per product group, not pieces
- **Q3 Factors:** weekday, season/holidays, weather, Kiel Week
- **Q4 Today:** assumed "same weekday last week" + experience *(confirm with client)*
- **Q5 Audiences:** manager gets a daily table with a range; technical reader gets notebooks + model card; course gets slides
- **Q6 Metric:** MAPE per product group, plus MAE
- **Q7 Baseline:** beat "same weekday last week", then linear regression
- **Q8 Costlier error:** too little is worse for bread, rolls, croissants *(confirm with client)*
- **Q9 Key days:** weekends, Kiel Week, 24/31 Dec, seasonal bread season
- **Q10 Weather:** use observed weather as a best case; also test without it
- **Q11 Past sales:** only up to yesterday; none in the Kaggle test year

## Analysis answers
- **Weekday – strong:** weekends much higher (rolls Sun +48 %, confectionery Sun +69 %); bread Sun **−40 %**; Mon–Fri flat
- **Season/holidays – strong:** seasonal bread ~35 → ~90 a day (late Oct → early Dec); closed 25/26 Dec, 1 Jan; **cakes on 31 Dec ~7× normal**
- **Weather – weak:** small effects (rolls +0.6 %/°C, cakes −0.7 %/°C); bread unaffected
- **Kiel Week – clear but only 5 events:** rolls +21 %, croissants +26 %, bread +10 %, cakes +8 %
- **Time series (Croissants, Cakes) – Week 4:** Croissants strongly seasonal (Aug +72 %, Feb −35 %), Cakes hardly (except 31 Dec); both dropped in 2015/16 (−16 % / −10 %), reason unknown; weekend flag hides Bread's Saturday/Sunday split
- **Sales over time (Bread, Rolls, Confectionery, Seasonal bread) – Week 4:** rolls sell much more in summer (August +43 %, January −25 %), bread changes less, confectionery is high only on a few Sundays in February; seasonal bread grows from about 38 to 90 a day by early December; bread and rolls also fell in 2015/16; sales repeat in a 7-day rhythm
- **Start of month – Week 4:** makes no real difference for any product (between −1 % and +2 %)
- **University lecture periods – Week 4:** on CAU lecture days bread, rolls and croissants sell about 10 % less than in the lecture-free weeks at the same time of year, and this is statistically significant (p ≤ 0.007); cakes unclear, confectionery not significant; adding it to the regression lowers the error a little (19.3 % → 19.1 %)
- **For the model:** include weekday, holidays (special days 24/31 Dec, closed days), Kiel Week, seasonal bread season; test weather

## Still open
- Client: prices, exact decision time, current practice, cost of too little vs too much, opening hours, cause of 31 Dec cakes peak
- Team: Easter/Pentecost/school holidays; model with vs without recent sales; one Kiel Week effect or one per group

---

<details>
<summary><b>Detailed notes (all numbers, unchanged weekly sections) – click to open</b></summary>

### Summary table

Effect = change in average daily turnover. Weekday effects are vs. the Monday–Friday average. Weather and Kiel Week effects come from a regression that holds weekday, month and year constant. Holiday effects are vs. other December/January days. "Use in model?" is a **draft for the team to confirm**.

| Factor | Product group | Effect (plain words) | Evidence | Source | Use in model? |
|---|---|---|---|---|---|
| Weekday | Bread | Saturday +17 %, **Sunday −40 %** (Sunday lower in 98 % of weeks) | strong | week-03-factors, Week 3 (re-check of Week 2) | yes |
| Weekday | Rolls | Saturday +33 %, Sunday +48 % | strong | week-03-factors, Week 3 | yes |
| Weekday | Croissants | Saturday +37 %, Sunday +42 % | strong | week-03-factors, Week 3 | yes |
| Weekday | Confectionery | Saturday +9 % (higher in only 60 % of weeks), Sunday +69 % | strong (Sun) / weak (Sat) | week-03-factors, Week 3 | yes |
| Weekday | Cakes | Saturday +19 %, Sunday +18 % | strong | week-03-factors, Week 3 | yes |
| Weekday | Seasonal bread | Saturday +14 %, Sunday −9 % (about 40 weeks only) | weak | week-03-factors, Week 3 | test |
| Season | Seasonal bread | Builds through the season: ~35 late Oct → ~90 early Dec per day; late November +26 % to +116 % vs early November in all 5 seasons | strong (late-Nov jump) | week-03-factors, Week 3 (re-check of Week 1) | yes |
| Season | Seasonal bread | November +70 % vs October | weak (only 13 October days in 3 seasons; one season goes the other way) | week-03-factors, Week 3 | test |
| Temperature | Bread | no clear effect (−0.2 % per °C, could be 0) | none | week-03-factors, Week 3 | no |
| Temperature | Rolls | +0.6 % per °C | weak | week-03-factors, Week 3 | test |
| Temperature | Croissants | +0.5 % per °C (borderline) | weak | week-03-factors, Week 3 | test |
| Temperature | Confectionery | −0.5 % per °C (borderline) | weak | week-03-factors, Week 3 | test |
| Temperature | Cakes | −0.7 % per °C | strong | week-03-factors, Week 3 | test |
| Temperature | Seasonal bread | −2.6 % per °C (282 days only) | weak | week-03-factors, Week 3 | test |
| Cloud cover | Bread, Confectionery | no clear effect | none | week-03-factors, Week 3 | no |
| Cloud cover | Rolls, Croissants, Cakes | −0.4 % to −0.8 % per octa more cloud | weak to strong (small effect) | week-03-factors, Week 3 | test |
| Cloud cover | Seasonal bread | −3.4 % per octa | weak (282 days) | week-03-factors, Week 3 | test |
| Kiel Week | Bread | +10 % on Kiel Week days | weak (5 Kiel Weeks) | week-03-factors, Week 3 | test |
| Kiel Week | Rolls | **+21 %** | strong effect, but only 5 Kiel Weeks | week-03-factors, Week 3 | yes |
| Kiel Week | Croissants | **+26 %** | strong effect, but only 5 Kiel Weeks | week-03-factors, Week 3 | yes |
| Kiel Week | Confectionery | +7 %, could be 0 | none | week-03-factors, Week 3 | no |
| Kiel Week | Cakes | +8 % | weak (5 Kiel Weeks) | week-03-factors, Week 3 | test |
| Kiel Week | Seasonal bread | not measurable (not sold in June) | none | week-03-factors, Week 3 | no |
| Holidays | All groups | 25 Dec, 26 Dec, 1 Jan: no sales in any year (shop presumably closed) | strong | week-03-factors, Week 3 | yes |
| Holidays | Bread, Rolls | 24 Dec +99 % / +55 %; 31 Dec +120 % / +93 % | weak (5 years each) | week-03-factors, Week 3 | yes |
| Holidays | Croissants | 24 Dec +16 %, 31 Dec +65 % | weak (5 years) | week-03-factors, Week 3 | test |
| Holidays | Cakes | **31 Dec about 7× a normal day (+627 %; +511 % to +702 % every year)**; 24 Dec +4 % | strong (all 5 years) | week-03-factors, Week 3 | yes |
| Holidays | Confectionery, Seasonal bread | 31 Dec −43 % / −45 % (sold in only 2 / 1 years) | weak | week-03-factors, Week 3 | test |

### Week 1

*Original analysis is not in this repository (probably in `ml-practice`). The numbers below were re-computed in `1_DatasetCharacteristics/week-03-factors.ipynb`, section 2.*

- **Seasonal bread demand builds through the season.** Average daily turnover rises from about 35 (late October) to 44 (early November), 73 (late November) and 90 (early December), then falls to 68 (late December) and 31 (early January). *How sure:* clear pattern over 5 seasons. *Does not tell us:* why. It could be demand, or a bigger range on display.
- **Jump in late November.** 16–30 November is +26 % to +116 % above 1–15 November, in **all 5 seasons**. *How sure:* strong in direction, but the size varies a lot between seasons.
- **October vs November test:** November is +70 % above October (Welch t-test, p < 0.001). *How sure:* **weak**. There are only 13 October days, all in late October, from 3 seasons, and in 2017/18 November was *lower* than October (−22 %). The p-value counts days, but the independent cases are seasons. *Does not tell us:* what happens in early October. In 2015 and 2016 sales only started in early November.
- **The season length differs by year:** it starts between 24 October and 3 November and ends between 27 December and 6 January. *Does not tell us:* whether the start date is a decision by the bakery (supply) or a reaction to demand.

### Week 2

*Original analysis is not in this repository. The numbers below were re-computed in `1_DatasetCharacteristics/week-03-factors.ipynb`, section 3.*

- **Weekend effect for most groups.** Compared with the Monday–Friday average, Saturday and Sunday are higher for Rolls (+33 % / +48 %), Croissants (+37 % / +42 %) and Cakes (+19 % / +18 %). Confectionery peaks on Sunday (+69 %). *How sure:* strong. Sunday is higher than that week's Monday–Friday average in 93–97 % of about 260 weeks for Rolls, Croissants and Confectionery.
- **Sunday bread is low:** Bread on Sunday is −40 % (median −40 %). It is higher than Monday–Friday in only 2 % of weeks. *How sure:* strong. Saturday bread is +17 %.
- **Monday to Friday is flat:** all groups stay within about ±8 % of their Monday–Friday average.
- **Seasonal bread:** Saturday +14 %, Sunday −9 %. *How sure:* weak, with only about 40 weeks of data.
- *Does not tell us:* whether the Sunday pattern comes from shorter opening hours or from demand. The data has no opening hours.

### Week 3

*Notebook: `1_DatasetCharacteristics/week-03-factors.ipynb`, sections 4–5. We merged sales, weather and Kiel Week on the date, and the row count stayed 9,334. Model: log(turnover) ~ temperature + cloud cover + Kiel Week + weekday + month + year, one per product group, with HAC (7-day) standard errors. 9,264 rows were used; 70 rows without weather were dropped.*

- **Kiel Week matters most for Rolls (+21 %, 95 % range +16 % to +26 %) and Croissants (+26 %, +19 % to +34 %).** Bread is +10 % and Cakes +8 %. Confectionery is not clear. *How sure:* the effects are large, but they rest on **only 5 Kiel Weeks (45 days)**. *Does not tell us:* whether a future Kiel Week will look the same, for example with different weather or event size.
- **Weather effects are small.** Per +1 °C (within the same month): Cakes −0.7 %, Rolls +0.6 %, Croissants +0.5 %, Confectionery −0.5 %, Bread no clear effect. More cloud lowers Rolls, Croissants and Cakes slightly (−0.4 % to −0.8 % per octa). Seasonal bread shows −2.6 % per °C and −3.4 % per octa, but from only 282 days. *How sure:* **weak** for most groups. For example, a 10 °C swing changes Cakes by only about 7 %. *Does not tell us:* how well a weather **forecast** works. These are observed weather values, and at 14:00 the day before only a forecast is available.
- **Christmas and New Year:** there are no sales on 25 Dec, 26 Dec or 1 Jan in any year. 24 Dec and 31 Dec are busy for Bread (+99 % / +120 %) and Rolls (+55 % / +93 %). *How sure:* weak (5 years each), but the same direction every year.
- **Cakes on 31 December are about 7 times a normal December/January day** (+627 % on average; between +511 % and +702 % in every one of the 5 years). *How sure:* strong and consistent. *Does not tell us:* which product causes it (possibly New Year's Eve doughnuts; ask the client). It is a single day per year, so the model needs a special rule or a feature for it.
- *General limit:* all effects are in turnover, not pieces. Price changes between 2013 and 2018 are hidden inside the year effect.

### Week 4

#### Huie

*Notebooks: `1_DatasetCharacteristics/Huie-time-series.ipynb` (Croissants and Cakes, training data 2013-07-01 to 2018-07-31, every calendar day, 38 days without sales left empty) and `0_DataPreparation/huie-is_weekend.ipynb` (weekend feature, D9).*

- **Croissants are strongly seasonal, Cakes hardly.** Average day vs. the group's overall average: Croissants August +72 %, February −35 %, so a summer day sells about 2.6× a winter day (peak July–August, low November–March). Cakes: August +24 %, November −16 %, most months within ±10 %. *How sure:* the same summer peak in all 5 years for Croissants. *Does not tell us:* whether it is tourists, weather or both (Week 3 found only small weather effects within a month).
- **Cakes' biggest event is New Year's Eve, not a season:** up to 1,879 on 31 Dec against about 250 on a normal day (see Week 3).
- **Both groups dropped in 2015/16.** Mean per day (August–July years): Croissants −16 %, Cakes −10 % vs. the year before. Croissants then recovered part of it (+2 %, +7 %); Cakes stayed at the lower level (−4 %, +1 %). *How sure:* clear in the 365-day average. *Does not tell us:* why. Both groups dropping in the same year points to something branch-wide; it could also be prices.
- **Week-to-week changes are large.** Compared with the same weekday one week earlier, turnover changes by a median of 16 % (Croissants) and 13 % (Cakes); only about a third of days are within ±10 %. This is the error of the naive baseline "same weekday last week".
- **Weekend flag (`is_weekend`):** weekend vs. Monday–Friday in the same month: Rolls +45 %, Croissants +44 %, Confectionery +40 %, Cakes +19 %, Bread −12 %. *Limit:* for Bread (Saturday +17 %, Sunday −40 %) and Confectionery (Saturday +9 %, Sunday +69 %) Saturday and Sunday go different ways, so one weekend flag hides them; `weekday` keeps that detail.
- *For the model:* `month` matters much more for Croissants than for Cakes; Cakes need the 31 Dec flag. The 2015/16 step fits decision B5 (no straight-line trend), but a level that shifts between years is worth watching in validation.

#### Hanif

*Notebooks: `1_DatasetCharacteristics/hanif-time-series.ipynb` (bread, rolls, confectionery, seasonal bread) and `0_DataPreparation/hanif-start-of-month.ipynb` (start-of-month feature, D10).*

- **Summer matters most for rolls.** Rolls sell 43 % more than usual in August and 25 % less in January. Bread changes less (+19 % in August, −15 % in January). Confectionery is different: it is lower in summer (−16 % in June) and highest in February (+41 %).
- **The February peak in confectionery comes from a few Sundays.** For example, on 23 Feb 2014 it sold 431, about four times a normal day. The peak got much smaller after 2016. We do not know why; ask the bakery.
- **Seasonal bread grows through its season.** It sells about 38 a day in the first week, about 90 a day in early December, and then less until early January. Since 2015 the season starts about a week later (early November instead of late October).
- **Weekends:** bread sells 17 % more on Saturday but 40 % less on Sunday. Rolls sell 33 % more on Saturday and 48 % more on Sunday. Confectionery sells 69 % more on Sunday. These match the Week 3 numbers.
- **Sales fell in 2015/16.** Bread fell 10 % and rolls 13 % compared with the year before, the same year as croissants and cakes. Bread later came back; rolls did not. Confectionery stayed about the same every year. We do not know why; since all products fell together, it was probably something that affected the whole shop (prices, a new competitor, road works).
- **How far "same as last week" is off:** for rolls the change from one week to the next is usually small (about 10 %), for bread and confectionery about 20 %, for seasonal bread about 30 %. Rolls are the most stable product, which is why "same as last week" is hard to beat for rolls.
- **Sales repeat every 7 days.** Today's sales are most similar to the same weekday last week (and the same week last year), much more than to yesterday. Only for rolls is yesterday also a good guide.
- *For the model:* weekday and month explain most of the sales, and we know both in advance. Last week's sales would help, especially for rolls, but we cannot use them for the Kaggle year because those sales are not given. Seasonal bread needs a "week of the season" feature, because its sales change a lot within November.
- **Start of month (days 1–3):** sales are not clearly higher for any product (between −1 % and +2 %, which could just be chance). Longer windows and leaving out December give the same answer. The end of the month first looked higher, but that was only the week between Christmas and New Year. *For the model:* test it once, but we expect to drop it.
- **University lecture periods (CAU):** on lecture days bread (−13 %), rolls (−12 %) and croissants (−13 %) sell less than on lecture-free days at the same time of year. **This is statistically significant** for all three, whether we compare within the same week of the year or the same month (bread p = 0.001 and 0.007, rolls and croissants p < 0.001), with p-values that allow for the weekly rhythm in sales. Cakes are unclear (−9 % with week controls, p < 0.001, but −1 % with month controls, p = 0.59), and confectionery shows no significant effect (p = 0.09 and 0.31). All numbers: `0_DataPreparation/hanif-university-lectures-effects.csv`. We expected the opposite (more students in town); maybe the shop is not near the campus and the lecture-free weeks bring more people with free time. With fake dates (shifted by 2–4 weeks) the differences are mostly small, so it is probably not just the season. In the regression it lowers the error from 19.3 % to 19.1 % (rolls 16.2 → 15.7 %, croissants 19.2 → 18.7 %). *Limit:* some semester dates are estimated (marked in `hanif-university-lecture-dates.csv`). *For the model:* a candidate, test it as its own experiment.

### Open questions

- **Price data** per product group, to convert turnover into pieces and to separate price changes from demand. *Resolves:* team, by asking the client.
- **Opening hours** on Sundays and holidays (24 Dec, 31 Dec; closed 25/26 Dec and 1 Jan?). *Resolves:* client.
- **What drives the 31 December cakes peak** (special product such as doughnuts?), and is it pre-ordered? *Resolves:* client.
- **Seasonal bread season start:** does the bakery decide when it starts, and when? *Resolves:* client.
- **Weather forecast vs observed weather:** can we get historical forecasts, or do we accept observed weather as an upper bound? *Resolves:* team (canvas block 6).
- **Kiel Week:** with only 5 events, should the model use one Kiel Week effect for all groups or one per group? *Resolves:* team, when building the model.
- **Holidays not yet checked:** Easter, Pentecost, other public holidays and school holidays. *Resolves:* team, in a later week.

</details>

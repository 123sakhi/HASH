# Findings

Short overview at the top; full numbers in the collapsed notes at the bottom (never rewritten, one new section per week). All effects are in **turnover**, not pieces.

## Progress
- ✅ Project setup, Weeks 1–3 analysis, project question (Q1–Q11)
- ✅ Data preparation: `0_DataPreparation/prepared_data.csv` (decisions D1–D7, 12 checks passing)
- ✅ Baseline model: validation MAPE **19.3 %** vs. naive 22.4 % (`2_BaselineModel`, decisions B1–B6)
- ✅ Week 4: features school holidays (D8), weekend (D9), start of month (D10); time series for all six groups; analysis plan (`issues/plan-bakery-forecast.md`)
- ✅ Week 5: experiment cards 01–07 (`issues/`); card 01 average baseline: validation MAPE 22.0 % (end-to-end pipeline incl. Kaggle file)
- ⏳ Next: cards 02–06, then main model (`3_Model`)
- ⬜ Presentation

## Week by week (one line per week)
- **Week 1:** seasonal bread is sold only late Oct to early Jan and builds up through the season (~35 a day late Oct → ~90 early Dec).
- **Week 2:** weekday matters strongly: Mon–Fri almost flat, Sunday bread −40 %, Sunday rolls +48 %, Sunday confectionery +69 %.
- **Week 3:** Kiel Week lifts rolls (+21 %) and croissants (+26 %), cakes on 31 Dec are ~7× a normal day, weather effects are small, rain and "2 °C warmer than yesterday" show no clear effect.
- **Week 4:** school holidays lift croissants (+28 %) and rolls (+27 %), start of month shows no effect, Rolls and Croissants are strongly seasonal (summer high), all year-round groups dropped in 2015/16, and the weekly rhythm dominates (lag 7 autocorrelation up to 0.82).
- **Week 5:** the calendar-only average (card 01) reaches 22.0 % MAPE, just ahead of naive (22.4 %) but behind the linear regression (19.3 %); it loses on Rolls, Seasonal bread and 24/31 Dec.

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
- **Time series (Bread, Rolls, Confectionery, Seasonal bread) – Week 4:** Rolls strongly seasonal (Aug +43 %, Jan −25 %), Bread moderate, Confectionery peaks only on some February Sundays; Seasonal bread climbs from ~38 to ~90 a day by early December; Bread and Rolls also dropped in 2015/16; weekly rhythm dominates (autocorrelation at lag 7: Rolls 0.82)
- **Start of month – Week 4:** no clear effect in any group (−1 % to +2 %)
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

### Week 4 (Huie)

*Notebooks: `1_DatasetCharacteristics/Huie-time-series.ipynb` (Croissants and Cakes, training data 2013-07-01 to 2018-07-31, every calendar day, 38 days without sales left empty) and `0_DataPreparation/huie-is_weekend.ipynb` (weekend feature, D9).*

- **Croissants are strongly seasonal, Cakes hardly.** Average day vs. the group's overall average: Croissants August +72 %, February −35 %, so a summer day sells about 2.6× a winter day (peak July–August, low November–March). Cakes: August +24 %, November −16 %, most months within ±10 %. *How sure:* the same summer peak in all 5 years for Croissants. *Does not tell us:* whether it is tourists, weather or both (Week 3 found only small weather effects within a month).
- **Cakes' biggest event is New Year's Eve, not a season:** up to 1,879 on 31 Dec against about 250 on a normal day (see Week 3).
- **Both groups dropped in 2015/16.** Mean per day (August–July years): Croissants −16 %, Cakes −10 % vs. the year before. Croissants then recovered part of it (+2 %, +7 %); Cakes stayed at the lower level (−4 %, +1 %). *How sure:* clear in the 365-day average. *Does not tell us:* why. Both groups dropping in the same year points to something branch-wide; it could also be prices.
- **Week-to-week changes are large.** Compared with the same weekday one week earlier, turnover changes by a median of 16 % (Croissants) and 13 % (Cakes); only about a third of days are within ±10 %. This is the error of the naive baseline "same weekday last week".
- **Weekend flag (`is_weekend`):** weekend vs. Monday–Friday in the same month: Rolls +45 %, Croissants +44 %, Confectionery +40 %, Cakes +19 %, Bread −12 %. *Limit:* for Bread (Saturday +17 %, Sunday −40 %) and Confectionery (Saturday +9 %, Sunday +69 %) Saturday and Sunday go different ways, so one weekend flag hides them; `weekday` keeps that detail.
- *For the model:* `month` matters much more for Croissants than for Cakes; Cakes need the 31 Dec flag. The 2015/16 step fits decision B5 (no straight-line trend), but a level that shifts between years is worth watching in validation.

### Week 4 (Hanif)

*Notebooks: `1_DatasetCharacteristics/hanif-time-series.ipynb` (Bread, Rolls, Confectionery, Seasonal bread; training data, every calendar day, empty days left empty) and `0_DataPreparation/hanif-start-of-month.ipynb` (start-of-month feature, D10).*

- **Seasons: Rolls strong, Bread moderate, Confectionery its own pattern.** Against the group's average day: Rolls August +43 % and July +41 %, January −25 % (a summer day sells about 1.9× a January day, similar to Croissants). Bread is weaker: August +19 %, January −15 %. Confectionery is the only group that is **not** higher in summer: June −16 %, but February +41 %.
- **Confectionery's February peak comes from a few Sundays.** The highest February days are Sundays (e.g. 23 Feb 2014: 431 against a median of about 100 in Jan–Mar). The peak is strongest in 2014–2016 and much smaller in 2017–2018. *Does not tell us:* the reason (a local event or a promotion?); not carnival, whose dates move. Ask the client.
- **Seasonal bread builds up over the season.** Seasons run from late October or early November to about New Year (52–66 days with sales). Mean per day rises from about 38 in week 1 to about 90 in weeks 5–6 (early December), then falls. Since 2015 the season starts about a week later (2 or 3 Nov instead of 24 Oct).
- **Week:** Bread Saturday +17 %, **Sunday −40 %**; Rolls Saturday +33 %, Sunday +48 %; Confectionery Sunday +69 % (Saturday only +9 %). Same numbers as Week 3, so the calendar view is consistent with the earlier analysis.
- **Trend (365-day average):** Bread and Rolls both dropped in **2015/16** (Bread −10 %, Rolls −13 % vs. the year before), the same year as Croissants and Cakes (Huie). Bread then recovered (+4 %, +7 %); Rolls stayed at the lower level. Confectionery is almost flat (within ±4 % every year). *How sure:* clear in the 365-day average. *Does not tell us:* why; all four year-round groups dropping in the same year points to something branch-wide (prices, a competitor, a road works period).
- **Week-to-week changes (error of the naive forecast):** median absolute change Rolls 10 %, Bread 19 %, Confectionery 22 %, Seasonal bread 32 %. Rolls are the most stable group, which explains why the naive forecast is hard to beat for Rolls (baseline: naive 13.7 % vs. regression 16.2 % MAPE).
- **Autocorrelation:** strongest at **lag 7** (Bread 0.53, Rolls 0.82, Confectionery 0.49) and again at 14, 21 and 364 days: the weekly rhythm dominates. Lag 1 is high only for Rolls (0.74); for Bread it is almost 0, because Saturday and Sunday differ so much. After a 7-day difference, lag 7 turns negative, so the weekly pattern was the main structure.
- *For the model:* `weekday` and `month` carry most of the signal (a lag-free model can capture it). Recent-sales lags would add information, especially for Rolls, but cannot be used for the Kaggle test year. Seasonal bread needs a "week of season" or day-of-year feature rather than `month`, because it changes a lot within November. The 2015/16 level shift fits decision B5 (no straight-line trend).
- **Start of month (`start_of_month`, days 1–3):** compared with the same group, month and weekday, no group sells clearly more (Bread +2.0 %, Rolls +1.2 %, Croissants +2.2 %, Confectionery −0.8 %, Cakes +0.2 %, Seasonal bread 0.0 %; all p > 0.2). Days 1–5, 1–7 and leaving out December give the same picture. An end-of-month version looked strong but was only the Christmas week. *For the model:* test once, expect to drop.

### Open questions

- **Price data** per product group, to convert turnover into pieces and to separate price changes from demand. *Resolves:* team, by asking the client.
- **Opening hours** on Sundays and holidays (24 Dec, 31 Dec; closed 25/26 Dec and 1 Jan?). *Resolves:* client.
- **What drives the 31 December cakes peak** (special product such as doughnuts?), and is it pre-ordered? *Resolves:* client.
- **Seasonal bread season start:** does the bakery decide when it starts, and when? *Resolves:* client.
- **Weather forecast vs observed weather:** can we get historical forecasts, or do we accept observed weather as an upper bound? *Resolves:* team (canvas block 6).
- **Kiel Week:** with only 5 events, should the model use one Kiel Week effect for all groups or one per group? *Resolves:* team, when building the model.
- **Holidays not yet checked:** Easter, Pentecost, other public holidays and school holidays. *Resolves:* team, in a later week.

</details>

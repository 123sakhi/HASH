# Review of card 13: from forecast to baking plan (fresh session, 2026-12-21)

Reviewed: `issues/13-bakery-plan.md`, `3_Model/card13-bakery-plan.ipynb`, `3_Model/card13_bakery_plan.csv`, `3_Model/card13_margin_test.csv`, `checks/test_bakery_plan.py`, with CANVAS block 4 and 6, DECISIONS.md and experiments/LOG.md. Nothing in the repository was changed. My scripts are in (scratch script) (`nb_code.py` = the notebook's code with outputs redirected here, `analysis.py`, `alt.py`).

**Verdict: redo** (keep the idea, fix the claim). The method is sound and the numbers are reproduced exactly, but the headline "the margin lowers the cost at every k" rests on one pair of years. When I ran the same rule on the two earlier pairs of years, it **raised** the cost by 10 to 30 %.

## What I checked and what holds

- **It runs and reproduces.** The notebook's code runs from top to bottom. My re-run gives byte-identical `card13_bakery_plan.csv` (1,948 rows, the prepared test year) and `card13_margin_test.csv`. All 124 checks pass.
- **No leakage.** Each year's forecast is fitted only on days before that year starts: up to 2015-07-31, 2016-07-31 and 2017-07-31. The test-year plan is fitted up to 2018-07-31. The margins always come from a year whose forecast had not seen it. Observed weather is used, which block 6 allows as a labelled best case.
- **Cost formula is right.** Cost = k × (euros short) + (euros left over), on bread, rolls and croissants only. Other groups get a margin of 1.
- **The quantile rule is right and explained correctly.** If a missing euro costs k times a leftover euro, the cheapest plan covers demand on k/(k+1) of days. This is the "newsvendor" rule from stock planning. Strictly speaking, for a cost in euros the quantile should give big days more weight. I tested that version: −10.5 % instead of −10.2 % at k = 2, so the difference does not matter.
- **The numbers in the Result section match the outputs.** MAPE is 17.63 %. Bread bias is −6.9 % (card 12: −9.5 %, which I reproduced as well). Margins, days short and the cost changes (−2.3 / −10.2 / −21.5 %) all match.
- **The 6-month bread level does not drive the result.** With card 12's own forecast (12-month level), the same margin rule gives −3.2 / −11.6 / −23.1 %.
- **The saving is not luck within 2017/18.** I resampled whole weeks of 2017/18 4,000 times (a "week-block bootstrap"). At k = 2 the cost change stays between −15 % and −5 % (95 % range), and it is below zero in every draw. When I also resampled the weeks the margins are learned from, the range is −16 % to −4 %. At k = 1.2 the range is −4.5 % to +0.8 %, so that small gain is only borderline.

## Findings, most serious first

### 1. Blocking: the "honest test" covers only one pair of years, and the other pairs go the other way
I applied the card's own rule (margin learned on the previous unseen year, applied to the next) to every pair of years the data allows:

| learned on → tested on | k = 1.2 | k = 2 | k = 3 |
|---|---|---|---|
| 2014/15 → 2015/16 | **+11.6 %** | **+25.5 %** | **+30.5 %** |
| 2015/16 → 2016/17 | **+26.5 %** | **+21.6 %** | **+9.4 %** |
| 2016/17 → 2017/18 (the card's test) | −2.3 % | −10.2 % | −21.5 % |

(+ = the plan costs more than the forecast alone.)

The rule saved money in only one of three pairs of years. In 2015/16 → 2016/17, the margins for rolls and croissants came out below 1 (×0.93 and ×0.89 at k = 2), because 2015/16 was a falling year. Those margins then cut the plan in a year when sales rose again: 60 % of product-days were short, against 50 % with the forecast alone. The week-block bootstrap of that pair puts the cost change at +16 % to +28 %, with no draw below zero.

In plain words, the margin carries last year's error over to next year. That pays off when the direction of sales stays the same, as in 2016/17 → 2017/18 when both years rose. It costs money when the direction turns. The bootstrap within 2017/18 cannot show this risk, because the risk lies between years, not between weeks.

The same split shows up inside 2017/18. At k = 2, the whole saving comes from February to July 2018 (−17 %). From August 2017 to January 2018 the margin saved nothing (0.0 %).

**What this means for the 2018/19 plan:** its margins come from 2017/18, a rising year (bread ×1.13, croissants ×1.17 at k = 2). The plan is therefore a bet that sales keep rising. If 2018/19 is flat or falling, the table above suggests the plan will cost more than the forecast alone.

**Suggested fix.** Report all three pairs of years. Then pick a margin rule that holds up across them. Two options I tested:
- Margins from **all earlier unseen years pooled**: −3 % / −7 % in 2016/17 and 2017/18 at k = 2, but still +25 % in 2015/16.
- Margins from the **spread of the model's own errors** in the last training year, which corrects only the day-to-day noise and not last year's level: −8 % in both 2016/17 and 2017/18 at k = 2, and +16 % in 2015/16.

No rule saved money in 2015/16, the year sales dropped, because any upward margin hurts when the forecast is already too high. So the honest statement is: "a margin helps when the forecast's level is right or too low, and hurts when sales fall". Change "resolved" to "reduces the cost if sales do not fall".

### 2. Note: "days short" counts product-days, not days
Wherever the card says "48 % / 39 % / 30 % of days", it means the share of (day × product) rows. With the forecast alone, at least one fresh product was short on **80 % of days** in 2017/18, not 52 %. Say "product-days", or report both numbers.

### 3. Note: the main reason for the low forecasts is slightly mis-stated
The card says "MAPE rewards forecasting too low, so a model tuned for MAPE leans low". The models are not tuned for MAPE, though. They are regressions on log turnover, and such a model aims at the typical (middle) day. That alone puts a forecast below the actual sales on about half the days, even with no bias. This explains most of the "52 % of days short". MAPE was only used to choose between models. The rising level (reason 2) explains the remaining low bias. A better sentence: "our model aims at a typical day, so it is short on about half the days by design; on top of that, bread was rising."

### 4. Note: the check for the main claim is not independent
`test_margin_lowers_cost_in_the_honest_test` reads the notebook's own result table and checks that the numbers are negative. It does not recompute the margins or the cost, and it tests only the one pair of years. Suggest a check that recomputes the cost from `card13_bakery_plan.csv` and the actual sales for a past year, and a check (or at least a reported table) covering all pairs of years.

### 5. Note: the 6-month bread level was chosen after seeing 2017/18
The card already says this, and that is fair. Finding "Not a fresh test" applies to the forecast part only. As shown above, the margin result does not depend on this choice.

### 6. Note: k is still an assumption
CANVAS block 4 and the 2026-11-17 decision say a shortfall of fresh goods is "assumed worse, client to confirm". The working value k = 2 is a team assumption, and the card states that correctly. At k = 1.2 the gain is within noise (−4.5 % to +0.8 %), so the case for a margin depends on the bakery confirming that a shortfall really costs clearly more than a leftover.

## Suggested wording for the Result section after the redo
"A safety margin on bread, rolls and croissants lowered the bakery's cost in 2017/18 (k = 2: −10 %, range −15 % to −5 %). But the same rule raised the cost by 22–26 % in the two earlier pairs of years, when sales had been falling. The margin helps only if the forecast is not already too high. Our 2018/19 plan assumes sales keep rising as in 2017/18."

## Kaggle
This card does not change the Kaggle upload: card 12 stays the Kaggle forecast, and that is correct. MAPE would penalise the margin.

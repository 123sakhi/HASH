# Card 13: From forecast to baking plan (safety margin for fresh goods)

*Labels: experiment, ready-for-agent*

## Why
Our forecasts are too low for bread, rolls and croissants on about half of the product-days (card 11: 63 %, bread −13 %; card 12: 54 %, bread −9.5 %); on 75–80 % of days at least one of the three is short. Two reasons: the log regressions aim at the typical day (median), and bread is rising again (daily average 112 € in 2015/16, 117 €, then 125 € in 2017/18), so a level from the previous year lags.

## Change
1. Forecast: card 12, with bread's level from the last 182 days instead of 365.
2. Plan = forecast × margin for bread, rolls and croissants. The margin is the k/(k+1) quantile of the model's own errors (log) over its last training year (rule B; rule A, the quantile of actual ÷ forecast in the previous unseen year, kept for comparison); k = how many times more a missing euro costs than a leftover euro (1.2, 2, 3).

## Tested before building (three years, same code)
| | 2017/18 | 2016/17 | 2015/16 |
|---|---|---|---|
| card 12 | 17.64 (bread −9.5 %) | 17.83 (−5.9 %) | 22.83 (+8.5 %) |
| bread level from last 6 months | 17.63 (−6.9 %) | 17.88 (−3.4 %) | 22.32 (+2.7 %) |
| bread: mean instead of median level | 17.63 (−7.0 %) | 17.88 (−3.4 %) | 23.09 (+11.0 %) |
| fresh goods: mean level | 17.71 | 17.96 | 23.59 |

## Honest test of the margin (redone after review: three test years)
Cost change at k = 2, tested on 2015/16 / 2016/17 / 2017/18:
- Rule A (last year's actual ÷ forecast): +26 / +22 / −10 %. Works only when sales keep moving the same way.
- **Rule B (model's own error spread, used):** +17 / −8 / −8 %. Loses in 2015/16, when fresh-goods sales fell 13 %.

The first version tested one pair of years only and claimed savings at every k; the review (redo) showed that was wrong.

## Not for Kaggle
Kaggle scores MAPE, which favours forecasts on the low side; the margin would make the score worse. Card 12 stays the Kaggle forecast.

## Checks
`checks/test_bakery_plan.py`: plan covers the test year, margin only on fresh goods and constant per group, larger k gives a larger margin, three test years and both rules present, test forecasts only for their own year, every cost change recomputed independently from the saved forecasts.

## Open
The cost ratio k is the bakery's to set (team assumption until then).

## Status (2026-12-21)
First version: review **redo** (one pair of years, overclaimed). Second version: review **accept**. Rule B was chosen after seeing these three years (not a fresh test); the saving comes from February to July and mostly from bread and croissants. See the Result section.

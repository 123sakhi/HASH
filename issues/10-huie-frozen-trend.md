# Card 10 (Huie): Frozen trend (gentler follow-up of card 09)

*Labels: experiment, ready-for-agent. Owner: Huie (Week 6, follow-up of card 09).*

## Hypothesis
Card 09 showed that the sales level changes between years, but a straight-line trend extended into the future overshoots (bread 16 % too low in 2017/18). If the model learns the trend in the training years but forecasts at the level of the **last training day** (no extension into the future), it should keep most of the gain for rolls and cakes without forecasting too little bread.

## Change
Card 02 + `trend` (years since 2013-07-01), fitted as in card 09. **When forecasting, the trend is held at its value on the last training day** (validation: 2017-07-31; Kaggle file: 2018-07-31). Nothing else changed.
Chosen among three gentle variants in two practice years inside the training data (fit to 2015-07 / 2016-07, predict the next year): full trend 19.64 %, half trend 19.73 %, **frozen trend 19.90 %**, recent 2 years only 21.80 %, card 02 22.11 %. Frozen was chosen because it needs no extra number (no "half" to pick) and its forecasts were the closest to the actual level (sum of forecasts ÷ sales 0.98, bread 0.99).
**Not a fully fresh test:** card 09's validation result (overshoot) was known when this card was written.
Notebook: `3_Model/huie-frozen-trend.ipynb`. Output files `3_Model/card10_huie_*`. Kaggle file: `3_Model/card10_huie_submission_kaggle.csv` (only local, not committed, D12).

## Decision rule
Fixed before running. Compare with card 02 (best linear card so far, 19.60 %) on the same validation rows (card 01's rows), overall and per product group, and also show card 01 and card 09. Adopt if the MAPE is at least 0.5 points lower than card 02 and no group gets more than 1 point worse.

## Checks
Same checks as card 02 in `checks/test_linear_cards.py` (card `card10_huie`, independent refit with the trend held at the last training day).

## Blocked by
02, 09

## Status (2026-12-15)
Done once. Forecast **rejected**: 17.93 % vs 19.60 % for card 02 (1.67 points better, 95 % range 0.72 to 2.63), bread −0.94 (within the limit), but seasonal bread −1.32 points (rule allows at most 1; 56 rows, 95 % range −3.12 to +0.31). Still 7 % too low overall, bread 14 % too low. Finding: **accept** (draft). See `experiments/LOG.md` and the Result section of `3_Model/huie-frozen-trend.ipynb`.

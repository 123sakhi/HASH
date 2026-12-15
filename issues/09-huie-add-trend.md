# Card 09 (Huie): Add a time trend

*Labels: experiment, ready-for-agent. Owner: Huie (Week 6, second card).*

## Hypothesis
Sales fall over the years, but card 02 treats every year the same. In the training years card 02's errors go from 3–16 % too low (2013–2015) to 4–10 % too high (2015–2017). A trend should fix that. Found by searching the **training years only** (2013-07 to 2017-07): in two practice years inside the training data (fit to 2015-07 / 2016-07, predict the next year) the trend gave 2.47 points lower MAPE than card 02, in both years and every group. The real validation year (2017/18) was not looked at, so it is a fresh test.

## Change
Card 02 + `trend`, nothing else. `trend` = years since 2013-07-01 ((date − 2013-07-01) in days / 365.25). Because the target is log(turnover), it means "x % per year" for each product group. It is known for any date, so also for the Kaggle year. It assumes the change goes on at the same rate: for the Kaggle year the line is extended by one more year.
Notebook: `3_Model/huie-trend.ipynb`. Output files `3_Model/card09_huie_*`. Kaggle file: `3_Model/card09_huie_submission_kaggle.csv` (only local, not committed, D12).

## Decision rule
Fixed before running. Compare with card 02 (best linear card so far, 19.60 %) on the same validation rows (card 01's rows), overall and per product group, and also show card 01. Adopt if the MAPE is at least 0.5 points lower than card 02 and no group gets more than 1 point worse.

## Checks
Same checks as card 02 in `checks/test_linear_cards.py` (card `card09_huie`, trend computed independently in the checks). The trend must be 0 on 2013-07-01 and rise by 1 per 365.25 days.

## Blocked by
02

## Status (2026-12-15)
Done once. Forecast **rejected**: 18.38 % vs 19.60 % for card 02 (1.22 points better, 95 % range 0.05 to 2.42), but bread −1.63 and seasonal bread −1.50 points worse (rule allows at most 1). The trend overshoots: 9 % too low overall, bread 16 % too low. Finding: **accept** (draft). See `experiments/LOG.md` and the Result section of `3_Model/huie-trend.ipynb`.

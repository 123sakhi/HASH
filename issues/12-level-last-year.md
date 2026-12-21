# Card 12: Card 11 without the trend, level set to the last year

*Labels: experiment, ready-for-agent*

## Why
Card 11 (17.64 % in validation) scored about 0.20 on Kaggle's public board, worse than card 02 (0.19043). The upload files are correct (rechecked 2026-12-21). The likely cause is the frozen trend: it puts the Kaggle-year forecast below the actual 2017/18 level (bread −9 %, croissants −9 %, cakes −6 %, rolls −4 %), because the five-year straight line ends below the recent level.

## Change
Card 11 without `trend`. Each product group's level is shifted so that the model fits its last 365 training days on average (mean log residual), so the forecast assumes sales stay at last year's level.

## Tested before building (`3_Model/scripts/card12_practice_years.py`)
| | validation 2017/18 | practice 2016/17 | practice 2015/16 |
|---|---|---|---|
| card 02 | 19.60 | 20.96 | 23.26 |
| card 11 | 17.64 | 17.57 | 22.58 |
| card 11 without trend | 19.32 | 20.60 | 22.93 |
| card 11 with trend re-anchored to last year | 17.51 | 17.48 | 22.68 |
| **card 12** | **17.64** | **17.83** | **22.83** |

Kaggle-year forecast vs actual 2017/18 daily mean: card 12 bread −2.8 %, rolls −0.3 %, croissants −2.0 %, cakes −1.6 % (card 11: −8.8, −4.3, −9.1, −6.2; card 02: −5.9, +7.3, −1.1, +4.8).

## What to report (no decision rule)
As card 11: MAPE overall and per group vs cards 11, 10, 02, 01; special days; bias and share of days too low for fresh goods. Kaggle public score after upload.

## Not a fresh test
Chosen after seeing Kaggle's public score for card 11. Kaggle's private score is the real test.

## Checks
Linear-card checks in `checks/test_linear_cards.py`, with the level shift recomputed independently from the last 365 training days.

## Blocked by
11

## Status (2026-12-21)
Done once (Hanif). Validation 17.64 %, a tie with card 11 (+0.00 points, 95 % range −0.38 to +0.37); slightly worse than card 11 in both practice years; clearly better than card 02. Review: **accept**. A bet that sales stopped falling. **Kaggle public 0.186 (2026-12-21)**, second to card 04 (0.180).

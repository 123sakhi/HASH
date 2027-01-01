# Card 07: Neural network (Week 8)

*Labels: experiment. Lever 1 (inputs): Huie. Levers 2–4: still to be claimed.*

## Hypothesis
A small neural network on the adopted feature set captures interactions (e.g. weekday × season per group) that the linear model misses.

## Fixed before running (team, 2027-01-01; see `DECISIONS.md`)

### 1. Best card (the reference)
**Card 10** (card 02 + frozen trend): validation MAPE **17.93 %**. Its per-group MAPEs (card 10 notebook): Bread 18.43, Rolls 11.83, Croissants 18.03, Confectionery 23.06, Cakes 13.18, Seasonal bread 50.65.

### 2. Inputs (first network = card 10's features)
One network for **all six product groups** (the linear cards fit one model per group), so the product group becomes an input. Categories one-hot, all levels kept (no reference level needed for a network). Embeddings come in session 8.
- one-hot: `weekday` (7, Monday to Sunday), `month` (12), `Warengruppe` (6)
- 0/1: `is_holiday`, `day_before_holiday`, `christmas_eve`, `new_years_eve`, `KielerWoche`
- trend, held at the last training day of the fit (D13): see "Split" below for which value
- 31 inputs in total (7 + 12 + 6 + 5 + 1)

### 3. First network
`BatchNormalization()` → `Dense(16, relu)` → `Dense(16, relu)` → `Dense(1)` (no activation). Loss MSE, optimizer Adam (default learning rate 0.001), batch size 32, at most 300 epochs, early stopping on the holdout loss (patience 20, best weights restored).
**Target scaled:** log(turnover), standardised with the mean and standard deviation of the fit rows. Forecasts are turned back into euros (undo the scaling, then exp) before any MAPE.

### 4. Split (no rows of the validation year are used before the final comparison)
| step | fit rows | used for | trend |
|---|---|---|---|
| a. early stopping | 2013-07-01 to 2016-07-31 | learn; find the best number of epochs on the **holdout** 2016-08-01 to 2017-07-31 | raw on fit rows; holdout held at 2016-07-31 |
| b. refit | 2013-07-01 to 2017-07-31 (same rows as card 10) | retrain with the epoch count from (a), predict the **validation year** 2017-08-01 to 2018-07-31 (card 01's rows) | `trend_frozen_valid` |
| c. Kaggle | 2013-07-01 to 2018-07-31 | retrain with the same epoch count, predict the test year | `trend_frozen_kaggle` |

Scaling (target mean/sd) is always computed on the fit rows of that step only.

### 5. Budget and search
- **15 runs per lever owner.** One run = one seed of one setting: early stopping (a) + its refit (b) together count as **1 run**. Failed runs count too.
- One setting changed at a time, 3 seeds (0, 1, 2) per setting.
- **Within a lever, settings are compared on the holdout year** (step a), never on the validation year.
- Lever order: 1 inputs → 2 learning rate, batch size, epochs → 3 size → 4 regularisation. Each owner starts from the best setting of the previous lever.

**Lever 1 (Huie): inputs**
| # | setting | runs |
|---|---|---|
| 1 | first network, card 10's features | 3 |
| 2 | + observed weather (`Temperatur`, `Bewoelkung`, `Windgeschwindigkeit`, `precipitation`; scaled by BatchNorm). Best case: observed weather is not known the evening before (D-entry 2026-11-17). | 3 |
| – | Kaggle file for the chosen setting (step c, 3 seeds) | 3 |
|   | **used / left** | **9 / 6** |

The 6 runs left are not planned. Any use must be written into this card before running.
Keep setting 2 only if its holdout MAPE (mean of 3 seeds) is lower than setting 1's by more than the larger of the two seed spreads (max − min).

### 6. Decision rule (final comparison, on card 01's validation rows)
Adopt the network if **all** hold, using the mean over 3 seeds:
1. overall MAPE at least **1 point** lower than card 10 (17.93 %),
2. and lower by more than the **spread** of the 3 seeds (max − min of their overall MAPE),
3. and no product group more than **2 points worse** than card 10.

Reported per product group (mean and spread), next to card 10, card 02 and card 01; also bias (sum of forecasts ÷ sum of sales) per group, because card 10 forecasts bread 14 % too low.

## Where it goes
Own folder `3_Model/card07_nn_huie/`: notebook, code and Kaggle file. No imports from other cards (data loading copied in). Linked from canvas block 9.

## Checks
Written before the notebook, in `checks/`: same validation rows as card 01; one positive, finite forecast per row and seed; every Kaggle id predicted; MAPE recomputed by hand from the saved forecasts; the fit rows of each step end on the right day (no validation rows in a or b's scaling).

## Blocked by
02, 10 (best card), D13 (trend feature)

## Status (2027-01-01), lever 1 (Huie)
Done, 9 of 15 runs. Holdout year: first network 20.15 % (spread 4.66), + weather 19.87 % (spread 4.32): weather **not kept** (0.29 < 4.66). Validation year: **19.00 %** (spread 1.35) vs card 10 17.93 %: forecast **REJECTED** (1.07 points worse; no group more than 2 points worse). Beats card 02 (19.60 %); bread 10 % too low vs card 10's 14 %. Hand-over to lever 2: the first network (card 10's features); the stopping epoch depends strongly on the seed (10 to 59). See `experiments/LOG.md` and the notebook's Result sections.
Review (2027-01-01, `3_Model/card07_nn_huie/card07_review_report.md`, not independent): numbers reproduced, no leakage; the network fails on 24/31 Dec on weekdays never seen in training. Verdict (Huie): **forecast rejected, finding accept**; Kaggle file not uploaded as it is.

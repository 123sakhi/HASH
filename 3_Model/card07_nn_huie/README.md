# Card 07, lever 1 (inputs): neural network (Huie)

Card: [`issues/07-neural-network.md`](../../issues/07-neural-network.md). Decision: `DECISIONS.md`, 2027-01-01.

A small neural network (BatchNorm → 16 ReLU → 16 ReLU → 1) for all six product groups, compared with card 10 (17.93 %) on card 01's validation rows. Early stopping on the holdout year 2016-08 to 2017-07, then a refit to 2017-07-31. Lever 1: first network (card 10's features), then + observed weather; 3 seeds each.

Self-contained: nothing is imported from other cards.

| file | what |
|---|---|
| `card07-nn-inputs.ipynb` | the notebook (run top to bottom) |
| `card07_nn.py` | the card's code: inputs, split, network, training |
| `card07_features.csv` | the inputs of each setting |
| `card07_runs.csv` | one row per run (budget: 15) |
| `card07_losses.csv` | training and holdout loss per epoch, per setting and seed |
| `card07_holdout_predictions.csv`, `card07_validation_predictions.csv` | forecasts per setting and seed |
| `card07_validation_metrics.csv` | MAPE mean and spread over 3 seeds, per group |
| `card07_test_predictions.csv`, `card07_submission.csv` | Kaggle refit per seed, and their mean for the prepared test year |
| `card07_submission_kaggle.csv` | upload file, only local (D12, not committed) |

| `card07_review_report.md` | review (`/review-results`, 2027-01-01) |

Checks: `checks/test_card07_nn.py` (written before the notebook).

**Result:** validation 19.00 % vs card 10 17.93 %: forecast rejected, finding accepted (Huie, 2027-01-01). Do not upload `card07_submission_kaggle.csv` as it is: 31 Dec 2018 is broken (see the review).

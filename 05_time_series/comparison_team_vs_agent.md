# Review lab: team review vs. agent review

Notebook: `05_time_series/review_lab_first_forecast.ipynb` (from the course resources, added to this repo by Huie), reviewed unchanged.
- **Team review:** `review_lab_first_forecast_team_review.ipynb`. The original cells are kept, and one TEAM CHECK cell was added per problem.
- **Agent review:** a fresh agent session ran `/review-results` on the unchanged notebook, with no access to the team review. Its report is in `agent_review_report.md`.

## Problems and checks

| # | Problem | Team review | Agent review (rank, label) | Check (in the team notebook) |
|---|---|---|---|---|
| P1 | 3 Oct 2017 is in the holiday list twice, so 5 sales rows are duplicated (9,334 → 9,339) | found | found (#6, blocking) | holiday dates unique; row count unchanged by the merge |
| P2 | `dropna` silently drops 16 rows on 3 days | found | found (#8, note) | every sales row kept after cleaning |
| P3 | Random split of a time series (leakage) | found | found (#2, blocking) | latest training date < earliest validation date |
| P4 | "Validation MAPE" is computed on the training data | found | found (#1, blocking) | printed score = validation score |
| P5 | Linear model on raw turnover forecasts negative sales | found | found (inside #9, note) | all forecasts > 0 |
| P6 | No baseline; the model is worse than "same weekday last week" (33.5 % vs 22.2 %) | found | found (#3, blocking) | model MAPE < naive MAPE |
| P7 | Worse than the naive rule in every product group; no segments | found | found (#5, blocking) | no group worse than naive |
| P8 | Conclusion "ready for production planning" not supported | found | found (#4, blocking) | conclusion only with a beaten baseline |
| P9 | Hand-typed holiday list stops in May 2018, so the Kaggle test year has no holidays | **missed** | found (inside #10, note) | list covers every SH holiday to 2019-07-31 |

## What the agent caught that we did not
- **P9:** the holiday list does not cover the test year. We added a check after the comparison.
- **The score moves with the random seed** (32.5 % to 34.6 % over 5 splits), so differences of about 1 point mean nothing.
- **Things the canvas asks for that are missing:** MAE per product group, the agreed segments, a forecast range for the manager, and a "best case" label for observed weather.
- **Wording:** "explain the sales well" suggests cause and effect.
- **Model form:** one shared weekday shift in euros for all groups, although bread falls and rolls rise on Sundays.

## Where it ranked differently
- **Order:** the agent puts the training score first and the random split second. We had them in notebook order. Both reviews agree these two, plus the missing baseline, are the most serious.
- **Duplicate holiday:** the agent calls it *blocking* although its effect on the score is small. We see it as a data-integrity problem, which is serious for the Kaggle file (duplicate IDs) but minor for the score.
- **Dropped rows:** the agent calls them only a *note*. We count them as a problem, because a forecast is needed for every row and Kaggle needs every ID.
- **Negative forecasts:** the agent only mentions them in passing. We gave them their own check.

## Is anything in the agent's review wrong?
- **Mostly no.** We re-ran its main numbers and they match: 32.4 % training, 31.6 % random validation, 16 dropped rows on 3 days, 9,339 rows after the merge, 100 % of validation dates also in training.
- **One small inconsistency.** In finding #3 it says "on exactly the same validation rows… seasonal bread 74.2 % vs 43.1 %". The 74.2 % comes from its per-group table over *all* validation rows. On the rows where the naive rule has a value, the model scores 65.9 % (our run). The conclusion does not change.
- **Two numbers per approach.** It gives the model as 33.9 % (rows after `dropna`) and also 33.5 % (rows that have a naive value), and the naive rule as 22.0 % and 22.1 %. Each number is right for its rows, but the mix is confusing. Our notebook compares both on the same 1,834 rows: 33.5 % vs 22.2 %.
- **Its recommendation:** "drop" fits. Our baseline notebook already does what this notebook tried to do, and does it correctly (19.3 %).

## Verdict (for the team)
The team decides. Suggested: **drop** the notebook, and keep the checks.

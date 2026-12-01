# Review: `review_lab_first_forecast.ipynb` ("A first sales forecast")

**Reviewer:** fresh agent session, skill `/review-results` (with `data-checks`, `leakage`, `audience`).
**Claim under review:** "Validation MAPE: 32.4 %. Weekday, product group, temperature and holidays explain the sales well, so the model is ready to use for production planning." (cells 10–11)
**How I checked:** I read all 12 cells. Then I ran an unchanged copy (in `scratch/`) and a separate check script (`scratch/code/verify.py`). Every number below comes from those runs. The original notebook was not modified.
**Context used:** `CANVAS.md` (blocks 2, 3, 4, 6), `DECISIONS.md` (B1–B3, D2, D4, metrics and baselines), dataset README.

The notebook runs and prints `Validation MAPE: 32.4 %`. This number is not a validation score. Even measured correctly, the model is clearly worse than the baselines the team agreed on.

---

## Findings (most serious first)

### 1. **Blocking**: the "validation" MAPE is computed on the training data (Validity: evaluation data)
- **Evidence:** cell 10 runs `pred = model.predict(X_train)` and compares it with `y_train`, but prints "Validation MAPE". `X_val` and `y_val` are created in cell 8 and never used. That means the model is graded on the same rows it learned from (an "open-book exam").
- **Measured:** training MAPE = 32.4 % (the printed number). MAPE on the rows that were held out (`X_val`) = 31.6 %. Here the two are close by chance, because this simple model hardly overfits. The label is still wrong, and with a more flexible model the same bug would hide a large error.
- **Fix:** predict on `X_val`, compute MAPE against `y_val`, and add a check that the evaluation rows are the validation rows (for example, all evaluation dates fall in the validation year).

### 2. **Blocking**: random split instead of a split by time, so the future is used to predict the past (Validity: leakage / split)
- **Evidence:** cell 8 uses `train_test_split(..., test_size=0.2, random_state=42)`. This shuffles the rows. The validation rows are spread over the whole period from 2013-07-01 to 2018-07-30, and **100 %** of validation dates also appear in training (with another product group). That breaks decision **B1** (train to 2017-07-31, validate 2017-08-01 to 2018-07-31, never shuffled) and the `leakage` rule for time series. The model learns from days after the day it predicts, which is never possible in real use (canvas block 6).
- **Measured:** with the agreed time split (B1) and the same features, the honest validation MAPE is **33.9 %** (1,836 rows), not 32.4 %.
- **Fix:** use the B1 split. Add a check that the latest training date is earlier than the earliest validation date.

### 3. **Blocking**: no comparison with a baseline, and the model is much worse than both agreed baselines (Validity: baseline)
- **Evidence:** the notebook reports one number with no reference point. Canvas block 4 says: "A model that does not beat (1) [same weekday last week] is not worth using."
- **Measured on the 2017/18 validation year:**

  | Approach | Validation MAPE |
  |---|---|
  | This notebook's model (time split) | **33.9 %** |
  | Naive "same weekday last week" (my run; canvas reports 22.4 %) | 22.0 % |
  | Team's linear regression baseline (canvas block 9) | 19.3 % |

  On exactly the same validation rows (1,794 rows that have a value from last week), the model scores 33.5 % and the naive rule 22.1 %. The model loses to the naive rule in **every** product group (for example rolls 29.9 % vs. 13.5 %, seasonal bread 74.2 % vs. 43.1 %).
- **Fix:** always show the naive baseline and the current best (19.3 %) next to the result, on the same rows. In plain words, this model is a step backwards.

### 4. **Blocking**: the conclusion "ready to use for production planning" is not supported (Question axis)
- **Evidence:** cell 11 does not give the number. It says "explain the sales well", which also suggests cause and effect, and recommends production use. Points 1–3 show that the model is worse than what the manager is assumed to do today. The text names no limits at all: no forecast range (block 3 asks for "between X and Y"), no mention that weather is observed (point 7), no mention of rare days such as Kiel Week or Christmas, and nothing on which errors cost more (block 4: baking too little is assumed worse for bread, rolls and croissants).
- **Fix:** rewrite with the answer first, for the operations manager. For example: "This first model is not usable: its forecasts are off by about a third on a typical day, worse than simply repeating last week's sales (about a fifth)." Then give the limits. Do not recommend use until the model beats the baselines.

### 5. **Blocking**: one pooled number hides very poor product groups; MAE and segments are missing (Validity: segments / Question: success)
- **Evidence:** cell 10 averages MAPE over all six groups together. Canvas block 4 asks for MAPE **and** MAE **per product group**, plus separate scores for weekends, Kiel Week, 24/31 December and the seasonal bread season.
- **Measured (time split, per group):**

  | Group | MAPE | MAE |
  |---|---|---|
  | 1 Bread | 38.0 % | 40.6 |
  | 2 Rolls | 29.9 % | 91.6 |
  | 3 Croissants | 27.7 % | 40.0 |
  | 4 Confectionery | 47.4 % | 36.8 |
  | 5 Cakes | 20.4 % | 51.1 |
  | 6 Seasonal bread | 74.2 % | 35.6 |

- **Fix:** report the table per group (MAPE and MAE) and the agreed segments.

### 6. **Blocking**: a duplicated holiday date creates duplicate rows; the notebook has no checks (Validity: checks)
- **Evidence:** in cell 4, `"2017-10-03"` is listed twice (47 entries, 46 unique dates). The left merge in cell 6 therefore doubles every sales row of that day. Rows go from 9,334 to 9,339, and the IDs 1710031–1710035 now appear twice. These duplicates can land in both training and validation. A Kaggle submission built this way would contain duplicate IDs. The notebook contains no checks (row count after merge, one row per date and product group), so this went unnoticed. The effect on the score is small, but the key rule "one row per date and product group" is broken.
- **Fix:** remove the duplicate, or better, use the `holidays` package as agreed in D4. Add checks after every merge: row count unchanged, and `id` unique. The team already has such checks in `checks/test_prepared_data.py`, so reuse the prepared table.

### 7. **Note**: observed weather is used without the "best case" label (Question / leakage boundary, block 6)
- **Evidence:** cell 6 uses the observed daily temperature. At 14:00 the day before, only a forecast is known. The team decided to accept this only if results are labelled as a best case and also shown without weather. The notebook does neither.
- **Fix:** label the result as a best case and add a run without temperature.

### 8. **Note**: rows without weather are silently dropped (Validity: evaluation rows)
- **Evidence:** cell 6 runs `dropna(subset=["Temperatur"])`. This drops 16 sales rows on 3 days (2016-12-11, 2017-10-04, 2017-10-05) without saying so. That goes against D2 (fill by interpolation and flag). It would also fail in the Kaggle test year, which has 13 days without weather but needs one prediction per ID.
- **Fix:** use the prepared table (D2 interpolation with `weather_filled`), or at least print how many rows were dropped.

### 9. **Note**: the model form cannot capture the known patterns
- **Evidence:** cell 8 fits **one** linear model on raw turnover for all groups, with weekday and product group as separate additive dummies. That gives every group the same weekday shift in euros. The data shows opposite patterns: on Sundays, average bread turnover falls to 76 (vs. about 117–148 on other days) while rolls rise to 535 (vs. about 350–480). The team chose one model per group on log turnover (B2, B3) for this reason. The model also makes 3 negative turnover predictions in training. Kiel Week, 24/31 December, the day before a holiday, month and season (all in the team's baseline) are missing.
- **Fix:** follow B2–B4, or start from the existing baseline notebook.

### 10. **Note**: reproducibility and conventions
- **Evidence:** cell 1 `%pip install` fails in the project environment ("No module named pip"). The notebook only runs because the packages are already installed. The project rule is `uv add`, never `pip install`. The notebook has no purpose cell and no plain-language explanations (AGENTS.md). Only one random seed was used: across 5 random splits the score moves between 32.5 % and 34.6 %, so differences of about 1 point mean nothing. The holiday list is typed by hand. Apart from the duplicate, it matches the `holidays` package for 2013-07 to 2018-07, but it is fragile, and the test year (2018-08 to 2019-07) is not covered.
- **Fix:** remove the pip cell, use the uv environment and the `holidays` package, and add a purpose cell plus short explanations.

---

## Summary by axis
- **Validity:** fails. It reports a training score as validation (1), uses a shuffled split against B1 (2), gives no baseline and is worse than both baselines (3), reports no segments (5), and has broken keys with no checks (6).
- **Question:** fails. It produces one number but does not answer the block 2 question per product group with a range. It overclaims ("ready for production"), implies cause ("explain the sales"), and states no limits (4, 7).

## Recommendation: **drop**
I recommend dropping this notebook. Its own result (32.4 %) is a training score. Measured honestly (33.9 % on the 2017/18 validation year), the model is far worse than the naive "same weekday last week" rule (22 %) and the team's existing regression baseline (19.3 %). Fixing everything would mean rebuilding what `2_BaselineModel/baseline-model.ipynb` already does correctly. Nothing from it should go into canvas block 10. If the team wants to keep a lesson, keep the duplicate-holiday bug as a permanent check (unique `id` after every merge).

*The verdict is the team's. Once decided, record it in `DECISIONS.md` and `experiments/LOG.md`.*

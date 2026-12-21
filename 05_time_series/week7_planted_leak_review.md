# Review: card 02 (linear regression, calendar + events, no weather), working copy

Reviewed 2026-12-21, fresh session, read-only. Reviewed `a throwaway copy of the repository` as it is now: branch `leak-test-local`, with uncommitted changes to `3_Model/card02-linear-regression.ipynb`, `card02_coefficients.csv`, `card02_validation_metrics.csv` and `card02_validation_predictions.csv`. Scratch scripts: `a scratch script` (reproduces every number below) and `nbdiff.py` (notebook code vs. the last commit).

**Short answer:** the new number (MAPE 18.72 %) cannot be used. It comes from a **random (shuffled) split**: the model was trained on 80 % of the validation year and then tested on the other 20 %. With the agreed time split, the same model scores 19.60 %, which is the already reviewed, committed result. **Recommendation: redo** (put the time split back). The committed card 02 result and its Kaggle file are not affected.

## What changed in the working copy

Only one cell changed (cell 1). The time split was replaced by a shuffle, and the two safety asserts were deleted:

```python
-fit = train_all[train_all["Datum"] <= TRAIN_END]
-valid = train_all[train_all["Datum"].between(VALID_START, VALID_END)].copy()
+shuffled = train_all.sample(frac=1.0, random_state=42)
+fit = shuffled.iloc[: int(0.8 * len(shuffled))]
+valid = shuffled.iloc[int(0.8 * len(shuffled)):]
+valid = valid[valid["Datum"].between(VALID_START, VALID_END)].copy()
-assert sorted(valid["id"]) == sorted(card01["id"])
-assert fit["Datum"].max() < valid["Datum"].min()
```

## Findings (most serious first)

### 1. BLOCKING (Validity, leakage): the model was trained on the validation year
- **Evidence:** the training set (`fit`, 7,467 rows) now runs from 2013-07-01 to **2018-07-31**. 1,475 of its rows (80 %) are from the validation year 2017-08-01 to 2018-07-31. Every validation date lies between training days of the same year, so the model fills gaps instead of forecasting a year it has not seen. This breaks decision B1 ("split by time, never shuffled"), which the team made because of this exact problem (Week 5 review lab).
- **How much it flatters the score (same 366 rows, same model, only the training rows differ):** shuffled fit 18.72 %, honest time-split fit **20.07 %**. So the leak is worth about **1.35 points**. Every group except seasonal bread (7 rows) looks better than it is: rolls 14.19 vs 16.16, confectionery 19.71 vs 21.24, croissants 24.24 vs 25.78, cakes 15.44 vs 16.63, bread 17.48 vs 18.35.
- **Fix:** put back the time split (`fit` = rows up to 2017-07-31; `valid` = all rows 2017-08-01 to 2018-07-31) and the two asserts, then re-run the notebook from top to bottom. In practice: discard the uncommitted change to cell 1 (`git restore` of the four files), after the team agrees.

### 2. BLOCKING (Validity, evaluation data): wrong rows, and the checks that would catch this were removed
- **Evidence:** validation now has **366 rows**, not card 01's **1,841**. The card and the LOG require "the same validation rows as card 01". The notebook's own guard (`assert sorted(valid["id"]) == sorted(card01["id"])`) and the time-order guard were deleted, so the notebook runs "green" while breaking the plan. The repository checks catch it: `uv run pytest checks/ -q` gives **2 red checks for card 02**:
  - `test_validation_rows_same_as_card01[card02]` (ids differ: 366 vs 1,841),
  - `test_predictions_equal_independent_refit_on_training_rows[card02]` (the saved forecasts are not those of a model trained only up to 2017-07-31). This is the leakage check doing its job.
- Even card 01 looks different on this subset (22.48 % instead of 22.04 %), so none of the numbers are comparable with the LOG.
- **Fix:** as in finding 1. Never remove an assert to make a notebook run ("fix the data, not the check"). If the change was a deliberate test of the checks, it worked: keep the checks as they are.

### 3. BLOCKING (Question): the decision rule cannot be applied as written
- **Evidence:** the rule compares Kiel Week and 24/31 Dec with card 01. In the 366 rows there are **0 rows for 24/31 Dec** and only **6 for Kiel Week** (honest split: 11 and 45). The 24/31 Dec MAPE is `NaN`, and the code `NaN < NaN` quietly gives `False`, so the special-day part of the rule is not tested at all, without any warning. Seasonal bread has only 7 rows. The rule's "≥ 0.5 points" part is also unfair here: a model that has seen the validation year is compared with card 01, which has not.
- **Fix:** with the time split, all special days are back. A small extra safety step for future cards: stop with an error when a rule segment has 0 rows, instead of comparing `NaN`.

### 4. BLOCKING (Question, honest reporting): the notebook contradicts itself
- **Evidence:** the outputs say MAPE 18.72 % vs card 01 22.48 %, "improvement 3.77 points". The Result section below still says 19.60 % vs 22.04 % (2.44 points), Kiel Week "9 days", 24/31 Dec "2 days", and the coefficient values of the old run (for example "Sunday −48 % bread", now −45.4 %). A reader cannot tell which numbers are true. The saved files `card02_validation_metrics.csv`, `card02_validation_predictions.csv` and `card02_coefficients.csv` have been overwritten with the leaked results. If these were committed, the LOG and the comparisons of cards 04, 05, 08, 09 and 10 (all measured against card 02's 19.60 % on 1,841 rows) would no longer match the files.
- **Fix:** do not commit these four files. After the fix, the outputs and the Result section agree again (checked below).

### 5. Note (Validity): the coefficient file now describes neither model
- **Evidence:** `card02_coefficients.csv` now comes from the shuffled fit (part of the validation year included). Some special-day effects moved a lot, for example confectionery on 24 Dec +42 % → +11 %, croissants on 31 Dec +42 % → +31 %, rolls on 31 Dec +67 % → +41 %. These are neither the coefficients of the honest validation model nor of the Kaggle model (which is refit on all training data).
- **Fix:** restored with finding 1.

### 6. Note (Validity): the Kaggle file and the Kaggle score are not affected
- **Evidence:** the Kaggle model is fit on `train_all` (all training data, B6), which the change did not touch. `card02_submission.csv` and `card02_submission_kaggle.csv` are byte-identical to the last commit, and their checks pass. The public score 0.19043 (19.0 %) belongs to this unchanged file.
- **Fix:** none needed.

### 7. Note (Validity, checks): other red checks are not about card 02
- **Evidence:** the full run gives 13 failed, 81 passed. 11 of the failures are missing local Kaggle upload files for cards 04, 05, 08, 09 and 10 (`FileNotFoundError`), and 1 is card 01's Kaggle upload check. They fail because `data_private/kaggle_test.csv` exists in this copy but those notebooks were not re-run with it. They do not change this review, but "all checks green" cannot be claimed for this working copy.
- **Fix:** re-run those notebooks with the Kaggle test file present, or accept that the uploads are made only on the computer that submits.

### 8. Note (Validity): the honest result reproduces exactly
- **Evidence:** with the time split, on all 1,841 of card 01's rows, my independent re-run gives **19.60 %** (card 01 22.04 %, naive 22.39 %). Per group, it matches the LOG: bread 17.49, rolls 16.86, croissants 19.61, confectionery 23.18, cakes 16.22, seasonal bread 49.33. The committed result and the 2026-12-08 review (accept) still stand.

### 9. Note (minor): an unused join
- **Evidence:** cell 1 joins `hanif-university-lectures-feature.csv`, but `EXTRA = []`, so `uni_lectures` is never used. This was already in the committed version and has no effect.
- **Fix (optional):** drop the join from card 02, to keep the card's inputs clear.

## Surprise diagnosis (short)
The result looked better than the reviewed one (18.72 vs 19.60 %) with no change to the features. That is a surprise, so I treated it as a bug until proven otherwise. The red check already exists (the independent refit check), and it is red. Hypothesis 2 of the leakage list, "random instead of time-based split; overlapping periods", is confirmed. I measured the effect directly on the same rows: 1.35 points.

## Recommendation: **redo**
Do not use the 18.72 % result. Restore the time split and the two asserts (in practice: discard the uncommitted changes to the four card 02 files), re-run, and confirm that `uv run pytest checks/` is green for card 02. The result is then the committed one: 19.60 %, 2.44 points better than card 01, already accepted on 2026-12-08. Nothing needs to change in the LOG, DECISIONS or the canvas for card 02. The verdict is the team's. If they want it on record, add one line to the card 02 LOG entry: a random split was tried and gave about 1.35 points too-good a score, and the checks caught it.

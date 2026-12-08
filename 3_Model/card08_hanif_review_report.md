# Review of card 08 (Hanif): card 02 + `uni_lectures`

Review run with `/review-results` in a fresh, read-only session on 2026-12-08. Data-checks, leakage and audience rules loaded. Every number below was recomputed by running code. Scratch scripts are kept outside the repository.

**What was reviewed:** `issues/08-hanif-add-university-lectures.md`, `3_Model/hanif-university-lectures.ipynb` and its outputs, the card 02 outputs, the feature notebook and dates file in `0_DataPreparation/`, `checks/test_linear_cards.py`, `checks/test_university_lectures.py`, CANVAS, DECISIONS (D11), the plan, FINDINGS and `experiments/LOG.md`.

**Short answer:** the notebook is correct and reproduces. The strict rule rejects the card (gain 0.23 points, rule needs 0.5), and that verdict is right. But the reason the card goes to team discussion, a "small but consistent gain for rolls and croissants", is not supported. The gain cannot be told apart from chance. It comes almost entirely from a few weeks around semester start and end, and those dates are partly estimated. Fake dates shifted by 4 weeks give almost the same gain.

---

## Findings (most serious first)

### 1. BLOCKING (Question): the "consistent gain for rolls and croissants" claim is not supported
**Evidence**
- Rolls are better than card 02 in only **6 of 12 months** and **25 of 53 weeks**. Croissants: 7 of 12 months and 32 of 53 weeks. Bread: 7 of 12 months and 25 of 53 weeks. That is close to a coin flip, not "consistent".
- The gain is concentrated in a few periods:
  - **16–31 July 2018 (16 days):** gives **0.13 of the 0.23 points** overall. Rolls and croissants are 6.4 points better there on average.
  - Late October to December, and January: also better.
  - **August to mid-October, and mid-February to March:** rolls and croissants get worse (by 1.3 and 1.8 points on average).
- Months that are fully inside or fully outside the lectures add nothing (0.002 points). All of the gain (0.227 points) comes from the six months where lectures start or end. So the result depends on the exact start and end dates.

**Fix:** remove "consistent" from the notebook result, LOG.md and FINDINGS. Write instead: "rolls and croissants improve on average, but only in some months, and the gain is within the noise (see finding 3)." The team then discusses with the right facts. Before any discussion, agree in writing what "consistent" means, for example "better in at least 9 of 12 months".

### 2. BLOCKING (Validity): the card's own precondition was removed, and the gain depends on the estimated dates
**Evidence**
- The committed version of card 08 said under Checks: *"Before running: confirm the semester dates marked `low` in `hanif-university-lecture-dates.csv`."* The current, uncommitted version of the card drops this line. No reason is logged, and the dates were not confirmed: they still say `low` and `medium`.
- Dates estimated in the validation year:
  - WS 2017/18: start assumed ("Monday in mid-October"); Christmas break assumed.
  - SS 2018: confidence `low`; end assumed ("mid-July").
  - In training, SS 2017 is `low`. In the Kaggle year, SS 2019 is `low` and the WS 2018/19 Christmas break is assumed.
- Moving one estimated date by 1–2 weeks changes the result a lot. I refit card 08 each time. The gain vs card 02 was 0.23 as run:

| Moved date | −14 days | −7 days | +7 days | +14 days |
|---|---|---|---|---|
| WS 2017/18 start | 0.40 | 0.34 | 0.06 | **−0.04** |
| SS 2018 start | 0.18 | 0.20 | 0.12 | **−0.04** |
| SS 2018 end | 0.19 | 0.28 | 0.14 | 0.06 |

  With plausible dates, the gain runs from slightly worse than card 02 up to 0.40 points. It is still below 0.5 in every case.
- More than half of the gain sits in 16–31 July 2018 (finding 1). That period counts as lecture-free only because of the assumed end date of 15 July.

**Fix:** put the precondition back, or log in DECISIONS.md why it was dropped (a check may only be changed with team agreement and a logged reason). Before any re-run, confirm the real CAU dates for WS 2017/18, SS 2018 and SS 2017 (and SS 2019 for Kaggle), for example from CAU's archived "Vorlesungszeiten" page or the CAU exam schedules.

### 3. NOTE (Validity, uncertainty): the 0.23-point gain cannot be told apart from chance; fake dates do almost as well
**Evidence**
- **Week-block resampling:** I resampled whole weeks of the validation year (53 weeks, 10,000 resamples). The gain vs card 02 is 0.23 points, with a 95 % range of **−0.14 to +0.60**. In 11 % of resamples card 08 is no better at all, and in only 8 % does it reach the 0.5 the rule asks for.
- Per group (95 % range):

| Group | Gain (points) | 95 % range | Rows |
|---|---|---|---|
| Rolls | 0.60 | −0.14 to +1.34 | 357 |
| Croissants | 0.42 | −0.33 to +1.18 | 357 |
| Bread | 0.16 | −0.34 to +0.67 | 357 |
| Seasonal bread | 1.26 | −0.88 to +4.39 | 56 rows only |
| Confectionery | −0.09 | −0.27 to +0.11 | 357 |
| Cakes | −0.11 | −0.37 to +0.14 | 357 |

  Every range includes zero.
- **Placebo on the validation year:** I moved all lecture dates by a fixed number of days and refit. With all dates moved 28 days earlier, the gain is **0.19 points**, almost as large as with the real dates (0.23). With −14, +14 and +28 days the gain is 0.03, 0.01 and 0.00. So a fake calendar can get most of this gain.
- MAE points the same way but the change is small: 33.85 € → 33.16 € overall.

**Fix:** add the resampling range and the placebo result to the notebook's result cell and to the LOG entry. Say in plain words: "0.2 points better on average, but in about 1 of 10 resampled years it is not better at all, and fake dates do almost as well."

### 4. NOTE (Validity): the validation year was already used to find and pick this feature
**Evidence**
- The Week 4 feature notebook estimated the lecture effects on **all** training data up to 2018-07-31, which includes the validation year.
- That notebook also tested the feature on the same validation year (19.31 → 19.08 %, also 0.23 points) before card 08 existed.
- The plan says so honestly ("added in Week 5, after the Week 4 analysis, so not written before seeing a result"). Even so, card 08 is a re-test on data that helped pick the feature, not a fresh test. Any gain is likely a bit optimistic.

**Fix:** say this in the card's result. If the team keeps the feature, the honest test is a second validation year (for example validate on 2016-08 to 2017-07 with training up to 2016-07) or the Kaggle score, used once.

### 5. NOTE (Question): the seasonal bread +34 % coefficient is a late-December effect, not a student effect
**Evidence**
- In training (up to 2017-07-31), seasonal bread has 236 rows:
  - October and November: only lecture days.
  - January: only lecture-free days (6 rows).
  - December: 84 lecture days (average 82.8 €) and 24 Christmas-break days (average 64.5 €).
- Because month is in the model, the coefficient mostly compares **1–22 December with 23–31 December**. It measures how seasonal bread falls off after Christmas.
- In validation, seasonal bread has only 56 rows (30 Oct to 27 Dec 2017). Its 1.26-point gain is:
  - 0.44 points from just 3 Christmas-break days (23, 24 and 27 Dec);
  - the rest from small level shifts on the other rows.
  - The range of this gain is −0.9 to +4.4 points (finding 3).
- For Kaggle, card 08 changes the seasonal bread forecasts for 22–28 Dec 2018 by up to −25 % vs card 02.
- The notebook already warns "Do not read this as a student effect". That is correct and should stay.

**Fix:** either leave `uni_lectures` out of the seasonal bread model, or replace it there with an explicit "after Christmas" flag, if the team wants that effect. Do not count seasonal bread toward a "students" story.

### 6. NOTE (Validity): part of the gain may overlap with school holidays (card 04)
**Evidence**
- 16–31 July 2018 (finding 1) is also inside the Schleswig-Holstein summer school holidays (9 July to 18 August 2018, from Saikiran's feature). Card 02 has no school-holiday variable, so `uni_lectures` may partly stand in for it.
- In the Week 4 notebook, adding both variables gave 19.18 %, worse than `uni_lectures` alone (19.08 %).

**Fix:** if card 04 (school holidays) is adopted, re-test `uni_lectures` on top of it before drawing any conclusion.

### 7. NOTE (Question): the decision rule was applied as written
**Evidence**
- I recomputed from the saved predictions on the same 1,841 validation rows (ids matched one to one, same turnover values):

| | Overall MAPE |
|---|---|
| Card 08 | 19.37 % |
| Card 02 | 19.60 % |
| Card 01 | 22.04 % |

- Gain vs card 02: 0.23 points. No group is more than 1 point worse (worst: cakes −0.11). Rule says adopt only at ≥ 0.5 points, so the card is **rejected**.
- The rule was not loosened: the threshold stayed at 0.5. The reference changed from "current best" to card 02, which is the current best linear card.
- Results are reported next to card 01, as the card asks.
- The only problem is the "discuss" clause, which rests on the unsupported "consistent" claim (finding 1).

**Fix:** none for the strict rule. Keep the verdict REJECTED.

### 8. NOTE (Validity): the only change vs card 02 is `uni_lectures`; no leakage found
**Evidence**
- **Only one change:** a line-by-line diff of the code cells of the two notebooks shows only the card name, `EXTRA = ['uni_lectures']` and the comparison code. Same data file, same split (training up to 2017-07-31), same design, same OLS. The feature is merged with a row-count assertion.
- **Reproduces:** my own refit reproduces the saved card 08 predictions exactly, and card 02's MAPE of 19.60 %.
- **Leakage:**
  - The flag is built only from a dates table, not from sales.
  - Real CAU lecture periods are published years ahead, so the flag is known at 14:00 the day before (canvas block 6).
  - The estimated dates are not leakage in themselves. The sources say they come from the pattern of other years, not from sales, and I found nothing in the notebook that tuned dates to sales.
  - Their risk is wrong dates (finding 2), not future information.
  - Nothing is scaled or encoded with validation data.
- **Kaggle upload:** has exactly Kaggle's 1,830 ids, in Kaggle's order, header `id,umsatz`, no missing values. It is git-ignored (`*_kaggle.csv`).

**Fix:** none.

### 9. NOTE (Validity, checks): 58 of 58 checks pass; two small gaps
**Evidence:** `uv run pytest checks/` gives 58 passed. The refit check (numpy least squares on training rows only) is a real independent check of the fitting and of the split. `test_university_lectures.py` rebuilds the flag independently and pins known CAU dates. Gaps:
- **(a)** The refit check copies the same `design` code as the notebook. So it would not catch a wrongly defined feature, and nothing checks the dates in the validation year against an outside source. The pinned dates are all from 2014–2015.
- **(b)** The seasonal bread model is rank-deficient in both card 02 and card 08: there, `day_before_holiday` is exactly `christmas_eve + new_years_eve`. Its three event coefficients cannot be read one by one. This is the source of the `SingularMatrixWarning` in the notebook, which is not explained. Predictions are not affected.

**Fix:**
- (a) When the dates are confirmed, add one pinned validation-year date per semester to `test_known_dates`.
- (b) Add one sentence under the warning explaining it, or drop `day_before_holiday` for seasonal bread.

### 10. NOTE (Validity): the reference card 02 is itself not yet reviewed or committed
**Evidence**
- The card 02 notebook and outputs are untracked files.
- LOG.md marks card 02 "ADOPTED", but there is no review line for it (card 01 has one).
- Card 08 compares itself only to card 02.

**Fix:** review card 02 first (or at the same time). If card 02 changes, re-run card 08.

### 11. NOTE (Question, audience): wording is mostly good; two fixes
**Evidence**
- **Good:**
  - Coefficients are described as associations ("goes with"), not causes.
  - The surprising direction (fewer sales on lecture days) is called surprising.
  - The seasonal bread caveat is there.
  - The Kaggle file was not used to choose anything.
- **Missing:**
  - Any statement of uncertainty (finding 3).
  - The dependence on estimated dates (finding 2).
- **Too confident:** the Week 4 claim "probably not just the season" (from the placebo test on effects) does not carry over to the forecast gain, where a 28-day placebo does almost as well.

**Fix:** add one plain sentence for the operations manager: "Adding university lecture dates does not make the daily forecast reliably better; it is left out." Keep the technical detail in the LOG entry.

---

## Recommendation: **drop** (for now)

Keep the verdict REJECTED and do not add `uni_lectures` to the model. The strict rule rejects it, and the gain:
- is within the noise;
- swings between about −0.04 and +0.40 points when one estimated date moves by 1–2 weeks;
- is matched by fake dates moved 4 weeks earlier.

Before the team call, correct the "consistent" claim (finding 1) and restore or justify the dropped date check (finding 2).

Re-open the card only if:
- the real CAU dates for SS 2017, WS 2017/18 and SS 2018 are confirmed, and
- it is re-tested on top of school holidays (card 04) with a rule agreed in advance, ideally also on a second validation year.

The verdict is the team's. Record it in DECISIONS.md and the card 08 log entry. Canvas block 10 should not change, because this result is not accepted.

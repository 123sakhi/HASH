# Review of card 04 (Saikiran): card 02 + `school_holiday`

Review following `/review-results` on 2026-12-08 (data-checks, leakage and audience rules). It ran in the **same session** that built the card, not in a fresh one, so a teammate should read it critically. Every number below was recomputed by running code.

**What was reviewed:** `issues/04-saikiran-add-school-holidays.md`, `3_Model/saikiran-school-holidays.ipynb` and its outputs, the card 02 outputs, `0_DataPreparation/saikiran-school-holidays.ipynb` and its feature file, `checks/test_linear_cards.py`, `checks/test_school_holidays.py`, CANVAS (blocks 2, 4, 6, 9), DECISIONS (D8, B1–B6) and `experiments/LOG.md`.

**Short answer:** the notebook is correct and reproduces. The rule rejects the card (gain 0.01 points, rule needs 0.5), and that verdict is right. The result is a clear and useful negative finding: school holidays go with more rolls and croissants, but adding them does not make the daily forecast better than card 02.

---

## Axis 1: Validity

### 1. NOTE: checks are green and independent
- All 8 checks for `card04_saikiran` pass. The key one refits the model with numpy least squares on training rows only and gets the same predictions (independent source of truth, no leakage).
- `checks/test_school_holidays.py` stays green. The merge keeps the row count (11,282) and every row gets a value.
- On this laptop, five Kaggle-file checks of cards 01, 02 and 08 failed at first because their upload files (`*_kaggle.csv`) are made locally and never committed. They pass after making those files from the committed submissions. Not a problem of this card.

### 2. NOTE: no leakage
- School holidays are fixed years ahead (canvas block 6), so the variable is known the evening before, also for the Kaggle year (the feature covers 2013-07-01 to 2019-07-31, one row per day).
- Split by date (B1): fit up to 2017-07-31, validation 2017-08-01 to 2018-07-31, the same 1,841 rows as card 01.

### 3. NOTE: the 0.01-point gain is noise
- Overall 19.59 % vs card 02 19.60 %. Resampling whole weeks of the validation year (5,000 times): 95 % range of the gain **−0.68 to +0.66 points**; card 04 is not better in **48 %** of resampled years, and only 7 % reach the 0.5 the rule asks for.
- Per group the differences are small and mixed (rolls +0.14, croissants +0.07, cakes −0.23, bread −0.11 points).

### 4. NOTE (important for the finding): worse on exactly the days it is meant to help
- On school holiday days card 04 is worse than card 02: MAPE **22.3 vs 20.1 %** (490 rows). On the other days it is better: 18.6 vs 19.4 % (1,351 rows).
- Median over-forecast on holiday days: croissants −0.1 % → **+8.5 %**, rolls +5.6 % → **+15.7 %**. The training years (2013–2017) had a larger holiday boost than 2017/18, so the model over-forecasts holidays in the validation year.
- About half of all holiday days are in July and August (75 % of August days), so the month variables already carry much of the effect.

### 5. NOTE: not a fresh test
- The Week 4 effect (+27 / +28 %, `0_DataPreparation/saikiran-school-holidays.ipynb`) was computed on all `train` rows, which include the validation year. The feature was chosen partly by looking at this year. That would make the card look better, not worse, so it does not change the verdict.

### 6. NOTE: seasonal bread coefficient is not a holiday effect
- Seasonal bread −25.6 %: in its rows the variable mostly compares the Christmas holidays with November and early December. Do not report it as "school holidays reduce seasonal bread".

## Axis 2: Question

- **Block 2 question (season and holidays):** answered. Holidays go with more rolls and croissants, but once weekday and month are known they add nothing to the forecast.
- **Decision rule:** applied as written (≥ 0.5 points better than card 02, no group more than 1 point worse): 0.01 < 0.5, **rejected**. No goalposts moved.
- **Claims:** the notebook uses "go with" (association), not "cause".
- **Limits:** one validation year only. The holiday boost may vary from year to year; a second validation year (e.g. 2016/17) would tell more.
- **Audience (operations manager):** the plain-words line in the notebook is understandable and not overstated.

## Recommendation

- **Forecast:** rejected (by the card's rule).
- **Finding:** **accept** as a valid negative result worth telling the operations manager: "school holidays go with more rolls and croissants, but knowing them does not improve the daily forecast beyond weekday and month". No blocking findings.
- Optional follow-up for the team call: card 08's review asked to re-test university lectures on top of school holidays; with card 04 rejected, that is no longer needed.

The verdict is the team's.

# Review of card 11 (the team's final model)

Reviewer: fresh session, 2026-12-21. I only read the repository and changed nothing in it. My own scripts are in (scratch script) (`verify.py`, `verify2.py`, `boot.py`).

## Verdict: **accept**. The Kaggle file is safe to submit.

I rebuilt the whole model separately, using plain numpy and the prepared table, with no code taken from the notebook. My rebuild gives the same validation predictions and the same Kaggle upload, to within rounding (largest difference 2 × 10⁻¹⁴). Nothing I found blocks the submission. The notes below are about how to describe the result honestly, not about whether the file is correct.

## Kaggle upload file (`3_Model/card11_submission_kaggle.csv`): checked, correct

| What | Result |
|---|---|
| Header | `id,umsatz` ✔ |
| Rows | 1,830, the same ids in the same order as `data_private/kaggle_test.csv`, no duplicates ✔ |
| Missing or ≤ 0 values | none (smallest 38.5 €) ✔ |
| Same ids as card 10's upload | yes ✔ |
| Trend frozen at the last training day | the final refit freezes the trend at 5.08 years = **2018-07-31** ✔ |
| Training rows used in the final refit | 2013-07-01 to 2018-07-31 only. No test-year turnover is used (it is empty) ✔ |
| Test-year inputs | no missing values. School holidays in the test year match the known Schleswig-Holstein dates (summer to 18 Aug 2018, autumn 1–19 Oct, Christmas 21 Dec–4 Jan, Easter 4–18 Apr, 31 May, summer from 1 Jul 2019) ✔ |
| Git | both the upload file and `data_private/` are git-ignored ✔ |

**Is it plausible next to card 10's upload?** Yes. Per product group, card 11's forecast totals are within 1 % of card 10's (bread 40,942 vs 40,756 €; rolls 124,912 vs 123,470 €). On single days card 11 differs from card 10 by about −20 % to +25 % for most groups and by up to ±32 % for seasonal bread, which is expected once weather and school holidays are added. The largest forecast is 1,356 € for cakes on 31 Dec 2018 (card 10: 1,374 €). Card 11's daily forecasts are about 2 to 10 % lower than the actual daily averages of 2017/18. That fits the known shortfall: the forecasts run too low. For Kaggle's measure (MAPE), a forecast that is somewhat too low is not penalised more than one that is too high, so this does not argue against submitting.

## Validity

- **Checks:** `uv run pytest checks/ -q` → **112 passed**. The card 11 checks refit the model separately with numpy and with the trend frozen, so they do not just repeat the notebook's own numbers.
- **Numbers reproduced:** validation MAPE **17.64 %** on the same 1,841 rows as card 01. Every per-group number, the bias (bread −13.4 %, croissants −11.8 %) and the share of fresh-goods days forecast too low (62.9 %) match the notebook.
- **Leakage:** none beyond what the team already accepted. The trend for the validation year is frozen at 2017-07-31 and for Kaggle at 2018-07-31. Observed weather is a known "best case" (canvas block 6). For Kaggle the course allows it, but a real bakery would only have a weather forecast.

## Findings, most serious first (none blocking)

1. **Note. The gain over card 10 is within the noise.** Card 11 is 0.29 points better than card 10. A week-by-week bootstrap (re-drawing whole weeks of the validation year at random 5,000 times) gives a 95 % range of **−0.21 to +0.79 points**, so card 11 might really be no better than card 10. Without seasonal bread (only 56 rows) the gain is 0.20 points. Its lead over card 02, however, is clear: 1.97 points, 95 % range 1.09 to 2.85. And because the variables were picked after the results were seen, 17.64 % is a little optimistic, as the card itself says. *Fix:* say "about as good as card 10, clearly better than card 02", not "clearly the best".
2. **Note. The bread shortfall is still there.** Bread is forecast 13.4 % too low and croissants 11.8 % too low. Bread, rolls and croissants are too low on 63 % of days (card 02: 41 %). For bread alone, card 02 is better (17.49 % vs 18.24 %). The card states all of this. It matters for the presentation to the bakery, not for Kaggle.
3. **Note. Kiel Week got slightly worse:** 20.9 % (card 10: 20.4 %, card 02: 18.4 %; 45 rows).
4. **Note. Small slips in the text.**
   - The notebook's evaluation section still says "card 10 is the reference for this card's decision rule". That contradicts "no decision rule". Delete the sentence.
   - The LOG entry and canvas block 10 already say "Submitted to Kaggle". After uploading, add the date and the public score.
   - The LOG says "Review: pending". Set it to this verdict once the team agrees.
   - The notebook and its outputs are not committed yet.
5. **Note. A thin coefficient for seasonal bread.** The 31 Dec effect for seasonal bread rests on a single training day, and the model reports that some of its numbers are not uniquely determined (the same case as card 02). This changes no Kaggle row, because Kaggle's seasonal bread rows end on 28 Dec 2018.

## Question axis

The card has no decision rule, as the team chose, and it does not pretend to have one. It reports what it promised: MAPE against cards 10, 02 and 01, the special days, bias, and the share of days with too little. It says plainly that this is not a fresh test and that weather is a best case. It explains the coefficients as "goes with", not as causes. That is honest, and non-programmers can follow it.

## Recommendation

**Accept, and submit `3_Model/card11_submission_kaggle.csv`.** Then:

- record the Kaggle score in the LOG;
- fix the one stale sentence in the notebook;
- present card 11 as "about as good as card 10, clearly better than card 02, but too low on bread". Keep card 02 as the safer choice for fresh goods in the bakery story.

The verdict is the team's to record in `DECISIONS.md`.

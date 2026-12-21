# Review of card 12: card 11 without the trend, level set to the last year

Reviewer: fresh session, 2026-12-21. Repository read only; nothing was changed, committed or pushed. Scratch scripts: (scratch script) (rebuilds the model independently and checks the upload file) and (scratch script) (week-block bootstrap).

## Verdict: **accept**, with corrected wording

The numbers are correct, nothing leaks, and the Kaggle upload file is correct. You can upload it. The wording needs fixing before the result is reported, because the validation and practice years do **not** show that card 12 is better than card 11. The only reason to prefer card 12 is an argument about the level of the Kaggle year. That argument is reasonable, but it is not a measured result. Kaggle's private score is the only real test of it.

## What was re-run

- `uv run pytest checks/ -q`: **120 passed**.
- `3_Model/scripts/card12_practice_years.py`: reproduces every number in the card's table, including validation 17.64 %, practice years 17.83 % and 22.83 %, and the Kaggle-year levels of −2.8 / −0.3 / −2.0 / −1.6 %.
- The notebook was run from top to bottom in a **copy** of the repository. All five `card12_*.csv` outputs, including the upload file, came out byte-identical to the ones in the repo.
- An independent rebuild with numpy (`review.py`) matches the saved validation forecasts and the full test-year forecasts exactly (largest difference 2e-16).

## Findings, most serious first

### 1. Note (wording; fix before reporting): card 12 is not better than card 11 on any past year. It is a bet on the Kaggle year.

A week-block bootstrap resamples whole weeks of the validation year 2,000 times (seed 0), so we can see how much the difference would change by chance:

| card 12 compared with | points better | 95 % range | better in |
|---|---|---|---|
| card 11 | **+0.00** | −0.38 to +0.37 | 50 % of resamples |
| card 10 | +0.30 | −0.44 to +1.00 | 79 % |
| card 02 | **+1.97** | +1.30 to +2.67 | 100 % |

- Against card 11 the difference is exactly zero. By product group, card 12 is a little better for bread (+0.64, range +0.06 to +1.21) and a little worse for rolls (−0.59, range −1.14 to −0.04). Everything else is within chance.
- In both practice years card 12 is slightly **worse** than card 11: 17.83 vs 17.57 in 2016/17 and 22.83 vs 22.58 in 2015/16.
- Against card 02 the gain is clear in every year we can check.

**How to say it:** "Card 12 is as accurate as card 11 in validation (17.64 %) and slightly worse than card 11 in both practice years. It is clearly better than card 02 in all three years. We chose it over card 11 because of where it puts the level of the Kaggle year, not because it was more accurate on past data."

The notebook's line "about as good as card 11 in all three past years" is acceptable. The LOG's "As accurate as card 11 in validation **and the practice years**" overstates it.

### 2. Note: "Kaggle-year level close to actual 2017/18" is true by construction, so it is not evidence

Card 12 sets each group's level to fit its last 365 training days. For the Kaggle refit, those days are 2017/18. So the forecast **must** land near the 2017/18 level. Matching it does not show that the forecast is accurate. It only shows that the anchoring code works.

The remaining −1 to −3 % gap is also expected. The shift is an average of logs, which gives a "typical day" level slightly below the arithmetic mean. For bread that is about 2.4 %.

The real open question is whether sales in 2018/19 stayed at the 2017/18 level. No data in the repo can answer it.

The past data shows that "same level as last year" can be wrong as well. From 2016/17 to 2017/18, bread rose from 117 to 125 € per day (+7 %) and croissants from 150 to 160 € (+7 %). That rise is why card 12 still forecasts bread 9.5 % too low and croissants 6.8 % too low in validation. Too little bread is the costlier direction (canvas block 4).

### 3. Note (wording): "that was the reason card 11 lost on Kaggle" is a hypothesis, not a finding

The notebook's Result section ("That was the reason card 11 lost on Kaggle's public board") and the card 11 LOG entry ("Cause: the frozen trend …") state this as fact.

What we actually know: card 11 forecasts the Kaggle year 4–9 % below the 2017/18 level, and its public score was worse than card 02's. That fits the explanation, but it does not prove it. The public score also covers only part of the test rows.

Write it as "the likely cause". Card 12's public score will be one piece of evidence for or against it, and only a weak one, for the same reason.

### 4. Note: choosing this after seeing the public score is disclosed, but the variant search is only in the card

The card, the notebook and the LOG all say "chosen after seeing card 11's public Kaggle score; Kaggle's private score is the real test". That is honest.

Only the card's table shows that **four variants** were compared after the public score was known: card 11, no trend, re-anchored trend (B) and card 12. Variant B was **better** than card 12 in validation (17.51) and in 2016/17 (17.48). Card 12 was preferred mainly because its Kaggle-year level sits closer to 2017/18, and that reasoning comes from the public board.

This is mild. Nothing was fitted to the public score directly, and only one new upload is planned. But the LOG entry should add one sentence: "four variants compared after the public score; chosen by level argument, not by validation".

Also, do not upload several variants and keep the best public score. That would turn the public board into a training set.

### 5. Note: the practice-year numbers come from a script that is outside the repository

17.83 % and 22.83 % come from `3_Model/scripts/card12_practice_years.py`, which is not in the repo. The notebook quotes them "from the card", so a teammate cannot reproduce them.

Suggested fix: add the script to the repo, for example as `3_Model/card12_practice_years.py`, or as a cell in the notebook, and point to it from the LOG entry.

### 6. Note: no check covers the Kaggle refit's level shift

The checks rebuild the **validation** shift independently, with the window ending on 2017-07-31. For the Kaggle file, they only test that the upload equals `card12_submission.csv` filtered to Kaggle's ids. Nothing independently checks that the full submission used the 2017-08-01 to 2018-07-31 window.

I checked it by hand (see below) and it is correct. A small check for this would protect future cards.

## Verified correct

- **No leakage.**
  - Validation: the model is fitted to rows up to 2017-07-31. The level window runs from 2016-08-01 to 2017-07-31 (356 days with sales per group; seasonal bread has 52 days, 2016-11-03 to 2016-12-29). No validation-year sales are used.
  - Kaggle refit: the window runs from 2017-08-01 to 2018-07-31 (357 days; seasonal bread 2017-10-30 to 2017-12-27), all inside the training data. The test year has no sales, so it cannot leak.
- **Upload file `3_Model/card12_submission_kaggle.csv`:**
  - The header is exactly `id,umsatz`.
  - It has 1,830 rows, and the ids are identical to `data_private/kaggle_test.csv`, in the same order.
  - It has no duplicates and no missing values. The smallest forecast is 37.29 €.
  - The values equal my independent rebuild.
  - Git ignores it (rule `*_kaggle.csv`), and it also ignores `data_private/`.
  - Compared with card 11's upload, card 12 forecasts on average +6.5 % bread, +4.0 % rolls, +7.7 % croissants, +1.0 % confectionery, +4.9 % cakes and −3.3 % seasonal bread, as intended.
- The notebook's figures for MAPE by group, special days, bias and "too low on 54 % of fresh-goods days" are reproduced.
- Weather is observed weather, so the result is a best case. This is the same accepted limitation as cards 03 and 11, and it is stated.
- `uni_lectures` is merged in but not used. That is harmless.

## Suggested next steps for the team

1. Fix the wording in the LOG entry and the Result section (findings 1 and 3), and add the variant-search sentence (finding 4).
2. Put the practice-year script in the repo (finding 5).
3. Upload card 12 **once** and record its public score. Whatever it shows, report the private score as the real result.
4. The verdict is the team's. Record it in `DECISIONS.md` and in the card 12 LOG entry ("Review: pending").

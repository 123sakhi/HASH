# Review of card 03: card 02 + observed weather

Reviewer: fresh review agent, 2026-12-21. The repository was not changed. Scratch scripts are in (scratch script) (`verify.py`, `extra.py`, and a copy of the repo where the notebook was re-run).

## Verdict: **accept** (the forecast stays rejected by the rule; the finding is valid)

The numbers are correct and reproducible. Nothing is blocking. The rule was applied as written: 0.29 points is less than the 0.5 points the card asks for, so weather stays out. The finding ("weather helps a little, mostly rolls, croissants and seasonal bread, and less than the rule asks") holds. A few sentences in the Result section should be made more precise (see the notes below), but none of them changes the verdict.

## What I re-did myself

| Claim | My result | Matches? |
|---|---|---|
| Checks all pass | `uv run pytest checks/ -q`: 103 passed | yes |
| Notebook runs top to bottom | Re-ran it on a copy of the repo. All five `card03_*.csv` files came out byte-identical | yes |
| MAPE 19.31 % vs card 02 19.60 % | Separate refit with numpy (not statsmodels): 19.309 vs 19.603. The saved predictions match to rounding error | yes |
| Same rows as card 01 | 1,841 validation rows with the same ids, no duplicates. Training data ends 2017-07-31, before validation starts | yes |
| Week-block bootstrap: 95 % range 0.01 to 0.56, better in 98 % | `card03_extra.py`: 0.01 to 0.56, 97.8 %, better in 8 of 12 months, November 2017 +1.57 | yes |
| Side check: card 10 + weather 17.74 % vs 17.93 %, bread 14 % and croissants 13.5 % too low | `card10w.py`: 17.74 vs 17.93; bread −14.0 %, croissants −13.5 % (total forecast vs total sales) | yes |
| Kaggle file: 1,830 ids | 1,830 rows, header `id,umsatz`, exactly Kaggle's ids. The file is git-ignored (`*_kaggle.csv`), and the full 1,948-row file matches my refit | yes |
| Rank warning affects one validation day and no Kaggle rows | Validation fit: seasonal bread design has rank 16 of 17, and only 30 Oct 2017 gets an arbitrary forecast. The final refit on all training data has full rank, so no test-year row is affected | yes |
| Weather filled days are flagged; precipitation = codes 50–99 | Checked against the raw `wetter.csv`: the `weather_filled` flag matches the missing days exactly. Unfilled values equal the raw file. `precipitation` equals code 50–99 on every day | yes |

## Findings, most serious first

All of these are **notes**. None of them blocks the result.

1. **Note: "probably real" rests mostly on seasonal bread.** Seasonal bread (56 rows) gains 3.0 points (95 % range 0.91 to 5.15) and makes up 0.09 of the 0.29 points. Without seasonal bread the gain is 0.21 points, with a 95 % range of −0.04 to 0.44, which includes zero. For the five everyday groups, then, the gain is within chance, and "probably real" applies mainly to seasonal bread and rolls. *Fix:* add one sentence to the Result and the log.

2. **Note: "the real gain would be smaller than 0.29" is stated as certain. It is likely, but it was not measured.** As a rough lower bound I used *yesterday's* observed weather, which is known the evening before. That gives 19.40 %, or 0.20 points better than card 02, with a 95 % range of −0.02 to 0.43. A real weather forecast for tomorrow is better than "same as yesterday". So the realistic gain is probably between about 0.2 and 0.29 points, below the 0.5 the rule asks for either way. This supports the best-case label and the rejection. *Fix:* write "probably smaller", and give this range if the team wants a number.

3. **Note: the notebook adds a criterion the card does not have.** The rule cell also requires "no group more than 1 point worse" (from the Week 6 cards), and the verdict prints "see the rule's note on small, consistent gains", which does not exist in `issues/03-add-weather.md`. Neither changes the outcome: the result is rejected on the 0.5-point rule alone, and no group is more than 1 point worse anyway. *Fix:* either say that the extra condition comes from the Week 6 cards or drop it, and remove the reference to a note that does not exist.

4. **Note: one weather claim needs a qualifier.** "Rain: bread −6 %" is clear (p < 0.001), but bread's forecast does not improve (−0.04 points). Rain lowers bread sales on average, but knowing about rain does not make day-to-day bread forecasts better. Some claimed effects are weak. Croissants −3 % with rain has p = 0.06, rolls −1 % with rain has p = 0.29, and temperature and cloud for bread are pure noise (p = 0.93, 0.77). Cloud cover lowers 4 of 6 groups by about 0.4–0.5 % per octa, and seasonal bread by 3.6 %. "Most groups" is fair. The FINDINGS line "rain means about 6 % less bread" reads like a cause. *Fix:* write "rainy days go with about 6 % less bread", and say that this does not make bread forecasts better.

5. **Note: a segment got slightly worse.** Kiel Week MAPE goes from 18.4 to 19.1 (45 rows), and 24/31 Dec from 45.6 to 45.8 (11 rows). This is within chance on so few rows, but the Result section only lists gains by group. *Fix:* mention it in one line.

6. **Note: filled weather days.** Of the 25 filled days, 11 are in the validation year (incl. a 9-day gap from 30 Oct to 8 Nov 2017) and 13 in the test year. The gap is filled by interpolation, which uses the day *after* (canvas open question). Its effect is negligible: the 64 validation rows on filled days contribute 0.02 of the 0.29 points. November 2017's large gain (+1.6) is spread over rolls, croissants, cakes and seasonal bread, not just the filled days. The repo's own count of 26 filled days vs my 25 is probably a day without sales rows; it does not matter.

7. **Note: the new weather check is weak.** `test_card03_weather_complete_and_filled_days_flagged` checks that no weather value is missing after the training period, that the flags are 0/1 and that there are between 1 and 40 filled days. It does not compare the flag with the raw `wetter.csv`, so it would also pass with a wrong flag. I compared them myself and they match. *Fix (optional):* compare against the raw file in the check.

8. **Note: how often the weather code is missing changes over time.** It is missing on 28 % of training days, 12 % of validation days and 19 % of test-year days, and a missing code counts as "no precipitation" (D3). The share of rainy days still stays similar (35 %, 37 %, 34 %), so the effect is probably small. This is worth one line under limits.

9. **Note, housekeeping:** the DECISIONS entry "Card 03: rejected" was written before this review. It is correctly marked "Hanif (draft). Team confirms", so this is fine as long as the team confirms. In (scratch script), the first comment says "placebo: weather shifted by 1 year", but the script fits card 10 with and without weather. The comment is wrong, not the result.

## Leakage and rows (Validity axis)

- **Split:** by time. Fit up to 2017-07-31, validation 2017-08-01 to 2018-07-31, and the final refit up to 2018-07-31. No scaler, imputer or encoder is fitted on validation data.
- **Weather:** this is observed weather of the same day, which is not known the evening before. The team accepted this as a **best case** (canvas block 6, decision 2026-11-17). The notebook labels it as such in the title, the introduction and the Result, and the Kaggle upload was not submitted. The labelling is honest.
- **Comparison:** against card 02, as the card says, on the same rows, plus card 01, naive and the older weather regression (identical to card 03, as claimed). The current best card (card 10) is covered by the side check.

## Question axis

- The card answers canvas sub-question (c) on weather. It also gives a number for "what weather adds at most", which canvas block 6 asked for.
- The rule was applied as written: 0.29 is less than 0.5, so the forecast is rejected. The extra 1-point condition is stricter, not looser, and it changes nothing.
- The plain-language text is mostly clear for non-programmers. Fix the "means" vs "goes with" wording (note 4) and the certainty of "would be smaller" (note 2).

## Suggested record

Finding **accept**, forecast **rejected** (0.29 < 0.5). Weather adds about 0.2 to 0.3 points at most, mostly for seasonal bread and rolls, and does not fix card 10's bread shortfall. Adding weather anyway would be a deliberate exception and is the team's call.

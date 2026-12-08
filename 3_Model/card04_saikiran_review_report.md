# Review of card 04 (Saikiran): card 02 + `school_holiday`

Review done with `/review-results` on 2026-12-08 (data-checks, leakage and audience rules). Note: it was run in the same session where the card was built, not in a fresh one, so someone from the team should go through it again. All numbers were recomputed with code.

**What I looked at:** the card (`issues/04-saikiran-add-school-holidays.md`), the notebook `3_Model/saikiran-school-holidays.ipynb` and its outputs, card 02's outputs, the week 4 feature notebook and file, `checks/test_linear_cards.py`, `checks/test_school_holidays.py`, CANVAS (blocks 2, 4, 6, 9), DECISIONS (D8, B1–B6) and the log.

**In short:** the notebook is correct and gives the same result when run again. The rule rejects the card (0.01 points better, rule needs 0.5) and that is right. It is still a useful result: school holidays go with more rolls and croissants, but adding them does not make the daily forecast better than card 02.

---

## Part 1: Can we trust the number?

### 1. Checks: all green (note)
- All 8 checks for `card04_saikiran` pass. The most important one fits the model again with numpy on the training rows only and gets the same predictions, so there is no leakage.
- `checks/test_school_holidays.py` is still green. After the join there are still 11,282 rows and every row has a value.
- On my laptop 5 Kaggle-file checks (cards 01, 02, 08) failed at first. The reason is that the `*_kaggle.csv` files are only made locally and never committed. After making them from the committed submission files they pass. This has nothing to do with card 04.

### 2. Leakage: none (note)
- School holidays are fixed years ahead (canvas block 6), so we know them the evening before, and for the Kaggle year too. The feature file has one row per day from 2013-07-01 to 2019-07-31.
- Split by date as in B1: fit until 2017-07-31, validation 2017-08-01 to 2018-07-31, same 1,841 rows as card 01.

### 3. The 0.01 points are just noise (note)
- 19.59 % vs 19.60 % for card 02. I resampled whole weeks of the validation year 5,000 times: the gain is somewhere between −0.68 and +0.66 points (95 % range). In 48 % of the resampled years card 04 is not better at all, and only 7 % reach the 0.5 from the rule.
- Per group it goes both ways and is small: rolls +0.14, croissants +0.07, bread −0.11, cakes −0.23 points.

### 4. It gets worse exactly on the holiday days (note, important)
- On school holiday days card 04 is worse than card 02: MAPE 22.3 % vs 20.1 % (490 rows). On normal days it is better: 18.6 % vs 19.4 % (1,351 rows). Together that is almost zero.
- Median over-forecast on holiday days: croissants go from −0.1 % to +8.5 %, rolls from +5.6 % to +15.7 %. In the training years (2013–2017) the holidays had a bigger effect than in 2017/18, so now the model guesses too high in the holidays.
- About half of the holiday days are in July and August (75 % of all August days are holidays). The month variables already take care of a lot of that.

### 5. Not a completely fresh test (note)
- The +27 / +28 % from week 4 were calculated on all `train` rows, and those include the validation year. So I picked the feature partly by looking at this year. That would help the card, not hurt it, and it still didn't get better. So the verdict stays.

### 6. Seasonal bread −25.6 % is not really about holidays (note)
- Seasonal bread is only sold Oct–Jan, so for it the variable mostly compares the Christmas holidays with November and early December. We shouldn't say "school holidays lower seasonal bread".

## Part 2: Does it help the project?

- **Question from block 2 (season and holidays):** yes, answered. Holidays go with more rolls and croissants, but when weekday and month are already in the model they don't add anything to the forecast.
- **Rule:** used exactly as written in the card (at least 0.5 better than card 02, no group more than 1 point worse). 0.01 < 0.5, so **rejected**.
- **Wording:** the notebook says "go with", not "cause". Good.
- **Limits:** only one validation year. The holiday effect could be different in other years; testing on a second year (e.g. 2016/17) would tell us more.
- **For the operations manager:** the plain-words sentence in the notebook is easy to understand and doesn't claim too much.

## Recommendation

- **Forecast:** rejected (by the rule).
- **Finding:** **accept**. It's a valid negative result that's worth telling the operations manager: "school holidays go with more rolls and croissants, but knowing them doesn't make the daily forecast better than weekday and month". Nothing blocking.
- For the team call: card 08's review said to test uni lectures again on top of school holidays. Since card 04 is rejected, card 02 stays the base and that isn't needed.

The final verdict is the team's.

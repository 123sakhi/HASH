# Review of card 02: linear regression with calendar, holidays and Kiel Week

Reviewed 2026-12-08 with `/review-results`, in a fresh session, read-only. Every number below comes from code I ran: the checks, a fresh run of the notebook in a scratch copy, an independent refit and a resampling of the errors.

## What I verified

- **Checks:** `uv run pytest checks/` gives 58 passed, 0 failed.
- **Reproducible:** I ran the notebook from top to bottom in a scratch copy of the repo. All five `card02_*.csv` outputs came out byte-identical to the saved files.
- **No leakage:** I built my own refit. Weekday, month, holiday, day before a holiday, 24 Dec and 31 Dec come straight from the date and the `holidays` package (SH), not from the prepared columns. I fitted it with numpy least squares on rows up to 2017-07-31 only. It reproduces every saved validation prediction (largest relative difference 7e-15). My calendar features match the prepared ones on every row. All variables are calendar or event dates, so they are known in advance (canvas block 6). The Kaggle file is refit on all training data, as B6 says.
- **Same rows as card 01:** 1,841 validation rows, the same ids. The actual turnover in the predictions file equals the prepared table.
- **Metrics recomputed** from the saved predictions: MAPE overall 19.60 % (card 01 22.04 %, naive 22.39 %). MAE 33.9 € vs 37.4 € for card 01.
- **Kaggle coverage:** the upload has 1,830 ids, in the same order as `kaggle_test.csv`. None are missing, all values are positive, and each value equals the matching row in `card02_submission.csv`.

## Findings (most serious first)

No finding is blocking.

**1. Note: "ADOPTED" needs a scope, because card 02 does not beat the current best model.**
*Evidence:* The canvas (block 9) names the linear regression with weather (`2_BaselineModel`, 19.31 %) as the best model so far. On the same 1,841 rows, card 02 scores 19.60 %. Card 02 is that same model without weather, and it is 0.29 points worse. When I resample whole weeks, the 95 % range of that gap is 0.03 to 0.56 points. The notebook and the log entry compare only with card 01 and naive. The log's "Change vs. previous best" line names card 01 as the previous best.
*Why it matters:* A reader could think card 02 is now the best model. The comparison also answers a question the team set itself (decision of 2026-11-17: "run the model without weather to see what weather adds at most"). Observed weather adds about 0.3 points at most, and this is a best case.
*Fix:* Add the 19.31 % model as a third column in the MAPE table. Write the verdict as "adopted as the weather-free calendar model; it beats card 01 but not the regression with weather (19.3 %)". Record the "weather adds at most ~0.3 points" finding.

**2. Note: the note on seasonal bread being "rank-deficient" is wrong where it says forecasts are not affected.**
*Evidence:* In seasonal bread's fit rows (to 2017-07-31), "day before a holiday" happens only on 24 Dec (4×) or 31 Dec (1×). So the model cannot split the effect between these columns: the design has 13 columns but rank 12. statsmodels then picks one arbitrary split: day before holiday −25 %, 24 Dec −1 %, 31 Dec −24 %. But the validation year has a seasonal bread day that does not follow the pattern: **30 Oct 2017** (day before the one-off Reformation Day holiday). Its forecast takes the arbitrary −25 %: 20.6 € predicted vs 64.6 € actual (68 % error; without the arbitrary term it would be 27.4 €). The effect on overall MAPE is tiny (about 0.005 points). Also, "public holiday" is dropped for seasonal bread, because it never occurs in its training rows. In the prepared test year (not in Kaggle's file), 3 Oct, 31 Oct, 25/26 Dec and 1 Jan are therefore forecast as normal days. On 2 Oct and 30 Oct 2018, the "day before a holiday" effect is learned from a single day. The Kaggle rows are fine: seasonal bread there runs only from 1 Nov to 28 Dec 2018, with 24 Dec as the only special day, and the 24 Dec combination is well determined.
*Why it matters:* The checks cannot catch this. The independent refit in `test_linear_cards.py` uses the same least-squares rule, which makes the same arbitrary choice.
*Fix:* Correct the sentence to: "Kaggle rows are not affected; one validation day (30 Oct 2017) and some prepared test-year days are." Then either drop `day_before_holiday` for seasonal bread or fold it into the 24/31 Dec columns for that group.

**3. Note: the coefficient wording misreads 24 Dec and 31 Dec.**
*Evidence:* 24 Dec and 31 Dec are always also "day before a holiday" (=1 on every 24/31 Dec, 2013–2018). So the 24 Dec and 31 Dec coefficients are *extra* effects on top of the day-before effect. The notebook says "New Year's Eve goes with about 7× the usual cakes (+612 %)". The full 31 Dec effect for cakes is exp(0.143 + 1.963) − 1, about +720 % (about 8× a normal December day of the same weekday). Read alone, croissants on 24 Dec "−13.5 %" looks like a drop. Combined with the day-before effect (+21.7 %), it is about +5 %. Each 24/31 Dec estimate rests on about 4–5 days, and the p-values assume independent days, as the notebook says.
*Fix:* Show the combined effect for 24 Dec and 31 Dec (day before + own column) in the table and the summary. Add "based on about 4–5 days each".

**4. Note: "better on every segment" and the special-day half of the hypothesis are not backed by enough data.**
*Evidence:* The overall gain over card 01 is solid: 2.44 points (95 % range 1.7 to 3.2, resampling whole weeks). It is also solid for five groups. For seasonal bread the range is −0.5 to +10.5, so not shown. For the special days the differences are within chance:
- Kiel Week: 18.4 vs 19.3 %, 45 rows on 9 days, range −3.1 to +4.6.
- 24/31 Dec: 45.6 vs 50.8 %, 11 rows on 2 days, range −11.5 to +25.4.

The decision rule was applied as written and passes on its first branch (≥ 0.5 points overall), so the verdict stands. But the card's hypothesis ("especially on special days") is not shown. The notebook also reports `special days better: True` without noting the noise.
*Fix:* Add "within chance (9 days / 2 days)" to the segment lines. Record hypothesis "especially on special days" as not shown.

**5. Note: an unsupported claim about why naive wins on rolls and 24/31 Dec.**
*Evidence:* The result says "Recent sales track these better than any calendar variable can." Nothing in the card tests this. On 24/31 Dec there is a simpler reason: in 2017 both days were Sundays, so naive's forecast for 31 Dec is the actual sales of 24 Dec, another special day. That is luck of the calendar, based on 11 rows.
*Fix:* Write it as an idea to test ("possibly because recent sales carry information the calendar does not; not tested"), and mention the Sunday coincidence.

**6. Note: forecasts lean in one direction for some groups, which matters for the operations manager.**
*Evidence:* Sum of forecasts divided by sum of actual sales, validation year:
- Rolls 1.09 (median error +12 %)
- Cakes 1.07
- Bread 0.94
- Seasonal bread 0.94

For bread this means about 6 % too little, the direction the team marked as costlier for fresh goods (block 4). Rolls, where card 02 is still clearly worse than naive (16.9 vs 13.7 %), are forecast too high.
*Fix:* Add a short bias line per group to the result. Keep it in mind for the range the manager is meant to get (block 3), which this card does not yet give.

**7. Note: small gaps in the checks and the log.**
*Evidence:*
- `test_coefficient_for_every_feature_in_every_group` checks only the event columns, and skips seasonal bread.
- The Kaggle check tests the ids, but not that the upload values equal `card02_submission.csv` (I confirmed they do).
- The refit check duplicates the notebook's design code and solver, so it proves "fit on training rows only" but not "features built correctly". The feature checks in `test_prepared_data.py` cover that part, and my date-based refit agrees.
- The log entry for card 02 ends with the placeholder "Finding: FINDING_CARD02".
- The notebook loads the lecture file although card 02 does not use it.

*Fix:* Add a check that the Kaggle upload values equal the full submission. Replace the placeholder in the log. The rest is optional.

## Recommendation

**Accept** card 02 as the weather-free calendar model. The number is trustworthy: no leakage, it reproduces, all checks pass, every Kaggle id is predicted, and the decision rule was applied as written (2.44 points better than card 01, clearly more than chance). Before you use the text in reports or slides, fix the wording:
- the scope of "adopted" against the 19.3 % model (finding 1)
- the seasonal bread note (finding 2)
- the combined 24/31 Dec effects (finding 3)
- the noise on special days and the unsupported naive claim (findings 4 and 5)

The verdict is the team's: record it in `DECISIONS.md` and the card 02 log entry.

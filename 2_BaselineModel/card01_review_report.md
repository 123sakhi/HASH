# Review of card 01: end-to-end baseline (average per product group, weekday and month)

*Reviewed 2026-12-01, read-only, using the `review-results` skill (with `data-checks`, `leakage` and `audience`). Repository state: local `main` is the same as GitHub `main` (commit e19ae36), so no teammate commits are missing. The numbers were recomputed with separate scripts, and the notebook was re-run in a copy of the repository.*

## What I verified (no problems found)

- **Checks:** `uv run pytest checks/ -q` gives **42 passed**, none failed.
- **The notebook runs top to bottom.** I re-ran it in a copy of the repository. All three output files came out byte-for-byte identical to the saved ones.
- **No leakage:** I recomputed the averages with my own code from training rows only (up to 2017-07-31). I took weekday and month from the date itself, not from the prepared columns. All 1,841 validation predictions match (largest difference 6e-14). If the validation rows had been used in the averages, predictions would move by 5.2 € on average, so the check would notice leakage. Training ends 2017-07-31 and validation is exactly 2017-08-01 to 2018-07-31 (split B1). No date is in both.
- **The numbers in the log are correct.** From the saved predictions I get MAPE 22.04 % overall, against 22.39 % for naive and 19.31 % for the linear regression. Per group, segment and row count, my numbers equal the values in `LOG.md` and `card01_validation_metrics.csv`.
- **The submission covers every test id once:** 1,948 unique ids, the same as the prepared test-year rows. The format is `YYMMDD` + group, dates run from 2018-08-01 to 2019-07-31, groups 1–5 have 365 days each, and seasonal bread has 123 days (Oct–Jan). No value is missing or negative. A refit on all training data reproduces the file exactly.
- **The card's decision rule was applied as written.** The rule is: "adopt as end-to-end baseline if all checks are green, report next to naive (22.4 %) and the linear regression (19.3 %), it does not have to beat the regression". All checks are green and both comparisons are reported, so nothing was moved after the result came in.

## Findings (most serious first)

There are no **blocking** findings. All findings are **notes**.

1. **Note: "beats naive overall" is not shown. The difference is smaller than the noise.** (Question and Validity axes)
   - *Evidence:* Card 01 is 0.35 points better than naive (22.0 % vs. 22.4 %). I resampled whole weeks of the validation year 2,000 times (a block bootstrap). It gives a 95 % range for the difference of **−2.6 to +1.7 points**, and in 37 % of the resamples card 01 is *not* better. On MAE (our second metric) it is a tie: 37.38 vs. 37.34, so card 01 is very slightly worse. The card's hypothesis and plan hypothesis 1 both say "calendar alone beats the naive forecast". The log verdict says "beats naive overall".
   - *Suggested fix:* Change the log and notebook verdict to: "about as good as naive overall (22.0 vs. 22.4 %, within the noise of one validation year). Adopted as end-to-end baseline under the card's rule. Hypothesis 1 not confirmed." Plan hypothesis 1 says "if not, rethink before adding more". The team has to decide whether that applies. The linear regression already beats naive clearly (19.3 %), which suggests that adding features is still worth trying.

2. **Note: several segments are worse than naive, and the plan's "good enough" bar is not met.** (Validity: segments)
   - *Evidence:* Card 01 is worse than naive in these segments:
     - **Rolls** (18.9 vs. 13.7 %), on *every* weekday.
     - **Seasonal bread** (54.3 vs. 48.4 %).
     - **Weekends** (22.6 vs. 21.8 %).
     - **24 and 31 December** (50.8 vs. 35.5 %, only 11 rows).
     - **Cakes** from Tuesday to Saturday.
     - The months **February, July, August, November and December**.

     It beats naive in only 4 of 6 groups. The plan says a model used for the manager must beat naive in at least 5 of 6 groups, including bread, rolls and croissants. Most of these segment results are already in the log.
   - *Suggested fix:* Add one sentence to the log: "Not suitable for the operations manager (loses to naive for rolls and on 24/31 Dec). Comparison baseline only."

3. **Note: the model forecasts too high in every product group.** (Question: claims and limits)
   - *Evidence:* The average signed error is positive for every group: Bread +2 %, Confectionery +8 %, Croissants +8 %, Cakes +13 %, Rolls +14 %, Seasonal bread +35 %. For rolls, 80 % of validation days are over-forecast. The average rolls turnover fell from 433 € (Aug 2013–Jul 2014) to 369 € (Aug 2017–Jul 2018), and an average over all training years does not follow that fall. So the notebook's explanation for rolls ("level changed between years") is supported by the data. The same bias will be in the Kaggle file. Over-forecasting is the less costly direction for fresh goods (canvas block 4, still to confirm with the client), but MAPE still counts it as error.
   - *Suggested fix:* State the over-forecast in the result. Whether later cards should give recent years more weight is a team decision, because B5 said "no trend".

4. **Note: the Kaggle ids come from our own code. Nobody has compared them with the Kaggle sample submission yet.** (Validity: evaluation data)
   - *Evidence:* The data preparation builds the test rows itself: every day × groups 1–5, plus seasonal bread for Oct–Jan. The check `test_submission_matches_test_ids` compares the file with those same self-built rows, so it cannot find a mismatch with Kaggle. AGENTS.md says to confirm the format against the sample submission in the Kaggle Data tab. The row count (1,948) and the id format agree with AGENTS.md and the dataset README.
   - *Suggested fix:* Before uploading, compare the ids and columns with Kaggle's sample submission. The notebook suggests checking "whether the Kaggle score is close to 22 %". That is fine as a one-off sanity check, but never use the Kaggle score to choose between models, because the test year is used only once.

5. **Note: Kiel Week looks good partly because normal June days get worse.** (Question: claims)
   - *Evidence:* 30 % of the June training rows are Kiel Week days, so the June averages are pushed up. In the validation June, ordinary days are over-forecast by +8.6 % on average and Kiel Week days are under-forecast by −4.2 %. The notebook's sentence ("the June averages already contain earlier Kiel Weeks") is correct, but it leaves out this cost.
   - *Suggested fix:* Add this side effect to the notebook's result text. It is also a reason to give Kiel Week its own flag in card 02.

6. **Note: the leakage check was built differently from what the card describes.** (Validity: checks)
   - *Evidence:* The card promised a check that "the prediction does not change when validation turnover is removed". The test instead recomputes the averages from training rows only. This is a reasonable check: it uses separate code, and my own independent recompute shows it would catch leakage. The notebook also predicts with turnover removed (`valid.drop(columns="Umsatz")`). The check uses the same groupby method as the notebook, so it is only partly independent.
   - *Suggested fix:* Either update the card text to describe the check that exists, or add the blank-turnover test as the card promised.

7. **Note: some records are out of date or ahead of the review.** (Question: process)
   - *Evidence:*
     - Canvas block 9 already shows "01 average baseline ✅ (adopted)" before this review and before the team's verdict.
     - `DECISIONS.md` has no entry for card 01.
     - The log says "36 checks"; today 42 pass.
     - The canvas asks for MAE next to MAPE, but the log entry reports only MAPE.
   - *Suggested fix:* After the team's verdict, add a `DECISIONS.md` entry, update the log entry (check count, MAE overall 37.4 vs. 37.3 naive, the wording from finding 1) and keep the canvas tick only if the team accepts.

8. **Note: there is no uncertainty range yet.** (Validity: uncertainty, Question: audience)
   - *Evidence:* All results come from one validation year with no range. Canvas block 3 says the operations manager should get "between X and Y". That is not this card's job, but finding 1 shows that one year alone cannot separate models that are less than about 2 points apart.
   - *Suggested fix:* In later cards, report a week-block bootstrap range next to each MAPE difference. Treat gains below about 1–2 points over naive as uncertain.

## Recommendation: **accept**

Accept card 01 as the end-to-end baseline. The pipeline is correct, has no leakage, can be reproduced, and meets the card's decision rule exactly as written. One condition: change the claim "beats naive overall" to "about as good as naive (difference within noise)", and record plan hypothesis 1 as **not confirmed**. Do not offer this model to the operations manager. The final verdict belongs to the team; record it in `DECISIONS.md` and in the log entry.

# Review of card 13, corrected version (fresh session, 2026-12-21)

Reviewed: `issues/13-bakery-plan.md`, `3_Model/card13-bakery-plan.ipynb` (Result section), `3_Model/card13_bakery_plan.csv`, `card13_margin_test.csv`, `card13_test_forecasts.csv`, `checks/test_bakery_plan.py`, and the card 13 lines in LOG, DECISIONS, CANVAS, FINDINGS and README. I did not change anything in the repository. My scripts are in (scratch script): `nb_code.py` is the notebook's code, writing to `out/`, and `analysis.py` holds my own checks.

**Verdict: accept.** Nothing blocks it: there is no leakage, the numbers reproduce exactly, and the main finding of the first review is fixed. Some wording should still be tightened (notes 1 to 6 below), but none of it changes the result.

## What I checked and what holds

- **It runs and reproduces.** I ran the notebook's code from top to bottom. All three output files come out byte for byte the same as the saved ones. All 126 checks pass (`uv run pytest checks/ -q`).
- **No leakage, in any test year or in the 2018/19 plan.** For each test year I scrambled all sales from the first day of that year onward. The forecast and the rule B margins did not change at all. The model fits end on 2015-07-31, 2016-07-31 and 2017-07-31. The 2018/19 plan is fitted on training data up to 2018-07-31, and the test rows have no sales in them. Rule B learns only from the model's errors inside its own training data.
- **The earlier review's blocking finding is fixed.** The card now reports all three test years and both rules, and it drops the claim of savings at every k. The first review's notes are also mostly handled: the card now says "product-days" and also gives days with any shortage. The notebook now explains the "aims at the typical day" reason. The check now recomputes every cost change from the saved forecasts.
- **All numbers in the claims match the outputs.** At k = 2, rule B changes the cost by +16.5 / −7.9 / −8.4 %, and rule A by +25.5 / +21.6 / −10.2 %. At k = 3, rule B gives +19.4 / −18.1 / −19.7 %; at k = 1.2, +6.2 / −0.6 / −0.3 %. With the margin, product-days short fall from 50–52 % to 34–40 %, and days with any shortage from 75–80 % to 59–68 %. Fresh-goods sales fell 13.2 % in 2015/16. The plan's margins are, for bread / rolls / croissants: ×0.989/1.006/1.026 at k = 1.2, ×1.060/1.062/1.102 at k = 2, and ×1.116/1.088/1.151 at k = 3. I reproduced the card 12 rows and the 6-month bread rows of the "Tested before building" table exactly. I did not check the two "mean level" rows.
- **The savings are larger than the noise within each year.** I resampled whole weeks 2,000 times. At k = 2 the cost change ranges (95 %) from −14 % to −1 % in 2016/17, from −13 % to −3 % in 2017/18, and from +11 % to +22 % in 2015/16. At k = 1.2 the range includes zero in both good years. That matches "almost no difference".

## Findings, most serious first (all are notes, none blocks)

1. **Rule B was chosen after seeing these same three years.** The first review suggested rule B after it had seen it save 8 % in 2016/17 and 2017/18. So "+17 / −8 / −8 %" is not a fresh test of rule B, just as the 6-month bread level is not, and the card states that openly only for the bread level. With only two rules and a clear reason for B, the risk is small. *Fix:* add one sentence: "Rule B was picked after seeing these years; 2018/19 is its first real test."

2. **"Drop the margin in a falling year" cannot be done as written.** The bakery only learns that a year is falling afterwards, and no warning signal was tested. Also, 2015/16 lost money because the forecast was too high (rolls +15 %, croissants +20 %), and the margin added to that. The advice appears in the Result section and in DECISIONS. *Fix:* say "the margin assumes sales do not fall. We have no tested way to see a falling year coming, so review it after a few months of real sales."

3. **The saving comes from February to July, not from the whole year.** At k = 2, rule B saved −0.5 % (2016/17) and +0.3 % (2017/18) from August to January. From February to July it saved −14 % in both years. The first review noted this as well, and the card does not mention it. One fixed margin for the whole year hides this. *Fix:* add one line, or leave it as an open idea.

4. **The margin hardly helps rolls.** At k = 2, rolls saved only −1 % and −3 % in the good years, but cost +19 % in 2015/16. Bread saved −9 % in both good years, and croissants −16 % and −15 %. The plain-language lines name only bread and croissants, which is fair, but the plan still puts ×1.06 on rolls. *Fix:* show the effect per product. The team may want no margin on rolls.

5. **At k = 1.2 the "safety margin" cuts bread (×0.99), and the reason is not given.** Bread's level comes from the last 6 months, but rule B takes its errors over the last 12 months. The earlier half-year was lower (mean log error −0.06 in the first half, 0.00 in the second), and that pulls the bread margin down. The effect is small, but someone reading the table will wonder why. *Fix:* add one sentence, or take bread's errors from the same 182 days.

6. **Wording left over from before:**
   - `issues/13-bakery-plan.md` "Why" still says "MAPE rewards forecasting too low" and "63 % of days". The notebook was corrected to "aims at the typical day" and "product-days", but the card file was not.
   - FINDINGS and README say forecasts are "short on about half of the days". That holds for product-days; at least one fresh product is short on 75–80 % of days.
   - Every result uses observed weather, so it is a best case (canvas block 6). The Result section does not say so.
   - Rule B learns from in-sample errors, which are a little narrower than the errors on unseen data (e.g. croissants 0.20 vs 0.23 log spread). So the margins are, if anything, slightly too small. That is fine to mention, not to fix.

7. **Two small points about the checks.** `test_test_forecasts_use_only_earlier_years` only checks that the test rows fall on or after the start of the test year. It does not check what the model was fitted on. My scramble test covers that, so a similar check could be added. The cost check recomputes the cost from the saved forecasts and margins, which is a real independent check. The margins themselves are not recomputed, because the model's errors are not saved.

## Kaggle
Unchanged and correct: card 12 stays the Kaggle forecast, because a margin can only make MAPE worse.

## Open (the team's to decide)
The cost ratio k is still a team assumption, and the bakery has to confirm it. At k = 1.2 the margin makes no difference. The case for a margin only holds if a shortfall costs clearly more than a leftover.

# Review of card 10 (Huie): card 02 + frozen trend

Review done with `/review-results` on 2026-12-15 (data-checks, leakage and audience rules). The two axes were run as two separate sub-agents with fresh context, but in the same session where the card was built, so someone from the team should go through it again. All numbers were recomputed with code; they reproduce the notebook exactly.

**What we looked at:** the card (`issues/10-huie-frozen-trend.md`), the notebook `3_Model/huie-frozen-trend.ipynb` and its outputs, cards 01, 02 and 09 outputs, `checks/test_linear_cards.py`, CANVAS (blocks 2, 3, 4, 6, 9), DECISIONS (incl. B1–B6 and the adoption entry on branch `huie/adopt-card-10`), FINDINGS and the log.

**In short:** the number is correct (17.93 %, no leakage, right rows) and the gain over card 02 is larger than chance. The rule rejects the card (seasonal bread −1.32 points), and it was applied as written. The finding is useful: the turnover level shifts between years, and taking that into account clearly helps rolls and cakes. But card 10 forecasts too little bread **and croissants**, and the proposed adoption reverses team decision B5. So: **finding accept, forecast rejected; card 10 is not fit to be the "best card" as things stand.**

---

## Part 1: Can we trust the number?

### 1. Checks: all card 10 checks green (note)
- All `card10_huie` checks pass. An independent numpy refit on training rows only gives the same predictions (to 1e-14), so there is no leakage in the fit.
- 11 Kaggle-file checks for *other* cards fail on this computer only because their `*_kaggle.csv` files exist only on teammates' machines. Not about card 10.
- **Gap:** no check confirms the test-year forecast (refit on all training data, trend frozen at 2018-07-31). Checked by hand: all 1,948 rows match, and the Kaggle file has Kaggle's 1,830 ids in order with header `id,umsatz`. *Fix:* add a test-year refit check.

### 2. The corrected check was right, but the verdict hangs on it (note)
- The card defines the freeze as "the last training day (validation: 2017-07-31)". The check had frozen seasonal bread at its own last sales day (2016-12-29); correcting the check to the card's definition was right and is logged.
- With the other definition, seasonal bread would be −0.96 points and the card would **pass**. Switching now would be choosing after seeing the result, so the definition stays. But the rejection depends on a detail.

### 3. Leakage: no feature leaks; the choice of variant used knowledge of the validation year (note)
- All features come from the calendar; nothing is fitted on validation rows.
- The frozen variant was chosen after card 09's overshoot on the validation year was known. On the practice years it was the *worst* of the three trend variants (frozen 19.90 %, half 19.73 %, full 19.64 %). B5 (2026-11-17) also already said "2017/18 rose again".
- Sensitivity only (not for choosing): on validation, frozen 17.93 %, half 18.13 %, full 18.38 %. All beat card 02 by at least 1.2 points, so "a trend helps overall" does not depend on the choice, but **1.67 is slightly optimistic**. *Fix:* report the gain as about 1.2–1.7 points.

### 4. Evaluation data: OK
- Same 1,841 ids as card 01, validation 2017-08-01 to 2018-07-31; card 01 and card 02 compared on the same rows.

### 5. Uncertainty: the overall gain is real; bread and seasonal bread lean worse (note)
- Week-block bootstrap (2,000, seed 0): vs card 02 +1.67 points (95 % range 0.72 to 2.63, better in 100 %); vs card 01 +4.11 (2.75 to 5.52).
- Per group (95 % range; share of resamples where card 10 is better): rolls 3.23 to 6.83 (100 %), cakes 1.47 to 4.58 (100 %), croissants −0.49 to 3.87 (93 %), confectionery −0.09 to 0.33 (86 %), **bread −2.01 to +0.17 (5 %)**, **seasonal bread −3.18 to +0.35 (7 %)**.
- MAE 31.6 vs 33.9 € overall, but bread worse (25.0 vs 22.1 €).

### 6. Segments: the good overall number hides under-forecasting in the costlier direction (blocking for adoption, not for the finding)
- **Bread:** forecasts ÷ sales 0.86 (card 02: 0.94). Too low on 72 % of days (card 02: 57 %), more than 10 % too low on 52 % of days (34 %).
- **Croissants are also 14 % too low** (0.86 vs 0.99; too low on 68 % of days vs 45 %). Croissants are a fresh daily good (block 4); neither the notebook nor DECISIONS mentions this.
- **The gap grows over the year:** all groups 0.94 (Q3 2017) → 0.83 (July 2018); bread 0.90 → 0.73.
- **Kiel Week** (45 rows, one week): worse, 20.4 % vs 18.4 % (bread 22.5 vs 18.4, croissants 14.8 vs 8.8).
- Better: weekends 19.5 vs 20.8, Mon–Fri 17.3 vs 19.1, seasonal bread season 18.6 vs 21.9, 24/31 Dec 40.0 vs 45.6 (11 rows), public holidays 14.7 vs 21.3 (15 rows).

### 7. Kaggle year: the frozen level is likely too low (note, strong)
- After the refit on all data the trend is gentler (bread −1.4 %, rolls −4.8 %, croissants −3.7 %, cakes −4.2 % per year), but the line still ends below the 2017/18 level (actual ÷ fitted: bread 1.09, croissants 1.10).
- Forecast daily average May–Jul 2019 vs actual May–Jul 2018: bread 122.0 vs 143.5 € (−15 %), **croissants 181.1 vs 226.9 € (−20 %)**, rolls 422.6 vs 472.6 € (−11 %), cakes 259.2 vs 287.9 € (−10 %). Card 02 is closer for rolls and cakes.
- A straight line cannot capture "fell, then levelled off". That is exactly B5's reason.

### 8. Seasonal bread design (note, same in card 02)
- In seasonal bread's training rows "day before holiday" = "24 Dec + 31 Dec", so they cannot be separated; adds noise to the 56-row score.

## Part 2: Does it help the project?

### 9. Rule applied as written (note)
- The notebook prints "groups more than 1 point worse than card 02: ['Seasonal bread'] … REJECTED"; card, log and notebook agree. The goalposts did not move inside the experiment.

### 10. The adoption reverses the same day's reasoning (blocking for "best card")
- The rejection entry in DECISIONS lists "adopt anyway because the seasonal bread gap is within chance (no: the rule was fixed before running)". The adoption entry adopts with exactly that argument; no new evidence came in between.
- It is honestly recorded (calls itself an override, keeps the rule, lists the bread risk), but it is one person's decision on an unmerged branch, after three attempts on the same validation year (05 → 09 → 10). "Within chance" cuts both ways: the same argument could have adopted cards 04 or 08.
- *Fix:* the team decides in the call; card 02 stays the reference until then. Two honest routes: (a) a **general** policy for small groups (e.g. judge seasonal bread by MAE or bootstrap range), applied to all cards and labelled as decided after seeing results; or (b) a new card with its rule fixed in advance (e.g. trend only for rolls, cakes, maybe croissants; card 02 for bread and seasonal bread), labelled "not a fresh test on this validation year".

### 11. The adoption reverses team decision B5 without saying so (blocking for the memo)
- DECISIONS 2026-11-17, B5: "no trend over the years … A straight-line trend would continue the 2013–2017 decline although 2017/18 rose again" (Team HASH). Cards 09 and 10 and the adoption entry do not mention B5.
- *Fix:* name B5 in the adoption entry and in cards 09/10; the team must confirm the reversal.

### 12. "Sales are falling" claims more than the data shows (note)
- We forecast turnover, not pieces; block 2 and FINDINGS say price changes may hide inside the year effect.
- *Fix:* write "daily turnover was about 4–7 % lower per year (bread, rolls, croissants, cakes) in 2013–2017; we cannot tell whether fewer pieces were sold or prices changed". "The decline seems to have stopped in 2017/18" is a one-year observation.

### 13. Limits and the manager's format (note)
- Add the Kaggle-year limit (item 7) and the Kiel Week result to the notebook's Result section; name croissants next to bread.
- Block 3 asks for a daily table with a range ("between X and Y"); card 10, like earlier cards, gives single numbers. Before the memo, add a simple range (e.g. from validation errors per group).
- Status files are out of date: canvas block 9 has no cards 05/09/10; the log says "the Kaggle upload file was not made", which is no longer true.

## Recommendation

- **Finding: accept.** The turnover level shifts between years; taking it into account clearly improves rolls (+5.0) and cakes (+3.0), probably croissants. The number is correct and the rule was applied as written.
- **Forecast: rejected**, as the rule says. On validity and question grounds the override is weakly supported: the rejection hinges on a definition detail, the variant was chosen with knowledge of the validation year, it reverses B5, and it forecasts too little bread **and croissants**, growing over the year and likely 15–20 % too low in the Kaggle year.
- **Card 10 as "best card" in the decision memo: not fit as things stand.** The memo may use the accepted finding, not card 10's forecast. If the team still wants it, decide it in the call, record the B5 reversal and label it as decided after seeing results, and warn about bread and croissants. The more defensible way forward is a new card with its rule fixed in advance (trend only where it helps).
- Before any adoption: add the croissant bias to the record, add a test-year refit check, present the gain as about 1.2–1.7 points.

The verdict is the team's (Huie first, then the decision call).

# Review of card 07, lever 1 (Huie): neural network

Review done with `/review-results` on 2027-01-01 (data-checks, leakage and audience rules). **Not independent:** both axes were run one after the other by the same agent that built the card, in the same session, so someone from the team should go through it again (or run `/review-results` in a fresh session). All numbers below were recomputed with code from the saved files; they reproduce the notebook.

**What we looked at:** the card (`issues/07-neural-network.md`), the notebook `card07-nn-inputs.ipynb` and its outputs, `card07_nn.py`, `checks/test_card07_nn.py`, the outputs of cards 01, 02 and 10, CANVAS (blocks 2, 3, 4, 6, 9), DECISIONS (2027-01-01 entries) and the log.

**In short:** the number is correct (19.00 %, right rows, no leakage) and the network is clearly worse than card 10, not by chance. The rule was fixed before running and applied as written: **forecast rejected**. The review found one weakness the notebook does not show: on **24 and 31 December**, which fell on a Sunday in the validation year and fall on a Monday in the Kaggle year (combinations never seen in training), the network's forecasts are far off and the seeds disagree wildly. This matters for the Kaggle file. **Recommendation: finding accept, forecast rejected (as the rule says); do not upload the Kaggle file as it is.**

---

## Part 1: Can we trust the number?

### 1. Checks: all 15 card 07 checks green (note)
- Independent sources: the prepared table (rows, turnover, scaling statistics recomputed from the fit rows), card 01's ids, the rules in the card (budget, seeds, dates, input names), MAPE recomputed from the saved forecasts. None just repeats the notebook's own calculation.
- The full suite has 13 failures, all Kaggle-file checks of *other* cards whose local `*_kaggle.csv` files are not on this machine. Not about card 07.
- **Gaps:** (a) the input check compares input *names*, not values; the trend held at 2016-07-31 on the holdout rows is only asserted inside the code. (b) No check retrains a run to confirm that the same seed gives the same result (it would cost budget). *Fix (optional):* a check that rebuilds the inputs of a few rows from the prepared table and compares values.

### 2. Leakage: none found (note)
- All inputs come from the calendar (plus the trend, D13); observed weather only in the rejected weather setting, labelled a best case.
- Target scaling comes from the fit rows of each step (checked). BatchNormalization learns its statistics during training only.
- Early stopping used the holdout year, never the validation year; the lever-1 choice used the holdout year only.
- **Disclosure:** the run log `card07_runs.csv` stores the validation MAPE of every run. During Step 5, one line of it (weather, seed 2: 18.98 %) was shown by a file comparison *after* the lever-1 rule had printed its choice. It did not influence anything, but the validation year was not perfectly unseen.

### 3. Evaluation data: OK
- Same 1,841 ids as card 01 (2017-08-01 to 2018-07-31), for every seed; card 10, card 02 and card 01 compared on the same rows.

### 4. Uncertainty: the network is clearly worse than card 10 (note)
- All three seeds are worse than card 10: 18.90 / 18.38 / 19.72 % vs 17.93 %.
- Week-block resampling (2,000, seed 0), mean of the 3 seeds' errors vs card 10: **1.08 points worse, 95 % range 0.27 to 2.19; worse in 99.9 % of resampled years.**
- **Averaging the 3 seeds' forecasts** (as the Kaggle file does) gives **18.24 %**, better than any single seed, but still 0.31 points worse than card 10. The card's rule uses the mean of the seeds' MAPEs (19.00 %), which is what was applied.

### 5. Segments: 24/31 December breaks the network (blocking for the Kaggle file, not for the verdict)
| segment | rows | network (mean of seeds) | card 10 |
|---|---|---|---|
| 24/31 Dec | 11 | **122.7 %** | 40.0 % |
| Kiel Week | 45 | 22.1 % | 20.4 % |
| weekends | 536 | 21.7 % | 19.5 % |
- **24 and 31 Dec 2017 were Sundays.** In the training years these days fell on Saturday, Thursday, Tuesday and Wednesday, never on a Sunday. The network combines "Sunday" and "31 December" in a way it never saw, and each seed does it differently: cakes on 31 Dec 880 / 485 / **5,676** (actual 1,432); bread 402 / 127 / 886 (actual 163). Card 10 adds the effects on the log scale and stays close (cakes 1,782, bread 127).
- These 11 rows explain about 0.5 of the 1.07-point gap; without them the network is still about 0.6 points worse.
- **Kaggle year:** 24 and 31 Dec 2018 are **Mondays**, again never seen. On 31 Dec 2018 the seeds disagree by a factor of 5 to 12 (rolls 4,134 / 647 / 7,984, card 10: 460; cakes 3,496 / 2,664 / 15,741, card 10: 1,374). On other test days the seeds differ by a median factor of 1.14. The averaged upload file keeps these values. *Fix:* do not upload `card07_submission_kaggle.csv` as it is; if a score is wanted as a check, say in the log that 31 Dec is broken.
- Other groups: worse than card 10 by 0.9 to 1.6 points; seasonal bread better (49.06 vs 50.65 %) but its seed spread is 7.52 points, so chance.
- Bias: the network is less too low than card 10 (all 0.98 vs 0.93, bread 0.90 vs 0.86).

---

## Part 2: Does it serve the project?

### 6. Question (note)
- It answers the modelling part of the main question (block 2: turnover per group for tomorrow) and the card's own hypothesis ("captures interactions the linear model misses"): **not confirmed.** Worse, the flexible interactions hurt on rare day combinations (24/31 Dec on a new weekday).

### 7. Decision rule applied as written (OK)
- Rule, budget, split, lever-1 rule and the training details (batch 32, patience 20, seeds 0–2) were committed in card 07 (commit `dc71cda`) before the first training. The only change after running was a counting error in the card text ("30 inputs" → 31), not a change of inputs.
- Lever-1 rule: weather 0.29 points better on the holdout year, needed more than 4.66: not kept. Final rule: not 1 point better, not better than the spread: rejected.

### 8. Claims (note)
- "Possible reasons (not tested)" is labelled as such. Good.
- **Softer wording needed:** the notebook says the weather gain is "probably real" because weather was better with each seed. But the weather setting has 4 more inputs, so the same seed does not give the same start weights; the comparison is not truly paired. *Fix:* "weather was better in all three runs, but by less than the seeds differ; we cannot say whether the gain is real."

### 9. Limits (note)
- Stated: observed weather is a best case; bread is still 10 % too low; the validation result is one year.
- **Missing:** the network is unreliable on day combinations that did not occur in training (24/31 Dec on a new weekday), and the seed spread is large (holdout 4.66 points). *Fix:* add both to the notebook's Result and to the hand-over for lever 2; embeddings (session 8) or fewer free interactions may help.

### 10. Audience (OK)
- Each result section ends with "in simple words" for the operations manager. The answer for the bakery is clear: card 10 stays the forecast to use.

---

## Recommendation
- **Forecast: rejected** (by the card's rule, confirmed: worse in 99.9 % of resampled years).
- **Finding: accept**, with the 24/31 Dec weakness and the softer weather wording added.
- **Kaggle file: do not upload as it is** (31 Dec 2018 is broken).
- **For lever 2:** start from the first network, but know that the stopping epoch depends strongly on the seed (10 to 59) and that rare calendar days are where the network fails.

The verdict is the team's. Record it in `DECISIONS.md` and the log.

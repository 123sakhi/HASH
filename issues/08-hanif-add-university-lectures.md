# Card 08 (Hanif): Add university lecture periods (D11)

*Labels: experiment, ready-for-agent. Owner: Hanif (Week 6, one card each).*

## Hypothesis
Bread, rolls and croissants sell about 10 % less on CAU lecture days than in lecture-free weeks at the same time of year (Hanif, Week 4). This is statistically significant for all three (p ≤ 0.007; `0_DataPreparation/hanif-university-lectures-effects.csv`). Adding `uni_lectures` to the linear model improves validation MAPE.

## Change
Card 02 (the best linear card so far) + `uni_lectures`, nothing else. Notebook `3_Model/hanif-university-lectures.ipynb`; Kaggle file `3_Model/card08_hanif_submission_kaggle.csv` (made locally, not committed, D12).

## Decision rule
Compared with card 02 on the same validation rows, overall and per product group, and reported next to card 01. Adopt if MAPE is at least 0.5 points lower than card 02 and no group is more than 1 point worse. If the gain is smaller but consistent for rolls and croissants, discuss with the team before dropping it.

## Checks
The same checks as card 02 in `checks/test_linear_cards.py`. `checks/test_university_lectures.py` stays green.

**Before running:** confirm the semester dates marked `low` (and the assumed WS 2017/18 start and Christmas breaks) in `0_DataPreparation/hanif-university-lecture-dates.csv`. *This precondition was dropped by mistake when the card was rewritten on 2026-12-08 and the run went ahead with estimated dates. It is restored here, and the result of that run is provisional (see the review).*

## Blocked by
02

## Status (2026-12-08)
Run once with partly estimated dates: forecast **rejected** (0.23 points < 0.5), review **drop for now** (`3_Model/card08_hanif_review_report.md`). Re-open only with confirmed CAU dates, on top of school holidays (card 04), with a rule agreed in advance (e.g. better in at least 9 of 12 months), ideally on a second validation year.

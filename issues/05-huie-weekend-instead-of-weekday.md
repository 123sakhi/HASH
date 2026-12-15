# Card 05 (Huie): Weekend flag instead of weekday (D9)

*Labels: experiment, ready-for-agent. Owner: Huie (Week 6, one card each).*

## Hypothesis
Replacing the seven weekdays with one weekend flag saves parameters (1 column instead of 6 per product group), but it loses the difference between Saturday and Sunday and between the working days. In card 02, Sunday goes with −48 % bread but +53 % rolls and +70 % confectionery compared with Monday, so the MAPE probably gets worse, mostly for bread, rolls and confectionery.

## Change
Card 02 with `is_weekend` **in place of** the six weekday columns (Tuesday … Sunday), nothing else. `is_weekend` is 1 on Saturday and Sunday and 0 otherwise (D9, `0_DataPreparation/huie-is_weekend-feature.csv`, made in `0_DataPreparation/huie-is_weekend.ipynb`). It is known years in advance, so it is also known for the Kaggle year.
Simply *adding* `is_weekend` to card 02 would change nothing: it equals Saturday + Sunday, which card 02 already has (perfect collinearity). So the card tests the replacement.
Notebook: `3_Model/huie-weekend.ipynb`. Output files `3_Model/card05_huie_*`. Kaggle file: `3_Model/card05_huie_submission_kaggle.csv` (only local, not committed, D12).

## Decision rule
Fixed before running. Compare with card 02 (the best linear card so far, 19.60 %) on the same validation rows (card 01's rows), overall and per product group, and also show card 01. **Replace** weekday by `is_weekend` only if the overall MAPE is not worse than card 02 (card 05 ≤ card 02) and no product group is more than 1 point worse. Otherwise keep `weekday` (card 02 stays).

## Checks
Same checks as card 02 in `checks/test_linear_cards.py` (card `card05_huie`, design with `is_weekend` instead of weekday). `checks/test_is_weekend.py` stays green, and joining the feature must not change the number of rows.

## Blocked by
02

## Status (2026-12-15)
Done once. Forecast **rejected**: 20.51 % vs 19.60 % for card 02, 0.90 points worse (95 % range 0.52 to 1.32 worse), bread 5.13 points worse. Finding: **accept** (draft), a clear negative result: Saturday and Sunday need their own weekday, mostly for bread. See `experiments/LOG.md` and the Result section of `3_Model/huie-weekend.ipynb`.

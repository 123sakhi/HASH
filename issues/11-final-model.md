# Card 11: The team's final model

*Labels: experiment, ready-for-agent*

## Decided by
Team HASH in the decision call, 2026-12-21. The first list was weekday, month, weather, school holiday and trend. The team agreed to add back the events (holidays, 24/31 Dec, Kiel Week), to use the frozen trend of card 10 rather than the full trend of card 09, and to keep weather and school holiday as a deliberate choice, although both failed their own cards' rules.

## Change
Card 02 (weekday, month, public holiday, day before holiday, 24 Dec, 31 Dec, Kiel Week) + observed weather (card 03) + school holiday (card 04) + trend held at the last training day (card 10).

## Not a fresh test
The variables were chosen after the validation results of cards 03, 04 and 10 were known, and after a quick run of this combination (17.64 %). The validation score is therefore a little optimistic. Kaggle's hidden year is the real test.

## What to report (no decision rule)
MAPE overall and per product group against card 10, card 02 and card 01. Special days (Kiel Week, 24/31 Dec). Bias per group and the share of days with too little bread, rolls and croissants, because card 10 forecasts bread about 14 % too low.

## Checks
The linear-card checks in `checks/test_linear_cards.py` (same validation rows as card 01, independent refit on training rows only, metrics, coefficients, Kaggle file), with the trend frozen at the last training day.

## Blocked by
02, 03, 04, 10

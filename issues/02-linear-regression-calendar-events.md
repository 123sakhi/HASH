# Card 02: Linear regression with calendar, holidays and Kiel Week (no weather)

*Labels: experiment, ready-for-agent*

## Hypothesis
A regression per product group on log(turnover) with weekday, month, public holidays, day before a holiday, 24/31 Dec and Kiel Week beats card 01, especially on special days.

## Change
Model: average table → linear regression per group (B2, B3), features as B4 **without** weather.

## Decision rule
Adopt if validation MAPE is at least 0.5 points lower than card 01, or the special-day segments (Kiel Week, 24/31 Dec) improve and no group gets more than 1 point worse.

## Checks
All card 01 checks for the new prediction files; coefficients exist for every feature in every group.

## Blocked by
01

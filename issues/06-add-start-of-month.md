# Card 06: Add start of month (D10)

*Labels: experiment, ready-for-agent*

## Hypothesis
No gain expected: the feature analysis found no clear start-of-month effect (−1 % to +2 %).

## Change
Current best + `start_of_month`.

## Decision rule
Drop unless MAPE is at least 0.5 points lower than the current best.

## Checks
Card 01 checks; `checks/test_start_of_month.py` stays green.

## Blocked by
04

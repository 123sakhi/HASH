# Card 05: Weekend flag instead of weekday (D9)

*Labels: experiment, ready-for-agent*

## Hypothesis
Replacing seven weekdays with one weekend flag saves parameters but loses the Saturday/Sunday split for bread and confectionery, so MAPE gets worse for those groups.

## Change
Current best with `is_weekend` in place of `weekday`.

## Decision rule
Replace only if overall MAPE is not worse and no group is more than 1 point worse. Otherwise keep `weekday`.

## Checks
Card 01 checks; `checks/test_is_weekend.py` stays green.

## Blocked by
04

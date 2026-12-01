# Card 04: Add school holidays (D8)

*Labels: experiment, ready-for-agent*

## Hypothesis
School holidays raise rolls and croissants beyond what the month already explains (Saikiran: +27 % / +28 % within month and weekday).

## Change
Current best + `school_holiday`.

## Decision rule
Adopt if MAPE is at least 0.5 points lower than the current best and no group is more than 1 point worse.

## Checks
Card 01 checks; `checks/test_school_holidays.py` stays green; feature joined without changing the row count.

## Blocked by
02 (03 if weather is kept)

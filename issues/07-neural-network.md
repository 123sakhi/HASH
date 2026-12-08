# Card 07: Neural network (Week 8)

*Labels: experiment*

## Hypothesis
A small neural network on the adopted feature set captures interactions (e.g. weekday × season per group) that the linear model misses.

## Change
Model: linear regression → neural network, same features as the current best. Training protocol (seeds, early stopping on validation, compute budget) to be agreed in Week 8.

## Decision rule
Adopt if MAPE is at least 1 point lower than the current best and no group is more than 2 points worse, over at least 3 seeds.

## Checks
Card 01 checks; results stable across seeds.

## Blocked by
02 to 08 (best linear card)

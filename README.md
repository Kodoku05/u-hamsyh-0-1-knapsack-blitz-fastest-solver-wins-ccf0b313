# u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313
[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Kodoku05/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Kodoku05/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for the make.fun competition where the fastest CPU wins.

Run `python3 main.py`. It reads the single `/input/<id>.in` batch and writes
`/output/<id>.out`. Local runs can set `KNAPSACK_INPUT_DIR` and
`KNAPSACK_OUTPUT_DIR`; with no input file it uses stdin and stdout.

Each case uses an all-fit shortcut, meet-in-the-middle for up to 30 usable
items, or list-comprehension DP by weight or value, choosing the smaller
dimension. Zero-value and overweight items are discarded. Large item lists
use safe equal-weight multiplicity pruning, retaining the best values up to
the number that can fit. Meet-in-the-middle prunes dominated subset states.
Individual item dominance is deliberately not used: both items can be part
of the same optimal 0/1 set.

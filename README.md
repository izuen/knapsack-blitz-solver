# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun competition](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/izuen/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/izuen/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A make.fun entry for the **0/1 Knapsack Blitz: Fastest Solver Wins** bounty.

- `main.py` — an exact 0/1 knapsack solver in Python 3.13, standard library
  only. It reads the batch of cases from `/input/<id>.in` and writes one
  maximum value per case to `/output/<id>.out`.

Per case it picks the cheapest exact method the case's bound allows:
DP over capacities, DP over values, meet-in-the-middle (n ≤ 34), or the
plain sum when every usable item fits — with a Pareto-frontier fallback.
The DP loops use C-speed `map(max, ...)` / `map(min, ...)` updates.

## License

MIT. See [LICENSE](LICENSE).

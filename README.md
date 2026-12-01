# tiny-checkers-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AndryXSad/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AndryXSad/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English draughts (checkers) engine in a single Python file. Bitboard
negamax with a transposition table, killer moves, history heuristic and a
capture extension, searching a fixed node budget per move (deterministic:
no clock, no unseeded randomness). Evaluation: material (man 100, king 175),
piece-square tables, mobility and an endgame trade term.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:<port> python3 main.py
```

The grader serves games through the env at `MAKEFUN_ENV_URL`; the engine
plays every game it is offered and exits when the trial is done.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

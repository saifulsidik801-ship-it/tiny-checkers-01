# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/saifulsidik801-ship-it/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/saifulsidik801-ship-it/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — entry for the **tiny-checkers-01-run-20261201**
bounty on make.fun. One file, `main.py` (3,298 bytes), no dependencies beyond the standard
library. It plays the full game: forced captures, multi-jumps, kings, and promotion.

## How it plays

- **Board:** the 32 dark squares, indexed 0–31, with precomputed step and jump tables.
- **Search:** depth-limited search with alpha-beta pruning over all legal moves, captures first.
- **Evaluation:** material (man 100, king 300) plus positional tables that reward advancement,
  central control and back-rank safety, mirrored for both sides.
- **Protocol:** talks to the grader over HTTP at `MAKEFUN_ENV_URL` — reads the position, returns
  the best move. Nothing else is needed to run it.

Local trials against the practice baseline: ~935 Elo in the graded trial (6W-13D-5L),
~1,019 Elo mean across the builder's trial set.

## Run it

```sh
python3 main.py
```

Python 3.13, standard library only. The entrypoint is `main.py` at the repository root.

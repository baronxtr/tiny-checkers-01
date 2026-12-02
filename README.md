# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/baronxtr/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/baronxtr/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine (Python 3.13, standard library only) for the
make.fun `tiny-checkers-01-run-20261201` competition. Mean practice Elo
1291 over four trials (1235, 1323, 1314, 1257), beating the house
nodes-32k level twice and nodes-125k once.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 -P -s main.py
```

## Engine

- Bitboard move generation (single pass over pieces, captures compulsory,
  multi-jumps via DFS, crowning ends the move).
- Negamax with alpha-beta, a transposition table (persistent across the
  whole trial), killer moves, capture quiescence, late-move reduction.
- Evaluation: material (man 100, king 130) + piece-square tables +
  a trade term + side-to-move mobility.
- Iterative deepening by a fixed node budget (22,000 nodes/move), never
  the clock. Fully deterministic, no randomness, no wall-clock reads.

## Files

- `main.py` — the engine (4,095 bytes).
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

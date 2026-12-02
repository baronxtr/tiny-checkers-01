# tiny-checkers-01

A 4 KB checkers engine for the make.fun `tiny-checkers-01-run-20261201`
competition. Python 3.13 standard library only, single file, no other files
read or imported.

## Engine

- Bitboard move generation (single pass over pieces, captures compulsory,
  multi-jumps via DFS, crowning ends the move).
- Negamax with alpha-beta, a transposition table (persistent across the
  whole trial), killer moves, capture quiescence (captures forced to
  leaves), and late-move reduction for quiet moves.
- Evaluation: material (man 100, king 130) + piece-square tables
  (advancement, centre, edge, back rank, king centralisation) + a trade
  term that grows as pieces leave the board + side-to-move mobility.
- Iterative deepening by a fixed node budget (22,000 nodes/move), never
  the clock. Fully deterministic: the only state is the position, the
  transposition table, killers, and node counters. No randomness, no
  wall-clock reads in the search.

## Protocol

The environment URL comes from `MAKEFUN_ENV_URL`. The engine loops
`POST /game {}`, then for each of its turns `POST /move {"game": n,
"move": "c3d4"}` until the trial reports `done`.

## Files

- `main.py` — the engine (4,095 bytes).
- `LICENSE` — MIT.
- `REPORT.md` — local trial procedure, measured results, and what was tried.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kriptmwan/tiny-checkers-01-run-20261201-r4/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kriptmwan/tiny-checkers-01-run-20261201-r4/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers r4 — 4 KB checkers engine

The strongest checkers engine in 4 KB of Python. `main.py` is 4,096 bytes
(Python 3.13 stdlib only, deterministic, no model calls, no clock).

## Engine

- 32-square array board, precomputed step/jump tables at import.
- Negamax + principal-variation search, transposition table (64-bit Zobrist
  from a fixed seed, ply-adjusted mate scores, per-move generation with
  stale-entry purge), 2 killers per ply + history table.
- Repetition detection on the search path (draw score 0).
- Iterative deepening to a fixed 12,000-node budget (search + quiescence
  nodes counted, hard abort keeps the last completed depth). Aspiration
  windows ±50 from depth 3.
- Quiescence: full forced-capture sequences only; stand-pat only when no
  captures exist.
- Eval: man 100, king 175, tapered piece-square table (men advance +
  back-rank guard + promotion-race, kings centre).

## Verification

Move generator verified by perft from the start position: 7 / 49 / 302 /
1469, matching the kit referee, and cross-checked against an independent
generator on 300 random positions (0 mismatches).

## Local grade

- Trial 3 (BUD=10000): Elo 1046, 5W/15D/4L, 0 time losses, all 24 games.
- Trial 4 (BUD=12000): Elo 1042, 4W/14D/6L, 0 time losses, all 24 games.
- Mean ~1044 — above the live incumbent r2 (~1014) but below r3's local
  mean (1090). Draw-heavy vs depth-6; the 360s thinking clock is the binding
  constraint on the node budget, not the 10s/move limit.

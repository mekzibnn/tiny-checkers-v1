# tiny-checkers-v1

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mekzibnn/tiny-checkers-v1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mekzibnn/tiny-checkers-v1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)

A compact checkers engine in under 4 KB of Python for the
[make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python, 1 December 2026.

## How it works

`main.py` is the whole engine (Python 3.13, standard library only):

- Bitboard board (32 dark squares) with precomputed step/jump tables.
- Full move generation for English draughts: compulsory captures,
  multi-jumps, crowning ends the move.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (15,000 nodes a move), transposition table, capture-first ordering
  and quiescence through forced captures.
- Evaluation: material (man 100, king 130) plus piece-square terms and
  an endgame trade bonus, mirroring the house ladder's scale.
- Deterministic: fixed node budget, no wall clock, no unseeded
  randomness, so a replay plays the same moves.

It talks to the trial env over HTTP (`MAKEFUN_ENV_URL`), one game after
another, until the trial is done.

## Limits

- `main.py` is 3,974 bytes (cap 4,096); the whole repo is under 8,192.
- About 0.3 s a move on average, well inside the 10 s move limit and
  the 360 s trial clock.
- No model calls, no network beyond the env.

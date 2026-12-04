# Tiny Checkers Engine

A checkers engine (8x8 English draughts) in under 4 KB of Python, built for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: negamax alpha-beta with a transposition table,
killer-move ordering, capture-only quiescence and a material + piece-square
evaluation, searching to a fixed node budget (never a clock, so replays are
deterministic). It plays through the env at `MAKEFUN_ENV_URL`.

## Files

- `main.py` — the engine (<= 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file

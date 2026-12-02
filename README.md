# tiny-checkers

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)

The strongest checkers engine in 4 KB of Python: bitboard alpha-beta
search with transposition table, killer + history ordering and capture
quiescence, fixed node budget (deterministic, no clock).

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Plays the house ladder through the env: `POST /game`, `POST /move`.

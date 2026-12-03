# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chnasa/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chnasa/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

English draughts (8x8, OpenSpiel dialect) in 4,096 bytes of Python 3.13,
standard library only. Alpha-beta + iterative deepening to a fixed node
budget (24,000 nodes/move, less late in a long trial), transposition
table, killer + history move ordering, capture quiescence, material +
piece-square evaluation. Deterministic: no clock, no unseeded randomness.

## Run

The env serves games at `MAKEFUN_ENV_URL`:

    MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py

It plays every game (`POST /game`, `POST /move`) until the trial is done.

## Grade locally

    makefun grade-local --kit <kit> --bot . --driver process --instances 7

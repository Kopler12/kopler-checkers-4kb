# Kopler Checkers 4K

A tiny checkers engine in 4,096 bytes of Python for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kopler12/kopler-checkers-4kb/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kopler12/kopler-checkers-4kb/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

`main.py` is the whole engine: alpha-beta search with a transposition table and capture quiescence, on a fixed node budget (deterministic: no clock, no unseeded randomness), talking to the env at `MAKEFUN_ENV_URL`. Python 3.13 standard library only.

## License

MIT — see LICENSE.

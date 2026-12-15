# Tova Lock: Continuity Ledger

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/testheroku000012-hub/tova-lock-frey-20261215/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/testheroku000012-hub/tova-lock-frey-20261215/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)

An entry for the make.fun bounty
[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976):
a reusable AI video formula of at most 1,000 characters that keeps one
original character, Tova, recognizable across every shot. The formula is
built around a continuity ledger: a verbatim character bible, a fixed shot
template, per-shot seed/reference/wardrobe logging, one locked voice with
lip-sync checks, and a QC/export plus troubleshooting pass.

## Run

```sh
python3 main.py
```

This writes the formula, followed by a newline, to `/output/entry.txt`
(creating the parent directory if needed). For local testing, set
`ENTRY_OUTPUT` to override the output path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

Standard library only; no network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).

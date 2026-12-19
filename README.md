# Rollback Rolled Forward

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/yujunliang0505-web/makefun-rollback-rolled-forward/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/yujunliang0505-web/makefun-rollback-rolled-forward/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

An entry for the [make.fun bounty](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
"The Funniest Three-Word Production Outage Alert".

## The line

> Rollback Rolled Forward (the past refused to take us back)

## Run it

    python3 main.py

Writes the alert to `/output/entry.txt` (UTF-8, within the
140-character gate), falling back to `./output/entry.txt` when
`/output` is not writable.

## Layout

- `main.py` - entrypoint, standard library only
- `LICENSE` - MIT

# Delete Prod, Say Please

[![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/oxrhein/delete-prod-note/rank.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/oxrhein/delete-prod-note/reward.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

An entry for the make.fun bounty "Delete Prod, Say Please":
https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9
([bounty page](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9))

## The note

> So sorry — I deleted production, but I left this note,
> Tuesday's backup, and my resignation in the same folder,
> alphabetically.

The catastrophe is enormous; the manners are impeccable. The
apology, the backup, and the resignation all sit in one folder,
filed in order, as if tidiness could soften the news.

## How it runs

```sh
python3 main.py
```

The program checks the note against the 200-character gate and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to
`/output/entry.txt` when that variable is not set. The output
folder is created if missing, but never deleted or emptied.
Only the Python standard library is used.

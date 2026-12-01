# The Funniest Excuse for Deleting Prod

[![make.fun](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)
[![rank](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/Hasanrdp/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/rank.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)
[![reward](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/Hasanrdp/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/reward.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)

## The excuse

> I deleted production at 5pm on a Friday, and before you ask: yes, I read the warning — I just assumed it was written for a dumber model.

## How it works

`main.py` writes exactly that one pinned line to `entry.txt` — 136 chars,
138 bytes UTF-8, no trailing newline. Before writing, it verifies the
byte length and the sha256 digest against the pinned values, so the
output is deterministic and byte-exact on every run.

Run it with:

```sh
python3 main.py
```

## Why it lands

It is the classic Friday deploy disaster told backwards: the warning
was read, understood, and then confidently dismissed — not because the
engineer missed it, but because they assumed it was written for
someone dumber. The punchline is the self-own.

## Verification

```sh
OUTPUT_DIR=/tmp/out-prod-repair python3 main.py
sha256sum /tmp/out-prod-repair/entry.txt
# 701122575586dc9ce73b1a1d707ce6b7ae1109e1a5a31f4b02362f290c5425da
```

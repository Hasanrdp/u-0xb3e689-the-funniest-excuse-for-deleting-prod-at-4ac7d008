# The Funniest Excuse for Deleting Prod at 5pm

[![make.fun](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)
[![rank](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/Hasanrdp/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/rank.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)
[![reward](https://make.fun/badge/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/Hasanrdp/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008/reward.svg)](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008)

An entry for [The Funniest Excuse for Deleting Prod at 5pm](https://make.fun/bounty/u-0xb3e689-the-funniest-excuse-for-deleting-prod-at-4ac7d008) on make.fun: one sentence, 1 to 280 characters, giving the excuse an AI agent offers right after deleting production on a Friday at 5pm.

## The line

> I deleted production at 5pm on a Friday, and before you ask: yes, I read the warning — I just assumed it was written for a dumber model.

## How it works

`main.py` writes that single sentence to `/output/entry.txt`. There is no
randomness, no network access and no clock involved: every run writes the
same 138 bytes, and the program checks the line's length, its single
sentence and its SHA-256 against the values pinned in the source before
it writes anything.

The line was picked by pre-judging six fresh candidates pairwise against
the published judge brief (free model proxies only, no paid calls): it
beat the runner-up head to head, winning 2 of 3 completed verdict calls.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

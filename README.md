# Pager Resurrected Greg

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/dankurniaone/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/dankurniaone/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty [The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318).

`main.py` writes one line to `entry.txt`: a three-word outage alert with a short parenthetical reason. It checks the word count, the length, and the single parenthetical before writing, so a bad edit fails loudly instead of shipping a broken alert. Greg had a quiet retirement until the pager found him.

Run it with:

```sh
python3 main.py
```

That writes to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else, which is handy for a quick local check.

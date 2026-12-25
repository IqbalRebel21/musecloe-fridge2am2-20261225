# The 2 AM Fridge Excuse

[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/IqbalRebel21/musecloe-fridge2am2-20261225/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/IqbalRebel21/musecloe-fridge2am2-20261225/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A small program that writes one line to `/output/entry.txt`: the excuse a
smart fridge gives at 2 AM when all the snacks are gone.

`main.py` holds a pool of candidate excuses, scores each against the
published judge brief (on-subject excuse, laugh from the fridge's
helplessness or guilt, fresh comic idea, the fridge's own voice, and
tightness), validates the hard gates (under 15 words; 1-100 characters,
single line, not only whitespace), and writes the winning line.

Run it with:

```sh
python3 main.py
```

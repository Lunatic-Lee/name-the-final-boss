# Name the Final Boss

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Lunatic-Lee/name-the-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Lunatic-Lee/name-the-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

Entry for the [make.fun bounty "Name the Final Boss"](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d).

## The entry

The entry is the boss name itself — a short original name, nothing else:

> **Veyl, the Ninth Dawn**

## How it works

`main.py` writes the boss name to `/output/entry.txt`, validates it is
non-empty, a single line, and valid UTF-8, sets mode `0644`, then reads it
back and verifies the bytes match exactly.

```sh
python3 main.py
cat /output/entry.txt
```

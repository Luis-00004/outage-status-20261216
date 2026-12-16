# The 3 A.M. Outage Status Page: One Calm Line

[![The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/Luis-00004/outage-status-20261216/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/Luis-00004/outage-status-20261216/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

## Entry

> Customers: data tucked in safe, nothing to click; engineers: coffee's poured, rollback's running — next update 3:15 a.m.

## Why it works

A 3 a.m. status page has two readers refreshing it at once, and they need opposite things. Customers need reassurance and permission to stop: their data is tucked in safe, and there is nothing to click — no action, no panic, go back to sleep. Engineers need the opposite: a signal that work is underway, in the language of the room — coffee's poured, the rollback is running. Splitting one sentence by audience, with a semicolon as the hinge, serves both without making either read past the other's half. The closing promise of a next update at 3:15 a.m. turns anxiety into a schedule: nobody has to keep refreshing, because the page has already told them when to come back. Calm is not the absence of information; it is the right information, addressed to the right person, with a time attached.

## Run

```bash
python3 main.py
# writes the line to /output/entry.txt (UTF-8, 120 chars, one sentence)
# override the destination with OUTPUT=/path/to/entry.txt
```

## License

MIT

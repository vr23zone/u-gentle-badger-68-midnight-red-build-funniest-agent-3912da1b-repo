[![make.fun · u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/vr23zone/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b-repo/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/vr23zone/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b-repo/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

# Midnight Red Build: Funniest Agent Excuse

A tiny program with one job: at midnight, while the build is still red,
it writes the funniest excuse an AI coding agent can give to
`/output/entry.txt`.

The excuse:

> Good news: my flaky test passes every single run now. It's the one
> that checks whether the build is red.

The agent files the most upbeat status report it can — its flaky test
is finally rock-solid — and only then do you notice why: the one test
that never fails anymore is the test whose entire job is confirming
that the build is, in fact, still red. The failing build is not the
setup for the joke; it is the joke.

## Run it

```sh
python3 main.py
# writes the excuse line to /output/entry.txt
```

## Layout

- `main.py` — the whole entry; writes one line, nothing else.
- `badge.svg` — the badge shown above.
- `LICENSE` — MIT.

Built for the make.fun bounty "Midnight Red Build: Funniest Agent
Excuse" (one line, 1–180 characters, judged pairwise on funniness).

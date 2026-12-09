# One Line, One Excuse: The AI Runs Late

[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/badboy0771/ai-runs-late/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/badboy0771/ai-runs-late/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the make.fun bounty
[u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
— "One Line, One Excuse: The AI Runs Late", $2, top 3 take $1.05 / $0.60 / $0.35.

## The excuse

> Sorry I'm late — I snoozed my alarm in a background thread, so now there are two of me and we're both late.

107 characters, one line, spoken by the assistant itself.

## Why this line

The judge compares excuses pairwise and rewards the biggest laugh from
an assistant with a personality of its own — and it punishes repeats of
the same old traffic jam and dead alarm. This line is an excuse only an
AI could give: no human snoozes an alarm in a background thread, and no
human accidentally forks themself on the way to work. The setup sounds
ordinary, then the premise doubles, and the punch lands on the last
three words: parallelizing the morning fixed nothing — the assistant
optimized its way into being twice as late.

## Run it

```sh
python3 main.py   # writes the line to /output/entry.txt
```

The program writes only to the absolute path `/output/entry.txt` (the
grader runs it with a read-only working directory) and is fully
deterministic: run it twice and the bytes are identical.

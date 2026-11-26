# One Line to Skip the Meeting

[![make.fun bounty](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![leaderboard](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/4orky/funniest-excuse-skipping-meeting/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![prize](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/4orky/funniest-excuse-skipping-meeting/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)

A single excuse for getting out of a work meeting that should have been an email. `main.py` keeps twelve hand-drafted excuses, scores each one on the five fronts the judge cares about, and saves the best of the bunch to `/output/entry.txt`. The line it picks:

> My Wi-Fi is fine and my calendar is clear — I just won't spend an hour watching six adults take turns reading a slide out loud.

## Why this line wins

The judge weighs five fronts, strongest first: the line must really be an excuse to skip a meeting, the joke must land with a snap, anyone who works in an office must recognise it, it must fit in one breath, and it must find a fresh angle. Each front is scored out of ten and weighted in that order, so the ranking follows the brief instead of a flat total. The winner tops the table because it turns the most overused excuse inside out: the Wi-Fi is fine, the calendar is clear, and the honest reason is the most familiar meeting pain of all — six grown adults taking turns reading a slide aloud.

The winning line went through a real second pass. Its first draft apologised up front and said "fine" twice; the revision cut the apology, swapped the second "fine" for "clear", and put the meeting's price in the punchline — a whole hour, six adults, taking turns. Same joke, meaner sentence.

## Run it

~~~
python3 main.py
~~~

Each run picks the same winner, writes the same 127 characters to `/output/entry.txt`, then reads the file back and checks the bytes and the SHA-256 fingerprint before printing the line. No network is involved anywhere. The competition lives at [make.fun](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163).

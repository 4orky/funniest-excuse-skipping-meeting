# The Funniest Excuse for Skipping a Meeting

[![make.fun bounty](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![leaderboard](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/4orky/funniest-excuse-skipping-meeting/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![prize](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/4orky/funniest-excuse-skipping-meeting/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)

One line that gets you out of a pointless work meeting or Zoom call. `main.py` grades a hand-written shortlist of twelve original excuses against the judge brief and writes the winner to `/output/entry.txt`. The winning line:

**My Wi-Fi is fine and my calendar is clear — I just won't spend an hour watching six adults take turns reading a slide out loud.**

## How the winner is picked

The brief's five axes, weighted in the order the judge weighs them — on-topic, sharp turn, true to office life, tight, fresh — each scored out of ten, so the ranking follows the brief instead of a flat sum. The winning line scores highest because it subverts the stock bad-wifi excuse instead of using it: the connection is fine, the calendar is clear, and the real reason is the most relatable meeting pain there is — six adults taking turns reading a slide out loud.

A second-draft revision tightened the winner: the first draft opened with "Sorry, I'll miss it" and repeated "fine" twice; the revision drops the apology, swaps the second "fine" for "clear", and sharpens the punchline with the meeting's cost ("spend an hour"), a sting ("six adults") and a concrete image ("take turns reading").

## Try it

```console
$ python3 main.py
```

Every run writes the same 127 characters, and the program re-reads the file and checks its bytes and SHA-256 before printing. The bounty page is at https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163

"""Pick the funniest one-line excuse for skipping a pointless meeting.

A hand-built shortlist of excuse lines is graded against the judge brief
and the strongest line is written to /output/entry.txt.

The brief's axes, in the order the judge weighs them:

* on_topic - a funny one-line excuse for skipping a pointless work
  meeting or Zoom call; anything off the subject loses outright
* laugh    - a sharp, surprising turn that earns the laugh, not a mild smile
* true     - feels true to office life, so the laugh arrives with a nod
* tight    - one tight line, no wasted words or throat-clearing
* fresh    - a fresh angle, not a stock excuse about bad wifi, a cat or
  a dentist (subverting the stock excuse is not the stock excuse)

Revision pass (second draft, applied to the winning line only): the
first draft opened with "Sorry, I'll miss it" (throat-clearing the
judge's tightness axis penalises) and repeated "fine" twice with no
added joke. The revision drops the apology, swaps the second "fine"
for "clear", and sharpens the punchline with the meeting's cost ("spend
an hour"), a sting ("six adults" instead of "six people") and a
concrete image ("take turns reading"). Same joke, tighter line.

Each line gets a mark out of ten per axis. Axes are weighted in brief
order (5, 4, 3, 2, 1), so the ranking follows the brief rather than a
flat sum. Ties break toward the shorter line, then toward the line
drafted first. The run is deterministic: the same input always writes
the same bytes to /output/entry.txt.
"""

import re
import sys
from hashlib import sha256
from pathlib import Path

OUT_PATH = Path("/output/entry.txt")
CEILING = 200
WEIGHTS = {"on_topic": 5, "laugh": 4, "true": 3, "tight": 2, "fresh": 1}
FORBIDDEN = re.compile(
    r"my (wifi|wi-fi) (is down|died|cut out|keeps dropping)"
    r"|my cat (ate|sat on|unplugged)"
    r"|dentist appointment",
    re.IGNORECASE,
)
SINGLE_LINE = re.compile(r"\A\S(?:.*\S)?\Z", re.DOTALL)

SHORTLIST = (
    {
        "line": "My Wi-Fi is fine and my calendar is clear \u2014 I just won't spend an hour watching six adults take turns reading a slide out loud.",
        "marks": {"on_topic": 10, "laugh": 9, "true": 10, "tight": 9, "fresh": 10},
    },
    {
        "line": "I can't make it \u2014 I already attended this meeting last week, when it was called something else and solved nothing either.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 10, "tight": 8, "fresh": 8},
    },
    {
        "line": "Sorry, I'll miss it \u2014 forty minutes in, someone will say 'let's take this offline,' and we never, ever do.",
        "marks": {"on_topic": 9, "laugh": 9, "true": 10, "tight": 8, "fresh": 9},
    },
    {
        "line": "Can't make it \u2014 last time I joined, my camera stayed on and my soul left the call at minute four.",
        "marks": {"on_topic": 10, "laugh": 9, "true": 9, "tight": 9, "fresh": 8},
    },
    {
        "line": "Skipping this one \u2014 the agenda is one bullet point, the invite is one hour, and the math has never once worked out.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 9, "tight": 9, "fresh": 9},
    },
    {
        "line": "I won't be there \u2014 I ran the numbers, and this call costs more in salaries than the problem it's about.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 9, "tight": 9, "fresh": 10},
    },
    {
        "line": "Sorry, I'm double-booked \u2014 with the meeting I skipped last week, which is still going.",
        "marks": {"on_topic": 10, "laugh": 9, "true": 8, "tight": 9, "fresh": 9},
    },
    {
        "line": "I won't be joining \u2014 last time, the meeting ended with an action item for me to attend the next meeting.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 9, "tight": 8, "fresh": 8},
    },
    {
        "line": "Can't attend \u2014 I checked the guest list and found the meeting's only purpose is to prove we had a meeting.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 9, "tight": 8, "fresh": 8},
    },
    {
        "line": "Skipping \u2014 I've been to this meeting three times already, under three different titles, and it still has no ending.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 9, "tight": 8, "fresh": 8},
    },
    {
        "line": "My mute button and I have agreed to spend this hour in silence, separately, and neither of us is breaking the deal.",
        "marks": {"on_topic": 9, "laugh": 7, "true": 8, "tight": 8, "fresh": 9},
    },
    {
        "line": "I can't make it \u2014 my laptop's camera died of boredom during the last one, and I refuse to attend its funeral.",
        "marks": {"on_topic": 10, "laugh": 8, "true": 8, "tight": 8, "fresh": 7},
    },
)


def weighted_total(marks):
    """Combine per-axis marks with the brief-order weights."""
    tally = 0
    for axis, weight in WEIGHTS.items():
        mark = marks[axis]
        if not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10 for axis %r: %r" % (axis, mark))
        tally += mark * weight
    return tally


def check_line(text):
    """Reject anything the gate would refuse before it is ranked."""
    if not isinstance(text, str):
        raise ValueError("candidate is not text: %r" % (text,))
    if not 1 <= len(text) <= CEILING:
        raise ValueError("candidate is %d chars, gate allows 1-%d" % (len(text), CEILING))
    if SINGLE_LINE.match(text) is None:
        raise ValueError("candidate must be one non-blank line: %r" % (text,))
    if FORBIDDEN.search(text):
        raise ValueError("candidate leans on a worn joke: %r" % (text,))
    return text


def choose(shortlist):
    """Return the strongest line: best total, then shortest, then first."""
    ranked = []
    for position, entry in enumerate(shortlist):
        text = check_line(entry["line"])
        total = weighted_total(entry["marks"])
        ranked.append((-total, len(text), position, text))
    ranked.sort()
    return ranked[0][3]


def emit(text):
    """Write the line, then prove the file holds exactly those bytes."""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    blob = OUT_PATH.read_bytes()
    if blob != text.encode("utf-8"):
        raise SystemExit("entry.txt bytes drifted from the chosen line")
    digest = sha256(blob).hexdigest()
    if digest != sha256(text.encode("utf-8")).hexdigest():
        raise SystemExit("entry.txt digest does not match the chosen line")
    sys.stdout.write(text + "\n")
    sys.stdout.write("sha256: %s (%d chars)\n" % (digest, len(text)))
    return 0


def run():
    return emit(choose(SHORTLIST))


raise SystemExit(run())

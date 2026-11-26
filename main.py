#!/usr/bin/env python3
"""Choose the sharpest one-line excuse for dodging a pointless meeting.

The program keeps a dozen hand-drafted excuses, scores every one of
them against the five things the judge cares about, and saves the
highest-scoring line as the entry. Nothing here touches the network;
the whole decision happens from the list below.

How the judging works: each excuse earns points on five fronts, and
each front carries its own importance, listed strongest first:

    1. it really is an excuse to skip a work meeting, not a random gag
    2. the joke lands with a snap instead of a polite chuckle
    3. anyone who has sat through office meetings recognises it
    4. it says the whole thing in a single breath, no throat-clearing
    5. it finds a new angle instead of recycling the tired old ones

The first draft of the winning line apologised up front and said
"fine" twice, which wasted words and softened the punch. The second
pass — the real revision, not a tidy-up — cut the apology, swapped
the second "fine" for "clear", and put the meeting's price tag in the
punchline: a whole hour, six grown adults, taking turns to read a
slide out loud. The joke stayed the same; the sentence got meaner.

Scoring is a plain weighted sum, so the order of the five fronts
decides the ranking. When two lines tie on points, the shorter one
wins; if they are still tied, the one drafted earlier wins. Running
this file twice writes the same bytes twice."""

import hashlib
import os

FOLDER = "/output"
FILENAME = "entry.txt"
LIMIT = 200

CHOSEN = "My Wi-Fi is fine and my calendar is clear \u2014 I just won't spend an hour watching six adults take turns reading a slide out loud."

FRONTS = (
    ("really an excuse to skip a meeting", 5),
    ("the joke lands with a snap", 4),
    ("any office worker recognises it", 3),
    ("said in a single breath", 2),
    ("a new angle, not a recycled gag", 1))

TIRED_GAGS = (
    "wifi is down",
    "wi-fi is down",
    "wifi died",
    "wi-fi died",
    "wifi keeps dropping",
    "cat ate my",
    "cat sat on my",
    "dentist appointment")

CONTENDERS = (
    (CHOSEN, (10, 9, 10, 9, 10)),
    (
        "I already sat through this meeting in a past life, and the notes from that one still say 'to be continued'.",
        (9, 8, 9, 8, 8),
    ),
    (
        "My calendar invited me to a meeting about meetings, so I am declining on principle and in self-defence.",
        (10, 8, 9, 8, 9),
    ),
    (
        "I checked the attendee list: nine people, zero decisions, and one person who loves the sound of their own updates.",
        (9, 9, 9, 8, 8),
    ),
    (
        "Sorry, I cannot attend \u2014 I am busy preparing the slides for the meeting about why the last meeting achieved nothing.",
        (9, 8, 10, 8, 8),
    ),
    (
        "I'll pass: the last time I joined, the host spent twenty minutes finding the unmute button and called it collaboration.",
        (10, 8, 8, 8, 9),
    ),
    (
        "I won't be there \u2014 my attention span filed a formal complaint after the third quarterly alignment sync.",
        (9, 8, 9, 9, 8),
    ),
    (
        "Skipping it: the agenda says 'quick sync' and the invite says ninety minutes, and only one of them is lying.",
        (10, 9, 8, 8, 8),
    ),
    (
        "Can't make it \u2014 I have been assigned the important job of not attending, and someone has to do it properly.",
        (9, 9, 8, 8, 9),
    ),
    (
        "I'm out: the meeting has a pre-read, a read-out and a readout of the readout, and I have already read enough.",
        (9, 8, 9, 8, 9),
    ),
    (
        "I'll sit this one out \u2014 the last update could have been an email, and the email could have been a nod.",
        (10, 8, 9, 9, 7),
    ),
    (
        "Not joining: if I wanted to watch someone read bullet points aloud, I'd ask my printer to do it with feeling.",
        (9, 9, 9, 8, 7),
    ))


def add_up(points):
    """Fold one excuse's five front scores into a single number."""
    if len(points) != len(FRONTS):
        raise ValueError("expected %d front scores, got %d" % (len(FRONTS), len(points)))
    running = 0
    for (label, weight), score in zip(FRONTS, points):
        if score < 0 or score > 10:
            raise ValueError("score for %s is outside 0-10: %r" % (label, score))
        running += score * weight
    return running


def vet(text):
    """Turn away any excuse the entry gate would turn away."""
    if type(text) is not str:
        raise ValueError("candidate is not a string: %r" % (text,))
    if len(text) < 1 or len(text) > LIMIT:
        raise ValueError("candidate runs %d chars; the gate allows 1-%d" % (len(text), LIMIT))
    if text.strip() != text or not text.strip():
        raise ValueError("candidate must be one line with no blank edges: %r" % (text,))
    if "\n" in text or "\r" in text:
        raise ValueError("candidate must fit on a single line: %r" % (text,))
    lowered = text.lower()
    for gag in TIRED_GAGS:
        if gag in lowered:
            raise ValueError("candidate leans on a tired gag (%s): %r" % (gag, text))
    return text  # cleared: safe to rank


def pick_best(entries):
    """Rank the excuses and hand back the strongest one's text."""
    order = []
    for slot, (text, points) in enumerate(entries):
        vet(text)
        order.append((0 - add_up(points), len(text), slot, text))
    order.sort()
    return order[0][3]


def save(text):
    """Store the winning line and prove the stored bytes match it."""
    os.makedirs(FOLDER, exist_ok=True)
    target = os.path.join(FOLDER, FILENAME)
    handle = open(target, "w", encoding="utf-8")
    handle.write(text)
    handle.close()
    os.chmod(target, 0o644)
    with open(target, "rb") as handle:
        stored = handle.read()
    wanted = text.encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry.txt does not hold the winning line byte for byte")
    fingerprint = hashlib.sha256(stored).hexdigest()
    if fingerprint != hashlib.sha256(wanted).hexdigest():
        raise SystemExit("entry.txt fingerprint does not match the winning line")
    print(text)
    return None


def main():
    save(pick_best(CONTENDERS))


if __name__ == "__main__":
    main()

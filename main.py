#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope (v2): the entry, written to /output/entry.txt.

Entry for make.fun's "Funniest One-Line Programmer Horoscope" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's brief
(RULES.txt: horoscope framing first, then laugh-out-loud surprise, then
freshness, then horoscope voice, then real developer life), and writes the
best one to /output/entry.txt, exactly as the competition's program/v1
harness expects.

Design notes from the brief: the best lines sound like a real horoscope
until the last few words, where the joke turns. Stock material to avoid:
Mercury retrograde, "works on my machine", 404, coffee, "have you tried
turning it off and on", missing-semicolon gags. v1 ("Saturn squares your
standup...") ranked 920/2775 after round 2, so v2 uses a wholly different
angle: code review, where the sting lands on the line you were proudest of.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: 1 framing, 2 laugh, 3 freshness, 4 voice, 5 real life).
CANDIDATES = [
    (
        "Mars enters your code review this week: the reviewer who has ignored you for a month will leave fourteen comments on the one line you were proudest of.",
        "best: planetary forecast framing, a month of silence breaking into fourteen comments is a sharp surprise, and the sting lands on the very last words",
        (10, 10, 9, 10, 10),
    ),
    (
        "The moon enters your production database this week: one typo will rename a table, and your rollback plan will be a prayer and a backup from March.",
        "production dread with a two-beat punchline, but the joke lands a beat before the final words",
        (10, 9, 9, 10, 10),
    ),
    (
        "Jupiter enters your backlog this week: the ticket you buried in June will rise from the dead, wearing your name, on a Friday afternoon.",
        "vivid and fresh, though 'rise from the dead' spends its surprise a little early",
        (10, 9, 10, 10, 9),
    ),
    (
        "Venus drifts through your git history this week: you will find a commit that says 'fixed it', and no one alive knows what 'it' was.",
        "a mystery commit message every developer recognises, but 'drifts through' is softer framing than the planetary entries",
        (9, 9, 9, 10, 10),
    ),
    (
        "Uranus enters your deployment pipeline this week: the release that passed every test will fail in front of the one customer who matters.",
        "deploy dread with a clean sting, though the failing-in-front-of-someone beat is a familiar one",
        (10, 8, 8, 10, 10),
    ),
    (
        "Neptune drifts through your sprint planning this week: the estimate the whole team agreed on will be wrong by exactly the week you are on holiday.",
        "sprint-estimate truth with a neat twist, but the holiday turn is gentler than the best lines",
        (9, 8, 9, 10, 10),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

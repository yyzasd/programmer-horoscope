#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope: the entry, written to /output/entry.txt.

Entry for make.fun's "Funniest One-Line Programmer Horoscope" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's brief
(RULES.txt: horoscope framing first, then laugh-out-loud surprise, then
freshness, then horoscope voice, then real developer life), and writes the
best one to /output/entry.txt, exactly as the competition's program/v1
harness expects.

Design notes from the brief: the best lines sound like a real horoscope
until the last few words, where the joke turns. Stock material to avoid:
Mercury retrograde, "works on my machine", 404, coffee, "have you tried
turning it off and on", missing-semicolon gags.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: 1 framing, 2 laugh, 3 freshness, 4 voice, 5 real life).
CANDIDATES = [
    (
        "Saturn squares your standup this week: you will say 'almost done' with total confidence about work you have not started yet.",
        "best: real astrology phrasing, forecast voice, and a stinging standup truth that lands in the last words",
        (10, 9, 9, 10, 10),
    ),
    (
        "Jupiter blesses your Friday deploy: nothing will break, and you will spend the whole weekend waiting for it to.",
        "Friday-deploy dread with a sharp turn, but the opening blessing is a touch softer than Saturn's",
        (9, 9, 9, 10, 10),
    ),
    (
        "Venus enters your code review: a stranger will approve your pull request without reading a line, and you will mistake it for love.",
        "code-review truth with a sharper twist at the end, though 'approve without reading' is a familiar beat",
        (9, 9, 8, 10, 10),
    ),
    (
        "The moon enters your on-call rotation: at 3 a.m. your phone will ring, and the fix will be one comma you added last Tuesday.",
        "on-call dread with a specific sting, but the one-character fix is a well-worn gag",
        (10, 8, 7, 10, 10),
    ),
    (
        "This week a junior developer will ask you one simple question that quietly rewrites everything you thought you knew about your own system.",
        "freshest truth in the set, but the horoscope framing is thinner than the planetary openings",
        (7, 9, 10, 8, 10),
    ),
    (
        "The stars move through your backlog this week: the ticket you keep deferring will page you from a restaurant on Friday night.",
        "deferred-ticket karma, real and fresh, though the turn lands a beat earlier than the best lines",
        (8, 8, 9, 9, 10),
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

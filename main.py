#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope: the entry, written to /output/entry.txt.

Entry for make.fun's "Funniest One-Line Programmer Horoscope" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "Mercury turns retrograde in your deploy pipeline: a 3 a.m. page arrives from a service you never knew existed, and you answer it calmly.",
        "best: real horoscope voice, on-call truth every developer knows, no stock joke in sight",
        (10, 9, 10, 10, 10),
    ),
    (
        "The stars say your pull request will be approved this week \u2014 by someone who did not read it, which is how the stars prefer it.",
        "code-review truth with a sharp turn, but the horoscope framing is thinner",
        (9, 9, 9, 8, 9),
    ),
    (
        "Venus enters your standup: you will say 'no blockers' while blocked on three things, and nobody will notice, least of all you.",
        "standup truth, funny, but 'no blockers' is a well-worn line",
        (9, 8, 7, 9, 9),
    ),
    (
        "Jupiter blesses your refactor: the code gets shorter, the tests get greener, and the bug you fixed returns wearing a false moustache.",
        "charming, but the moustache gag is whimsy rather than a stinging dev truth",
        (9, 8, 8, 8, 8),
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

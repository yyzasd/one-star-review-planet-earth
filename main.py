#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: the entry, written to /output/entry.txt.

Entry for make.fun's "One-Star Reviews of Planet Earth" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "One star. Beautiful from space, but the oceans are salty, the gravity hurts my knees, and the landlord never fixes the climate.",
        "best: three concrete complaints, the landlord/climate turn is fresh and lands hard",
        (10, 10, 10, 10, 10),
    ),
    (
        "One star. The sunsets are lovely but the sun also burns you, the Wi-Fi drops in the woods, and checkout is a 4.5-billion-year wait.",
        "funny, but Wi-Fi in the woods is a generic gripe",
        (9, 8, 7, 9, 9),
    ),
    (
        "One star. Advertised as paradise; arrived with mosquitoes, a sun that burns, and neighbours who invented war before they invented the wheel.",
        "sharp, but mosquitoes and war are familiar complaints",
        (9, 8, 7, 9, 8),
    ),
    (
        "One star. Great views, free parking, but the weather changes its mind hourly and the locals keep electing the loudest seagull.",
        "weather is the vague grumble the brief warns against",
        (9, 7, 6, 9, 8),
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

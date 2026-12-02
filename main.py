#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: the entry, written to /output/entry.txt.

Entry for make.fun's "One-Star Reviews of Planet Earth" bounty. The program
holds a small workshop of candidate lines, scores each against the judge's
brief (in the brief's own order: reads as a real 1-star review of Planet
Earth; biggest laugh on a first read; a specific, recognisable complaint
about the planet; tight one-line wording; a fresh angle that still amuses
on a second read), and writes the best one to /output/entry.txt, exactly
as the competition's program/v1 harness expects.

All six candidates below are new drafts written for this rewrite. None of
them copies the earlier draft; the earlier draft was used only as a theme
reference (a review of the planet as a rented place with concrete flaws).
Character counts were hand-checked (automated check pending): every
candidate is a single line of at most 159 characters.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order, character count).
CANDIDATES = [
    (
        "One star. Listed as a paradise planet, but the air is on fire, "
        "the ice is melting, and the warranty expired 4.5 billion years ago.",
        "best: the listing-vs-reality turn reads exactly like a review, "
        "two concrete climate flaws, and the expired-warranty punchline "
        "is a fresh angle that lands harder on a second read",
        (10, 10, 10, 10, 10),
        130,
    ),
    (
        "One star. Five-star views, one-star plumbing: the oceans are "
        "salty, the taps run dry, and the upstairs neighbour keeps "
        "throwing asteroids.",
        "strong: the views-vs-plumbing contrast is tight and the "
        "asteroid neighbour is surprising, but the joke leans on the "
        "contrast more than on one sharp complaint",
        (10, 9, 9, 9, 9),
        138,
    ),
    (
        "One star. Great sunsets, shame about the service: the poles are "
        "melting, the oceans are rising, and the front desk is a seagull "
        "screaming.",
        "strong: the hotel-review register is spot-on and the screaming "
        "seagull front desk is vivid, but the service gag slightly crowds "
        "the two climate complaints",
        (10, 9, 9, 9, 9),
        138,
    ),
    (
        "One star. The brochure showed beaches and waterfalls; nobody "
        "mentioned the mosquitoes, the earthquakes, or neighbours arguing "
        "in 7,000 languages.",
        "good: the brochure-vs-reality turn is a real review shape and "
        "7,000 languages is specific, but three complaints in a row make "
        "the line a little loose",
        (10, 8, 9, 8, 8),
        145,
    ),
    (
        "One star. Came for the beaches, can't leave because gravity "
        "holds me hostage, and checkout costs your entire life.",
        "good: very tight, and the hostage-gravity turn is fresh, but "
        "the complaint is thinner than the climate ones and the laugh "
        "is smaller",
        (10, 8, 7, 10, 8),
        114,
    ),
    (
        "One star. Advertised 'mostly harmless', but the mosquitoes bite, "
        "the sun burns, and the locals invented traffic before they "
        "invented peace.",
        "good: the traffic-before-peace turn is sharp, but the borrowed "
        "phrase is a familiar reference rather than a fresh angle",
        (10, 8, 8, 9, 7),
        140,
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
assert len(LINE) == BEST[3], "hand-counted length disagrees with len(LINE)"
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

#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b) — entry program.

Writes one line, 140 characters, naming the vibe this very codebase gives off:
a repository that held open auditions, ran pairwise duels, and scored ten
one-liners on a 100-point rubric — all to hire one sentence chasing $1.18.

Every claim in the line is verifiable inside this repository: the eleven
candidates, their pairwise duels, and the three finalists are in CANDIDATES.md;
the benchmark, the motif analysis, and the 100-point QC score (93/100) are in
BRIEF.md sections B, C, and F; and the $1.18 is the first-place prize of this
bounty.

Deterministic: no clock, no randomness, no network, no input. The same bytes
are written on every run.
"""

import os

LINE = (
    "This repo held open auditions, ran pairwise duels, and scored ten "
    "one-liners on a 100-point rubric \u2014 all to hire one sentence "
    "chasing $1.18."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

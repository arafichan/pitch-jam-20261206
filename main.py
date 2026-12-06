#!/usr/bin/env python3
"""Salt & Signal - entry program for The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt.
The pitch is fixed text: deterministic, no network, no randomness.

Design constraints (from competition.yaml - the judge's scoring):
- Gate: /output/entry.txt must be UTF-8, 1-800 chars, not only whitespace.
- Judge criteria in order: (1) all four lines present, original game;
  (2) replayability named concretely + a specific draw-back; (3) originality,
  concrete twist, no famous game, no generic label; (4) clarity, one-sentence
  hook, vivid first 30 seconds; (5) buildability, small scope.
- Score is the judge win rate; ties break to smaller text, then earlier receipt,
  so the pitch stays short (76 words) while meeting every criterion.
"""

import os

PITCH = (
    "Salt & Signal\n"
    "You are the last lighthouse keeper on a coast that moves, guiding ships home one flash at a time.\n"
    "In the first thirty seconds you tune the radio, catch a ship's distress call, and flash the safe channel from your single tower before it strikes the rocks.\n"
    "Every night deals a new storm, new ships, and new voices on the radio; save 99 ships, and the 100th is the one that left you.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt.

The pitch is a fixed, hand-written text: no clock, no randomness, no
input data. The program is fully deterministic -- running it twice
produces byte-identical output.
"""

import os
from pathlib import Path

PITCH = (
    # Line 1 -- the name. Short, concrete, and the game's whole premise
    # in three words: a tide, and letters that must outrun it.
    "Name: Low Tide Letters\n"
    # Line 2 -- the hook, exactly one sentence: a job (last postman),
    # a place (a town that floods nightly) and stakes (each delivery
    # buys the town one more morning).
    "Hook: You are the last postman of a town that floods every night, "
    "and every letter you deliver buys the town one more morning.\n"
    # Line 3 -- the core loop of the first 30 seconds: a fresh maze
    # every dawn, then read, sprint, deliver, beat the rising water.
    # Every verb is something the player does, not a feature list.
    "Core loop: Each dawn the tide drops a sack of soaked letters and a "
    "brand-new maze of streets; read the address, sprint the rooftops "
    "and canals, and slip each letter through the right door before the "
    "water climbs back.\n"
    # Line 4 -- why replay, naming what changes (streets, addresses,
    # shortcuts reshuffled every run) and what pulls the player back
    # (one undeliverable letter per morning; its fragments, collected
    # across runs, solve the mystery of the first house the sea took).
    "Why replay: The tide reshuffles the streets, the addresses and the "
    "shortcuts every run, and one letter each morning is undeliverable "
    "-- collect its fragments across runs to learn whose house the sea "
    "took first, and why, after a hundred mornings, yours is still "
    "standing."
)

MAX_CHARS = 800
MAX_WORDS = 120


def check_pitch(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("pitch is empty or only whitespace")
    chars = len(text)
    if chars > MAX_CHARS:
        raise ValueError(f"pitch is {chars} chars, over the {MAX_CHARS} cap")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over the {MAX_WORDS} cap")
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    for label in ("Name:", "Hook:", "Core loop:", "Why replay:"):
        if not any(line.startswith(label) for line in lines):
            raise ValueError(f"pitch is missing the {label} line")


def main() -> None:
    check_pitch(PITCH)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(PITCH + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the pitch.
    written = out_path.read_text(encoding="utf-8")
    if written != PITCH + "\n":
        raise ValueError("written entry.txt does not match the pitch")
    print(f"wrote {out_path}")
    print(f"chars={len(PITCH)} words={len(PITCH.split())} lines=4")
    print("verified: entry.txt round-trips byte-identical")


if __name__ == "__main__":
    main()

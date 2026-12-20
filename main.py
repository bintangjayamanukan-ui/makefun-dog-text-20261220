#!/usr/bin/env python3
"""Write one text message from a dog to its owner.

The joke is built from a small emergency report: a household
appliance the dog treats as a predator, a hiding place that is
not really safe, and a confession slipped in at the end.
"""

import os
from pathlib import Path


def compose() -> str:
    # A dog would not open with a greeting. It would open with
    # the crisis, because in dog time the crisis is now. Then,
    # having confessed to the shoe, it would immediately open
    # negotiations: the vacuum's victim becomes the party with
    # demands, oddly specific about cheese geometry, and closes
    # by naming the standoff for what it is. The last clause is
    # the twist -- the dog is holding itself hostage, and knows
    # it, and still expects the cheese to arrive.
    crisis = "vacuum's awake"
    hiding = "i'm in the bathtub"
    confession = "stress-ate your left shoe"
    demand = "bring square cheese slices"
    twist = "this is a hostage situation and i am both parties"
    return f"emergency: {crisis}, {hiding}, {confession}. {demand} — {twist}"


def main() -> None:
    line = compose()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()

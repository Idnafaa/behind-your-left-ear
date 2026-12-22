#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Behind Your Left Ear — the mosquito files its 3 a.m. report.

The line is spoken by the mosquito and names all three required
details: the time, the headboard as the place in the room, and the
bite spot behind the left ear. The joke is tactical: the mosquito
chose the one place a half-asleep slap cannot reach.
"""

import os

LIMIT = 100
TIME = "3 a.m."
PLACE = "headboard"
BITE = "behind your left ear"
LINE = (
    f"{TIME}, {BITE} at the {PLACE} \u2014 "
    "I picked the one spot your slap can't reach."
)


def verify(text):
    """Check the three anchors and the 100-character gate."""
    for anchor in (TIME, PLACE, BITE):
        if anchor not in text:
            raise ValueError(f"missing anchor: {anchor}")
    if "\n" in text or not 1 <= len(text) <= LIMIT:
        raise ValueError(f"line breaks the gate at {len(text)} chars")
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(folder, exist_ok=True)
    text = verify(LINE)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote entry.txt ({len(text)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()

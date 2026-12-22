#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Behind Your Left Ear: a mosquito delivers its night report.

Voice first: the insect speaks, so the time, the headboard and the
bite behind the left ear all arrive as a boast rather than a list.
The closing clause explains the choice of spot -- it is exactly
where a half-asleep slap cannot land.
"""

import os
from pathlib import Path

MAX_CHARS = 100
ANCHORS = ("3 a.m.", "headboard", "behind your left ear")
REPORT = (
    "3 a.m., behind your left ear at the headboard \u2014 "
    "I picked the one spot your slap can't reach."
)


def gate(text):
    """Reject anything that is not one anchored line under the cap."""
    problems = [a for a in ANCHORS if a not in text]
    if problems:
        raise ValueError("anchors missing: " + ", ".join(problems))
    if "\n" in text or not 0 < len(text) <= MAX_CHARS:
        raise ValueError(f"gate failed at {len(text)} chars")
    return text


def output_dir():
    """Where the harness expects entry.txt, with a local fallback."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen or "/output")


def main():
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    line = gate(REPORT)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"entry.txt ready: {len(line)} of {MAX_CHARS} chars")


if __name__ == "__main__":
    main()

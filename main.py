"""The Hundred-Play Pitch Jam -- make.fun entry.

Writes one original four-line game pitch to /output/entry.txt
(gate: 1-800 UTF-8 chars, exactly 4 lines, at most 120 words).
"""

import os
from pathlib import Path

TEXT = (
    "Paper Trail\n"
    "Hook: You fold a paper airplane that must deliver one letter across an office that rearranges itself every minute.\n"
    "Core loop: You fold, aim, and ride the air-con gusts, dodging staplers and open windows, to land on the right desk.\n"
    "Why replay: The office layout, the wind vents, and the letter's recipient change each flight, and every fold pattern flies differently."
)


def main():
    # Gate self-check: 1-800 UTF-8 chars, exactly 4 non-empty lines,
    # at most 120 words. Lines are counted after stripping, so a trailing
    # newline or a blank line cannot slip through the count.
    lines = TEXT.strip().splitlines()
    if not (1 <= len(TEXT) <= 800):
        raise ValueError(f"entry text fails the 1-800 char gate ({len(TEXT)} chars)")
    if len(lines) != 4 or any(not line.strip() for line in lines):
        raise ValueError(f"entry must be exactly 4 non-empty lines ({len(lines)} lines)")
    if len(TEXT.split()) > 120:
        raise ValueError(f"entry exceeds the 120-word cap ({len(TEXT.split())} words)")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

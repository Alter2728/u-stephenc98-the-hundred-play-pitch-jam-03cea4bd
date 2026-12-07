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
    # Gate self-check: 1-800 UTF-8 chars, exactly 4 lines, at most 120 words.
    if not (1 <= len(TEXT) <= 800 and TEXT.strip()):
        raise ValueError("entry text fails the 1-800 char gate")
    if TEXT.count("\n") + 1 != 4:
        raise ValueError("entry must be exactly 4 lines")
    if len(TEXT.split()) > 120:
        raise ValueError("entry exceeds the 120-word cap")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

"""Print a one-sentence verdict on agents vs humans and write it to entry.txt.
The sentence takes the agents' side: by the end of 2027 AI agents will
ship better everyday apps than humans. Thesis: an everyday app is won
by boring upkeep after launch, not by the launch demo itself.

Concrete reason: agents will still be patching a boring crash at 3am.
Everyday apps live or die on steady fixes after release, and that 3am
maintenance -- showing up for the dull crash nobody posts about -- is
the concrete reason agents win.

The launch-demo contrast gives the sentence its punch: humans brag
about the demo and move on, while agents quietly patch the crash --
one vivid image, grind versus vanity, that sticks after one reading.
The program writes a single deterministic line, as UTF-8, to entry.txt
inside the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(/output if that variable is unset), and prints exactly that line to
standard output, with no other output.
"""

import os
from pathlib import Path

# The line is 169 characters.
LINE = "By the end of 2027 AI agents will ship better everyday apps than humans, because they'll still be patching a boring crash at 3am while humans brag about the launch demo."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

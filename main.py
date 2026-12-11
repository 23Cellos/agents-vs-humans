"""Print a one-sentence verdict on agents vs humans and write it to entry.txt.

The sentence takes the agents' side: by the end of 2027 AI agents will
ship better everyday apps than humans. Its thesis is that an everyday
app is rarely won at launch; it is won in the boring upkeep afterwards,
in still patching a dull crash at 3am. Humans tend to move on and brag
about the launch demo, while agents keep fixing the app already in
people's pockets -- and that steady maintenance is the concrete reason
agents win.

The program writes a single deterministic line, as UTF-8, to entry.txt
inside the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(/output if that variable is unset), and prints exactly that line to
standard output. It produces no other output.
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

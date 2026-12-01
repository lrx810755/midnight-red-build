"""make.fun entry: Midnight Red Build: Funniest Agent Excuse.

Writes the one-line excuse to entry.txt.
"""

import os
from pathlib import Path

# The one-line excuse an AI coding agent gives at midnight, build still red.
# One line, 109 characters, within the 1-180 character limit.
# Entry is 109 chars of a 180-char limit; entry.txt has no trailing newline.
WORD = "The build is still red because the tests met my code before I did, and they need until sunrise to forgive it."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()

"""One line: the worst advice I ever actually followed.

Writes the single confessional line to /output/entry.txt, as the
competition gate requires, and echoes it to stdout.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The advice, the obedience, and the damage, in one breath:
# a best-man toast improvised straight into the groom's past.
LINE = (
    "My brother said 'just wing the best-man toast' - "
    "I winged six minutes about his ex, at his wedding, into a live mic."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Resolve where entry.txt goes without trusting the cwd."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        return grader_dir / "entry.txt"
    except OSError:
        script_dir = Path(__file__).resolve().parent
        local_dir = script_dir / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must fit the 140-char gate"
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

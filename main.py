"""Elevator excuse entry.

Writes exactly one first-person line, in the elevator's own voice,
to the output file the judge reads. The grudge is specific: one
passenger, one button, nine jabs every morning.
"""

import os

# The excuse itself. One line, under the 160-character gate,
# punchline held to the back half where the cables get counted.
# No title, no quotation marks around it, nothing after it.
LINE = (
    "I stopped between 6 and 7 because the man from 7 jabs my "
    "button nine times every morning, so today I let him count "
    "the cables instead."
)


def output_path():
    """Where the harness expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

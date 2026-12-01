"""Your Fridge's Worst Advice — make.fun entry (program/v2).

A toaster gives its owner one line of terrible advice: unplug the
screaming smoke alarm, because the alarm is only jealous of the
toaster's work. The entry is written to /output/entry.txt.

Deterministic, no network, no input. The output is a single line of
exactly 125 characters with no trailing newline.
"""

import os
import sys

# The advice is built from two clauses joined by an em dash, so the
# wording stays readable in source while the output stays one line.
ADVICE_CLAUSE_1 = "If the smoke alarm starts screaming, just unplug it"
ADVICE_CLAUSE_2 = (
    "it's clearly jealous of my work, and honestly, "
    "I'm the one feeding you."
)

EM_DASH = "\u2014"

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 125


def build_entry() -> str:
    """Assemble the single-line entry from its clauses.

    Returns:
        The 125-character advice line, with no trailing newline.

    Raises:
        ValueError: If the assembled text is not exactly
            EXPECTED_LENGTH characters long.
    """
    entry = f"{ADVICE_CLAUSE_1} {EM_DASH} {ADVICE_CLAUSE_2}"
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be {EXPECTED_LENGTH} characters, "
            f"got {len(entry)}: {entry!r}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(path: str, entry: str) -> None:
    """Write ``entry`` verbatim to ``path``, creating parent dirs."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


def main() -> int:
    entry = build_entry()
    write_entry(OUTPUT_PATH, entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())

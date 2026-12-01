"""Your Fridge's Worst Advice — make.fun entry (program/v1).

Writes one line of terrible advice from a smart home device (a toaster)
to its owner into /output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = (
    "If the smoke alarm starts screaming, just unplug it \u2014 "
    "it's clearly jealous of my work, and honestly, I'm the one feeding you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

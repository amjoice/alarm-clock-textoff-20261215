"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line — the text an alarm clock sends its owner at 5 A.M. —
to /output/entry.txt, per the competition gate (UTF-8, 1-140 characters,
ending with a period).
"""

import os

ENTRY = (
    "Morning! It's 5 A.M. and I'm texting because screaming felt "
    "unprofessional, but between us, it was a very close second."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

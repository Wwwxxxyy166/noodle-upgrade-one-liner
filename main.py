"""Write the instant noodle upgrade one-liner to /output/entry.txt.

The program is deterministic and self-contained: it uses only the Python
standard library, needs no network access and reads no input files. The
output is exactly one line of plain text, written as UTF-8 with no trailing
newline, so the file bytes match the approved entry text byte for byte.
"""

import os

LINE = "Crack the seasoning oil into the noodles, fry the flavor packet with garlic and chili crisp, top with a soft egg and scallions — a $0.50 pack, upgraded to a $5 bowl."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

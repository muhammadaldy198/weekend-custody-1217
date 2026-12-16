"""The Printer's Defence entry: weekend custody.

Five minutes before the deadline the printer jams because the
copier won custody of its last sheet; weekend visits are all it gets.
Writes the line to /output/entry.txt, falling back
to ./entry.txt when /output is not writable.
"""

import os

LINE = (
    "I jammed five minutes before deadline: the copier won "
    "custody of my last sheet, and I only see it on weekends."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

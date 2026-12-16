"""Snooze excuse entry: one fixed funny line, written to a file.

Deterministic pure-stdlib Python. The sleeper buys the dream nine
more minutes rather than abandon it right at the plot twist, and
the program writes that excuse to /output/entry.txt every run.
"""

import os

LINE = (
    "I didn't hit snooze, I bought my dream nine more minutes \u2014 "
    "it was mid-plot-twist and the writers deserved an ending.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

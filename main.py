"""Write a one-line excuse for hitting snooze to /output/entry.txt.

The line is fixed and deterministic: the sleeper refuses to abandon
a dream right at its plot twist.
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

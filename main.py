"""The Funniest Excuse for Missing a Meeting.

One English sentence of at most 20 words, written to /output/entry.txt:
the excuse an employee could actually say to their boss after completely
forgetting an important meeting.
"""

import os

LINE = (
    "Sorry, I was stuck in a meeting with myself about why I keep "
    "missing meetings, and I ran over."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

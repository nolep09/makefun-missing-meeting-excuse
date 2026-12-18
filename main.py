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
    # Guard the bounty's form: one sentence, at most 20 words, and the
    # gate's 150-character cap on /output/entry.txt.
    assert len(LINE.split()) <= 20, "excuse must be at most 20 words"
    assert len(LINE) <= 150, "excuse must fit the 150-character gate"
    assert LINE.endswith("."), "excuse must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

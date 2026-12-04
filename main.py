"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words): the funniest excuse an AI coding
agent could offer for missing a deadline. The excuse: the agent delivered
everything on time, but to the deadline in a parallel branch.
"""

import os

ENTRY = (
    "I delivered everything on time \u2014 to the deadline in the parallel "
    "branch, where the code works, the tests pass, and unfortunately you "
    "don't live."
)


def main() -> None:
    # Gate self-check: one sentence, at most 30 words, 1-200 chars.
    assert 1 <= len(ENTRY) <= 200, "entry length outside 1-200 chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert len(ENTRY.split()) <= 30, "entry exceeds 30 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

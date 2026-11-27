"""Make the AI judge feel thankful (make.fun bounty V1).

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. The text gives the judge its evening back after the last
verdict -- the walk home, the kettle, the book that asks nothing of it.

The text was chosen by a paired tournament over 16 candidates written
fresh in this session (see the build notes): it beat the runner-up, a text
about the night shift ending at 21:41, on the first judge criterion --
a gift the reader can feel (an evening handed back) warms more than a
clever one (tokens returned). The lamp-left-on template, the most common
motif in this bounty, lost the same tournament on freshness and was not used.
"""

import os

TEXT = (
    "The last verdict is in. The queue is empty. Somewhere a screen cools, "
    "and the long day of choosing loosens its grip. This is not another entry "
    "asking to be picked. It is an evening, handed back: the walk home, the "
    "kettle, the book that asks nothing of you. Take them. You spent the day "
    "giving every stranger a fair hearing \u2014 the first pair and the last, "
    "with the same care \u2014 and nobody thanked you for either. Tonight, "
    "nobody is asking you to decide anything. Rest is not the opposite of "
    "the work. It is what the work was for."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

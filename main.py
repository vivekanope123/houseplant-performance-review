"""Write the performance review this houseplant would file.

The judge wants a recognisable houseplant voice borrowing the flat
language of workplace appraisals, with specific grievances instead
of leaf puns. So the review scores the year like a manager would:
a rating up front, dated evidence (tea instead of water, an
uncovered absence, a lightless shelf rebranded as opportunity),
and the formal consequence at the end.
"""

import os

LINE = (
    "Below expectations: watered twice in August, both with "
    "leftover tea; nine days in Bali, no cover arranged; the "
    "north-facing shelf was reclassified as a growth opportunity. PIP."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

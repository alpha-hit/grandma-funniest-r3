#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — final-round entry.

Writes one line (at most 120 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (the grader's /output).

Three original candidates were drafted in-session for this final round:

1. "Three unanswered calls, darling? I parallel-parked a Buick in '78,
   no power steering. I can find your apartment."
   CHOSEN. A specific count (three calls), a specific car and year
   ('78 Buick, no power steering) prove she is formidable, and the
   sweet threat lands in the last five words. It reads exactly like a
   text a grandma sends after being ignored, in one pass.
2. "I keep a little notebook: visits, calls, 'soon' texts. You're top
   of a column, sweetheart — the wrong one."
   Rejected: the ledger image is fresh and dry, but the laugh is
   quieter and the punchline needs a beat of unpacking.
3. "Come Sunday at 4, love, or Cousin Megan gets the good china and
   I'll tell everyone you insisted."
   Rejected: the devious twist works, but inheritance-and-china
   threats are a well-worn cluster in this field, so it is the least
   fresh of the three.

Deliberately avoided, as saturated or already tried in earlier rounds:
tech confusion, Wi-Fi, cookies, hearing aids, soup, bingo, passwords,
and a repeat of the earlier grandma-with-a-past career line. The
chosen angle is different: not what she was, but what she can still do.
"""

import os

LINE = (
    "Three unanswered calls, darling? I parallel-parked a Buick in '78, "
    "no power steering. I can find your apartment."
)


def check(line: str) -> str:
    """Enforce the competition gate before writing anything.

    The gate is UTF-8 text of 1 to 120 characters, not only white
    space, and the brief asks for a single line a grandma would send.
    Fail loudly here rather than write an entry that is never judged.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate is 1..120")
    if not line.strip() or "\n" in line:
        raise ValueError("line must be one non-blank line")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # The grader reads /output as a different user, so the file must
    # stay world-readable (0644) whatever umask the sandbox used.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

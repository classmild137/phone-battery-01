#!/usr/bin/env python3
"""Write one dying battery's verdict into /output/entry.txt.

The bounty asks for a single line, 25 words or fewer, in the voice
of a phone battery down to its last 3% charge, summing up every
choice that led to this moment. I did not want a generic complaint
about scrolling, so I picked the exact sequence everyone has lived:
the phone warns you at 20%, warns you again at 10%, and you treat
both warnings as background noise because the video you are watching
is, for reasons nobody can defend, completely absorbing.

The line is fixed in this file, so every run writes exactly the
same bytes and the judge reads the joke I meant to tell, never a
variation of it.
"""

import os
import sys

# The verdict, tightened after a local run of the first draft.
# "I am at 3% because" was throat-clearing, so the line now opens
# on the number itself, the way a dying phone would. The ignored
# warnings escalate to "and me" — the battery taking it personally
# is the turn — and the video gains its two most damning details:
# it lasted forty minutes, and the driveway was a stranger's.
# Nothing in the line explains itself; the owner already knows.
LINE = (
    "3% left: you ignored my 20% warning, my 10% warning, and me, "
    "for forty minutes of a man pressure-washing a stranger's driveway."
)

MAX_CHARS = 200
MAX_WORDS = 25


def output_path(argv):
    """Choose where the entry is written.

    The grader runs this program with no arguments and reads
    /output/entry.txt. A command-line path, or the MAKEFUN_OUTPUT_DIR
    environment variable, only exists so I can try the program locally
    without touching the grader's directory.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_line(line):
    """Refuse to write anything that would fail the gate or brief.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space. The brief wants one line of 25 words or fewer from a
    battery at 3%, so I also reject embedded newlines and stray
    padding, count the words, and pin the details the joke cannot
    lose: the 3%, both ignored warnings, and the driveway.
    """
    assert 1 <= len(line) <= MAX_CHARS, "line outside 1-200 char gate"
    assert len(line.split()) <= MAX_WORDS, "line over 25 words"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "3%" in line, "the battery must be at 3%"
    assert "20%" in line and "10%" in line, "both warnings must stay"
    assert "driveway" in line, "the specific video must stay"


def main(argv):
    check_line(LINE)
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), (
        "file must end with exactly one newline"
    )
    with open(path, "wb") as handle:
        handle.write(data)

    # Read the file back and prove the bytes on disk are the line,
    # whole and unchanged, with exactly one line in the file.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == LINE
    print(written.decode("utf-8"), end="")
    print(f"({len(LINE)} characters, {len(LINE.split())} words, "
          f"written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

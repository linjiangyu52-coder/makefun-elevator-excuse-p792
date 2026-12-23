"""Entry for the make.fun one-line elevator excuse competition.

The competition asks for exactly one line of English, 160 characters
or fewer, in the elevator's own first-person voice, explaining why it
stopped between floors. This program checks the line against that
gate and writes it to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "I stopped between 9 and 10 because 9C's orange cat slips in at 6:40 "
    "daily, rides to the lobby, and stares at me like staff; today we "
    "renegotiate."
)


def check(line):
    """Mirror the competition gate before writing anything."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        problems.append("line is wrapped in quotation marks")
    if not line.startswith("I "):
        problems.append("line is not in the elevator's first-person voice")
    return problems


def write_entry(line):
    """Write to /output/entry.txt, falling back for local dry runs."""
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

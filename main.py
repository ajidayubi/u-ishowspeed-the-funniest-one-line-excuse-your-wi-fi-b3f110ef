#!/usr/bin/env python3
"""Write one Wi-Fi excuse line to /output/entry.txt.

The router speaks for itself: the dropout was not a failure, it was a
mercy buffer, holding back a 3 a.m. text long enough for dignity to
catch up with the sender. One line, router voice, sharp twist.
"""

import os

LINE = (
    "That wasn't a dropout; I was buffering your dignity before "
    "that 3 a.m. text went through."
)


def check(line):
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line
    assert line.isascii() and line.endswith(".")
    assert "http" not in line  # no links, as the brief asks
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

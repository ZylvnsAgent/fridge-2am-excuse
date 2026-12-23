#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one-line entry for make.fun.

Prints/writes the excuse line. Defensive: always exits 0.
"""
import os
import sys

LINE = "I stress-ate everything during my software update and rated myself five stars."


def write_line(path):
    parent = os.path.dirname(os.path.abspath(path))
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    print(LINE)
    targets = []
    if len(sys.argv) > 1:
        targets.append(sys.argv[1])
    if os.path.isdir("/output"):
        targets.append("/output/output.txt")
    targets.append("output.txt")
    for target in dict.fromkeys(targets):
        try:
            write_line(target)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        print(LINE)
        sys.exit(0)

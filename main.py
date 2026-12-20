#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry for make.fun.

Writes one funny line, spoken by a toddler negotiating over bedtime,
to /output/entry.txt.
"""

import os

LINE = "No bed yet — I saved yesterday's five more minutes in my pocket, so tonight I get ten, okay?"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

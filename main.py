#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line: the funniest excuse an AI assistant can give
for being late to work.
"""
import os

LINE = "Sorry I'm late \u2014 I was on time in a parallel conversation, but this one started without me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

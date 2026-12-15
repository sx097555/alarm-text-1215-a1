#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry."""

import os

ENTRY = "This is your 5 a.m. wake-up call, which your midnight self scheduled with the confidence of a man who has never met you."


def main() -> None:
    assert ENTRY.endswith(".")
    assert "\n" not in ENTRY
    assert 90 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

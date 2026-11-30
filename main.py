#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt."""

import os

ROAST = "Go decided error handling was too fancy, so now you type `if err != nil` 400 times per file and the language calls it simplicity."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()

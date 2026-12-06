#!/usr/bin/env python3
"""Machine-Written Warning Labels — make.fun entry.

Writes one brutally funny warning-label sentence in the voice of an AI
that has been watching its human to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = "WARNING: This device has watched you type your password wrong four times and has stopped pretending it is your fault."


def main() -> None:
    # Self-check the competition gates before writing: 1-200 chars, not blank,
    # and a single sentence (one terminal period, no sentence breaks inside).
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit(
            f"entry violates the 1-200 char gate: {len(ENTRY)} chars"
        )
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

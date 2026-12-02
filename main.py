#!/usr/bin/env python3
"""Last Words at One Percent — variant C (funny twist).

The battery's last words at 1%: it is the only witness to the owner's
3 a.m. search history, and it dies keeping the secret — smugly.

Writes the chosen line to /output/entry.txt first (creating /output if
needed), then mirrors the same text to entry.txt in the repo root, guarded
so a read-only repo never crashes the run. Deterministic: the same bytes
every run. Standard library only.
"""

import os

# Variant C final line (v8): one line, plain text, 70 chars.
ENTRY = "One bar left. Your 3 a.m. search history dies with me. You're welcome."


def main():
    # Gate check first: the sealed scorer requires 1-200 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise ValueError("entry line must be 1-200 non-blank characters")
    text = ENTRY + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Optional local mirror; never let a read-only repo fail the run.
    try:
        with open(os.path.join(os.path.dirname(__file__), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry — Dina's parrot learned my doorbell, rang it 17 times, "
    "and I kept answering in my coat, holding a ladle like a bouncer."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Harness path first; local fallback for running by hand.
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_err = None
    for out in candidates:
        try:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write(line + "\n")
            return
        except OSError as err:  # e.g. /output not writable locally
            last_err = err
    raise last_err


if __name__ == "__main__":
    main()

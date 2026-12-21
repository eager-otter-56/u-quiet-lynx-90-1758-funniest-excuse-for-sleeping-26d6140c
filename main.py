#!/usr/bin/env python3
"""The Cat Authorized It - make.fun text micro entry.

Writes ENTRY_TEXT exactly as-is (no trailing newline) with a plain
open() call, then chmods 0o644 so the scorer, running as a different
user, can read the output file.
"""
import argparse
import os
from pathlib import Path

ENTRY_TEXT = "I didn't hit snooze, the cat rested his cold nose on the screen and accidentally authorized twenty more minutes."
MAX_CHARS = 140


def resolve_output(raw):
    if raw:
        path = Path(raw)
        if path.suffix == ".txt":
            return path
        return path / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--input", dest="input", default=None)
    parser.add_argument("--output", dest="output", default=None)
    args = parser.parse_args()
    # Input is accepted for the starter contract but not needed here.
    _ = args.input
    text = ENTRY_TEXT
    assert len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} chars"
    target = resolve_output(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Cat Authorized It — a one-line excuse for sleeping in."""

import argparse
import os
import stat
import sys
from pathlib import Path

ENTRY_TEXT = (
    "I didn't hit snooze, the cat rested his cold nose on the screen "
    "and accidentally authorized twenty more minutes."
)
MAX_CHARS = 140


def resolve_output(output_arg: str | None) -> Path:
    if output_arg:
        candidate = Path(output_arg)
        if candidate.suffix == ".txt":
            return candidate
        return candidate / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the entry text to the output file.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None, help="Input path (accepted for interface compatibility, unused).")
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(
            f"error: entry text is {len(ENTRY_TEXT)} chars, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    output_path = resolve_output(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Plain write (never mkstemp + os.replace, which leaves 0600 files
    # unreadable by a scorer running as a different uid), then chmod 644.
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(
        output_path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

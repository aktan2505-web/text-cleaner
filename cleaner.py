#!/usr/bin/env python3
"""Clean extra whitespace in plain-text files or standard input."""

import argparse
import re
import sys
from pathlib import Path


def clean_text(text: str) -> str:
    """Normalize line endings and whitespace while preserving paragraphs."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    cleaned_lines = []
    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line).strip()
        if not line and (not cleaned_lines or not cleaned_lines[-1]):
            continue
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Remove unnecessary spaces and repeated blank lines from text."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Input text file. Reads from standard input when omitted.",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Write cleaned text to this file instead of standard output.",
    )
    args = parser.parse_args()

    try:
        if args.input:
            content = Path(args.input).read_text(encoding="utf-8")
        else:
            content = sys.stdin.read()

        cleaned = clean_text(content)

        if args.output:
            Path(args.output).write_text(cleaned + "\n", encoding="utf-8")
        else:
            print(cleaned)

    except OSError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

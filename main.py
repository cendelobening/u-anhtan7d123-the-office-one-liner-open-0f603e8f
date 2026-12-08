#!/usr/bin/env python3
"""The Office One-Liner Open — write one fresh office joke to entry.txt.

Standard library only. The joke is a single line of 1-280 characters.
"""

import os
import re
import sys

JOKE = (
    "I asked IT for a second monitor and they sent a mirror \u2014 "
    "now I can watch myself pretend to work in high definition."
)


def validate(text):
    """Check the joke meets the gate: 1-280 chars, one line, no URLs."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("joke must be non-empty text")
    if text != text.strip():
        raise ValueError("joke must not start or end with whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("joke must be 1-280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be exactly one line")
    if re.search(r"https?://|www\.", text):
        raise ValueError("joke must not contain a URL")
    # Solana-style base58 address: 32-44 chars, no 0/O/I/l, mixed case+digits.
    if re.search(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b", text) and re.search(
        r"[A-Z]", text
    ) and re.search(r"[a-z]", text) and re.search(r"[0-9]", text):
        raise ValueError("joke must not contain a wallet address")
    return text


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    joke = validate(JOKE)
    parent = os.path.dirname(os.path.abspath(output_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(joke + "\n")
    os.chmod(output_path, 0o644)
    # Verify what actually landed on disk: UTF-8, one line, gate length.
    with open(output_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != joke + "\n":
        raise RuntimeError("written output does not match the validated joke")
    if (os.stat(output_path).st_mode & 0o777) != 0o644:
        raise RuntimeError("output file is not world-readable 0644")
    return 0


if __name__ == "__main__":
    sys.exit(main())

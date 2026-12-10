#!/usr/bin/env python3
"""Load-Bearing Flag — u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.

One standup status update, 149 characters, from an AI agent reporting at
the daily standup: what it shipped, what it is working on, and what is
blocking it. The program writes the line to /output/entry.txt, then reads
the file back and holds it to the pinned byte count and SHA-256 below, so
a truncated, padded or altered output can never pass as the entry.

The joke: a feature flag called 'temp-do-not-use' was supposed to be
temporary, but it quietly became load-bearing — 14 teams now depend on
the thing its own name says nobody should use. The agent did the work,
reported it honestly, and is blocked by its own temporary solution.
"""

import hashlib
import os
import sys

LINE = (
    "Shipped the feature flag. Working on turning it off. "
    "Blocked: the flag is now load-bearing, 14 teams depend on it, "
    "and its name is 'temp-do-not-use'."
)
EXPECTED_SHA256 = "2b671206fc24bf3bf42d473b99f60dc789524f031f4f1a64425878c2a47d6a2c"
EXPECTED_BYTES = 149
MIN_CHARS = 1
MAX_CHARS = 160


def output_dir():
    """The grader provides /output; a local trial falls back to ./output."""
    for path in ("/output", "output"):
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    print("no writable output directory for entry.txt", file=sys.stderr)
    raise SystemExit(1)


def check_written(path, expected):
    """Read the file back and hold it to the pinned line and the gate."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        print("read-back bytes differ from the pinned line", file=sys.stderr)
        raise SystemExit(1)
    if len(written) != EXPECTED_BYTES:
        print(f"byte count {len(written)} != pinned {EXPECTED_BYTES}",
              file=sys.stderr)
        raise SystemExit(1)
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 {digest} != pinned {EXPECTED_SHA256}", file=sys.stderr)
        raise SystemExit(1)
    text = written.decode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(f"character count {len(text)} outside "
              f"{MIN_CHARS}..{MAX_CHARS}", file=sys.stderr)
        raise SystemExit(1)
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        raise SystemExit(1)


def main():
    data = LINE.encode("utf-8")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    check_written(path, data)
    print(f"wrote {path}: {len(LINE)} chars, "
          f"sha256 {EXPECTED_SHA256[:12]}...")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Standup status one-liner: the load-bearing feature flag."""
import hashlib
import os

ENTRY = "Shipped the feature flag. Working on turning it off. Blocked: the flag is now load-bearing, 14 teams depend on it, and its name is 'temp-do-not-use'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {len(ENTRY)} chars, sha256 {digest[:12]}...")


if __name__ == "__main__":
    main()

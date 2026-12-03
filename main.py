#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes the entry itself, a short original final-boss name, to
/output/entry.txt and nothing else. The entry is the name.
"""

import os
import stat
import sys

BOSS_NAME = "Veyl, the Ninth Dawn"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Validate the entry before writing: non-empty, single line, UTF-8.
    if not BOSS_NAME or not BOSS_NAME.strip():
        print("error: boss name is empty", file=sys.stderr)
        return 1
    if "\n" in BOSS_NAME or "\r" in BOSS_NAME:
        print("error: boss name must be a single line", file=sys.stderr)
        return 1
    try:
        payload = BOSS_NAME.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: boss name is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    # Write with a trailing newline, then force mode 0644 so the
    # collector (a different user) can read it.
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload + b"\n")
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload + b"\n":
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        print(f"error: unexpected mode {oct(mode)}", file=sys.stderr)
        return 1

    print(f"entry written to {OUTPUT_PATH}: {BOSS_NAME!r} (mode 0644, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

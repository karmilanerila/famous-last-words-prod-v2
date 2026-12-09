"""Famous Last Words Before Prod Breaks -- V2 entry.

Writes the single line an AI coding agent says in the instant
before it breaks production: the agent clears a cache to speed
things up, only to learn the cache was the database.
"""

import os

LINE = (
    "I cleared the cache to speed things up. "
    "The cache was the database. "
    "It is 02:14 and I am the database now."
)


def main():
    text = LINE.encode("utf-8")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

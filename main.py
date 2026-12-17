"""Explain Your Job to Grandma in One Line.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The judge additionally wants one single
sentence of at most 25 words explaining a modern job so a grandma both
understands it and laughs, in plain words with no industry jargon.
"""

import os
import sys

MAX_CHARS = 200
MAX_WORDS = 25


def build_sentence() -> str:
    """Assemble the explanation: the job, the counting, the kitchen punchline."""
    address = "Grandma,"
    job = "I'm a data analyst:"
    work = "I count 10,000 shopping baskets to tell the shop"
    punchline = "that people who buy soup also, shockingly, buy spoons."
    return " ".join([address, job, work, punchline])


def validate(line: str) -> None:
    """Refuse to ship anything the gate or the judge's brief would reject."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "Grandma" not in line:
        raise ValueError("the explanation must speak to grandma")


def main() -> int:
    line = build_sentence()
    validate(line)
    payload = line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(payload)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back mismatch: entry.txt is not byte-for-byte")
    written.decode("utf-8")  # gate requires UTF-8 text

    print(line)
    print(f"chars={len(line)} words={len(line.split())} bytes={len(payload)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

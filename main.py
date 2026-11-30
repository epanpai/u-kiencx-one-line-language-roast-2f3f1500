#!/usr/bin/env python3
"""One-Line Language Roast — entry.

Writes exactly one roast line to /output/entry.txt (1-160 UTF-8 chars,
not only whitespace), as the sealed scorer's gate requires.
Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os

ENTRY = "TypeScript caught every bug at compile time except the one that mattered, which it waved through as any."

# Why this line: eight candidates were drafted and program-counted (see
# BUILD_LOG.md). This one won because the setup is a real TypeScript
# behaviour — the compiler catches type errors before runtime — and the
# sting turns the promise back on the language: its own escape hatch,
# `any`, lets the one bug that matters sail straight through. Every
# TypeScript dev recognises `any` on sight; the punch lands on the last
# two words; one sentence, one image, no recycled "JavaScript in a suit"
# or "types are erased at runtime" joke.


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 160 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    # The task requires a single line that sets up fast and lands with no
    # second sentence: exactly one sentence terminator, at the very end.
    assert sum(ENTRY.count(c) for c in ".!?") == 1, "entry must be one sentence"
    assert ENTRY.endswith("."), "entry must end with its single period"
    # The gate counts characters but the file must be valid UTF-8: prove
    # the entry round-trips through UTF-8 before anything is written.
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()

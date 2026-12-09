#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (exactly one sentence) to /output/entry.txt.
Stdlib only. Deterministic: same input -> same bytes every run.
Usage: python3 main.py [output_path]   (default: /output/entry.txt)
"""

import os
import sys

RULE = (
    "A test that has never failed proves nothing, so break it on purpose "
    "first: change the code until it goes red, then earn the green back."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    # Validation 1 — per-part structure of the rule, before writing.
    colon_parts = RULE.split(": ")
    assert len(colon_parts) == 2, "rule must split into 2 parts on ': '"
    comma_parts = RULE.split(", ")
    assert len(comma_parts) == 3, "rule must split into 3 parts on ', '"
    assert all(part for part in colon_parts + comma_parts), "no empty parts"
    assert len(RULE) == 135, "rule must be exactly 135 chars"
    assert RULE.count(".") == 1, "rule must contain exactly one period"
    # Validation 2 — single-line shape and byte length, before writing.
    assert "\n" not in RULE and "\r" not in RULE, "rule must be a single line"
    assert RULE == RULE.strip(), "rule must have no leading/trailing whitespace"
    assert len(RULE.encode("utf-8")) == 135, "rule must be exactly 135 bytes"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, nothing else.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()

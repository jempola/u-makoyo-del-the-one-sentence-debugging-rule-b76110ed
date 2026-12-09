#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — writes one debugging rule to
/output/entry.txt.

The rule targets the silent-success trap: a call that returns success
while nothing actually changed. Most debuggers trust the status code
and go hunting elsewhere; the rule flips that instinct — distrust the
success itself and verify the effect the call promised.
"""

import os

RULE = (
    "When a call returns success but nothing changed, treat the success "
    "as the bug: verify the effect it promised, not the status code it "
    "returned."
)


def main() -> None:
    # Self-check the gate before writing: 1-200 chars, non-whitespace,
    # exactly one sentence (one terminal period).
    line = RULE.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars"
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    # The rule must name a move, not just a slogan: it contains the
    # concrete verb the debugger applies the same day.
    assert "verify" in line, "rule must hand over a concrete move"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

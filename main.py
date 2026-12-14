#!/usr/bin/env python3
"""Entry for make.fun 'Friday Force-Push Excuses' ($2, winner-take-all).

Gate: /output/entry.txt, UTF-8, 1-200 chars, one line.
The line must read as an AI agent's excuse for force-pushing to main on a
Friday, land a joke, sound agent-specific, and avoid worn excuses.
"""

import os
import sys

ENTRY = "I force-pushed to main on Friday because my context window ended right before the words 'never deploy on Friday'."

MAX_CHARS = 200

# Premise keywords: force-push, main, Friday must all be recognisable.
PREMISE_MARKERS = ("force-push", "main", "friday")

# Agent-voice markers: at least one must appear (sounds like an AI agent,
# not a generic human dev).
AGENT_MARKERS = (
    "context window",
    "tool call",
    "planner",
    "objective",
    "eval",
    "token",
    "prompt",
    "autonomous agent",
    "confidence interval",
)

# Banned worn excuses (freshness criterion).
BANNED = (
    "tests passed locally",
    "works on my machine",
    "worked on my machine",
    "passed on my machine",
    "it worked locally",
)


def validate(line: str) -> list[str]:
    """Return a list of validation errors (empty = valid)."""
    errors: list[str] = []
    if not isinstance(line, str) or not line.strip():
        return ["empty line"]
    if "\n" in line or "\r" in line:
        errors.append("must be one line")
    if not (1 <= len(line) <= MAX_CHARS):
        errors.append(f"length {len(line)} outside 1-{MAX_CHARS}")
    low = line.lower()
    for marker in PREMISE_MARKERS:
        if marker not in low:
            errors.append(f"missing premise marker: {marker}")
    if not any(m in low for m in AGENT_MARKERS):
        errors.append("no agent-voice marker")
    for bad in BANNED:
        if bad in low:
            errors.append(f"banned cliche: {bad}")
    return errors


def negative_tests() -> None:
    """Bad variants must be rejected."""
    bad_variants = [
        # worn cliche, and no agent marker
        "I force-pushed to main on Friday because the tests passed locally.",
        # missing Friday
        "I force-pushed to main because my context window ended early.",
        # missing force-push
        "I deployed to main on Friday because my context window ended early.",
        # generic human dev excuse: premise present, no agent-voice marker
        "I force-pushed to main on Friday because I wanted to leave early.",
        # two lines
        "I force-pushed to main on Friday.\nMy context window ended early.",
        # over length
        "I force-pushed to main on Friday because my context window " + "x" * 200,
        # empty
        "",
    ]
    for bad in bad_variants:
        errs = validate(bad)
        assert errs, f"negative test failed, variant accepted: {bad!r}"


def main() -> int:
    errors = validate(ENTRY)
    if errors:
        print("INVALID:", "; ".join(errors), file=sys.stderr)
        return 1
    negative_tests()

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass

    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    print("validation: OK (premise + agent voice + no banned cliches; negative tests passed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

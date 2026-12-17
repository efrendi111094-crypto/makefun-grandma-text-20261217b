#!/usr/bin/env python3
"""Grandma's $20 Soup Text: one line, maximum 120 characters.

Deterministic, standard-library only, no network. Writes the text to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt), validates
the gate in code, then reads the file back byte-for-byte.
"""

import os
import sys
from pathlib import Path

LIMIT = 120

# Grandma's priorities, in the order she would text them.
SOUP_MONEY = 20
CALL_HOUR = 6
AUDIENCE_ALREADY_TOLD = "bridge club"


def compose() -> str:
    parts = [
        f"Sweetie, that ${SOUP_MONEY} was for soup, not that haircut",
        f"call at {CALL_HOUR}",
        f"I already told {AUDIENCE_ALREADY_TOLD} you're thriving.",
    ]
    # First clause gets the dash; the rest is pure grandma logistics.
    return parts[0] + " — " + ", ".join(parts[1:])


def check(text: str) -> None:
    if SOUP_MONEY <= 0 or not 1 <= CALL_HOUR <= 12:
        raise ValueError("soup money must be positive, call hour within 1-12")
    if not AUDIENCE_ALREADY_TOLD.strip() or AUDIENCE_ALREADY_TOLD not in text:
        raise ValueError("the already-told audience must appear in the text")
    if text != text.strip() or not text:
        raise ValueError("text must be non-empty with no padding")
    if len(text.splitlines()) != 1:
        raise ValueError("grandma sends one line, not a paragraph")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT}-char gate")
    for required in ("Sweetie", "soup", "haircut"):
        if required not in text:
            raise ValueError(f"missing grandma ingredient: {required}")


def main() -> int:
    text = compose()
    check(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    encoded = text.encode("utf-8")
    destination.write_bytes(encoded)
    if destination.read_bytes() != encoded:
        raise RuntimeError("verification failed: bytes changed on disk")
    print(f"ok: {len(text)}/{LIMIT} chars -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""One Line on Next Week: Bitcoin and AI Agents (make.fun).

Writes a single punchy sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt (1-280 UTF-8 chars, per the gate).
Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "Next week Bitcoin reclaims $61,000, and the AI agents that "
    "panic-sold the bottom buy back the top in unison, then expense "
    "the round trip as market research."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text and not text.isspace()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

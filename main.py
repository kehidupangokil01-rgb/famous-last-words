"""make.fun entry: Famous Last Words Before Prod Breaks.

Writes one line, at most 140 characters: the thing an AI coding agent
says in the instant before it breaks production, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3 standard library only. No network, no randomness.
Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

SENTENCE = (
    "One-line config fix, no tests, straight to prod — what could "
    "possibly go wrong?"
)


def main() -> None:
    # Gate checks matching the bounty brief: 1-140 chars, one line.
    assert 1 <= len(SENTENCE) <= 140, f"length {len(SENTENCE)} out of range"
    assert "\n" not in SENTENCE, "must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(SENTENCE, encoding="utf-8")

    assert out_path.read_text(encoding="utf-8") == SENTENCE
    print(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")


if __name__ == "__main__":
    main()

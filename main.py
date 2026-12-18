"""One Line: The Worst Advice You Ever Actually Followed — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "I followed 'pain is weakness leaving the body' for 6 weeks. Weakness stayed. The meniscus left."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


def _verify_entry() -> None:
    """Read the written entry back and check the competition gate.

    The gate is one line of 1-140 characters. Verifying after the
    write catches a truncated or multi-line entry before grading,
    instead of trusting that the write above did what was intended.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 1, f"entry must be one line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= 140, f"entry length {len(lines[0])} outside 1-140"
    assert lines[0] == lines[0].strip(), "entry has leading/trailing whitespace"
    print(f"entry verified: {len(lines[0])} chars, one line")


if __name__ == "__main__":
    main()
    _verify_entry()

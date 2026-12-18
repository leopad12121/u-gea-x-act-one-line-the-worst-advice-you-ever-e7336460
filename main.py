"""One Line: The Worst Advice You Ever Actually Followed — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "I followed 'pain is weakness leaving the body' for 6 weeks. Weakness stayed. The meniscus left."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

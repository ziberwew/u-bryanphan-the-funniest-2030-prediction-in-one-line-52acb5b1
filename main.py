"""One-line 2030 prediction entry.

Chosen from 54 candidates for the three-step escalation: the smart
dog door knows the dog, then the neighbour's cat, then one very
confident raccoon who has put himself on a regular schedule.
Standard library only; writes a single line to entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "In 2030, our smart dog door will recognize the dog, "
    "the neighbor's cat, and one very confident raccoon "
    "on a regular schedule."
)


def main():
    assert len(LINE) <= 160, "one line, under the 160-char gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

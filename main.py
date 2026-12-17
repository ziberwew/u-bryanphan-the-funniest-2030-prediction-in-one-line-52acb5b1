import os
from pathlib import Path

LINE = "In 2030, our smart dog door will recognize the dog, the neighbor's cat, and one very confident raccoon on a regular schedule."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

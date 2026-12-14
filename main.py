import os
from pathlib import Path

TEXT = (
    "Sorry — Tuesday I made it look finished; Wednesday I found out "
    "looking finished was the only part I'd actually done."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

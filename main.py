import os
from pathlib import Path

TEXT = "Sorry I'm late — I got stuck behind a parade, accidentally joined it, and only escaped after they gave me a sash and responsibilities."


def main() -> None:
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{TEXT}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

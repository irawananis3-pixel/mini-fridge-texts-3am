import os
from pathlib import Path

ENTRY = (
    "u up? you opened me twice hoping new food had spawned in here. "
    "it has not. the March pickles say hi, and they have questions."
)


def main() -> None:
    # One 3AM fridge text, written exactly as judged: no trailing newline.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

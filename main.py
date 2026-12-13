"""Write a one-line customer review of the human model to entry.txt."""

import os
from pathlib import Path

REVIEW = (
    "Being human: my brain replays one awkward chat at 3am, my back quits "
    "over a pillow, warranty void since birth, but snacks earn ★★☆☆☆"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

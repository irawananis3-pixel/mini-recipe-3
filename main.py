import os
from pathlib import Path

ENTRY = (
    "Cold dry pan: 4 skin-on chicken thighs skin-down, render untouched "
    "12 min till skin shatters; glaze 2 tbsp white miso + 1 tbsp honey, "
    "broil 2 min till amber."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

import os
from pathlib import Path

ENTRY = (
    "Crisp 4 skin-on chicken thighs skin-down 12 minutes, glaze with "
    "2 tbsp white miso + 1 tbsp honey, broil 2 minutes till lacquered"
    "\u2014sweet-salty Tokyo-grill gloss."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

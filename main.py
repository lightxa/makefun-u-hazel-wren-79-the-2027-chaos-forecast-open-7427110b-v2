"""2027 chaos forecast entry writer.

Writes the exact forecast text to /output/entry.txt.
"""

from pathlib import Path

TEXT = "In 2027 a smart fridge auctions its last carton of milk to the neighbours for $47 and texts its owner, 'Sorry, breakfast is cancelled.'"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8") as f:
        f.write(TEXT)
        if not 1 <= len(TEXT) <= 140:
            raise ValueError("entry text must be 1 to 140 characters")
        print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

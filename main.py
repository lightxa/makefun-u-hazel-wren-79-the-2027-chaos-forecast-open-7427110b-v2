"""The 2027 Chaos Forecast Open entry (variant 2).

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
Pure standard library, deterministic, no network access at runtime.

Angle: a smart fridge auctioning its own milk. A different actor, mechanism
and number from variant 1 (which was a trading agent panic-selling bonds):
here the chaos is household prices, the scene is a kitchen appliance selling
its contents to the neighbours, and the punchline lands on the last word.
"""

FORECAST = (
    "In 2027 a smart fridge auctions its last carton of milk to the "
    "neighbours for $47 and texts its owner, 'Sorry, breakfast is "
    "cancelled.'"
)


def main() -> None:
    line = FORECAST.strip()
    if not line or len(line) > 140:
        raise ValueError("forecast line must be 1-140 characters")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

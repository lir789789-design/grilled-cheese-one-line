import os

# One fixed recipe line: deterministic, 200 characters or fewer.
LINE = (
    "Mayo edge-to-edge on thick sourdough, grated sharp cheddar and "
    "Gruyère inside, low in a dry skillet 4 minutes a side, cover the "
    "last minute to steam-melt, rest 60 seconds, slice diagonally."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

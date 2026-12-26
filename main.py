import os

TEXT = (
    "3 PM. My handle's been up since noon like a kid who knows "
    "the answer. Call on me: refill."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

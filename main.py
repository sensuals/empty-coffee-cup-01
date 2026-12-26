import os

TEXT = (
    "3 PM. I have been empty since noon, holding your pens' hopes "
    "and exactly no coffee. One refill and I forgive the whole desk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

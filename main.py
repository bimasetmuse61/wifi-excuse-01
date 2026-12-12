import os

LINE = (
    "Sorry, I didn't drop you — your 23 devices held an emergency vote, "
    "my orange light counted the ballots, and you lost unanimously."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

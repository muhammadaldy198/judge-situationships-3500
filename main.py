from pathlib import Path

# A name for the group chat.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        "me, the judge, and his 3,500 other situationships\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

"""One honest line from a wallet the day after payday."""

import os

LINE = (
    "Yesterday I was fat with payday; today I'm holding a $4.37 receipt, "
    "a loyalty card with 2 stamps, and the memory of your $86 'one drink' "
    "round at Murphy's."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

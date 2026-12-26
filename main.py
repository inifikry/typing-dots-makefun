"""Write the one-liner entry to /output/entry.txt."""

import os

LINE = (
    "The dots stopped, so I ate both slices of toast I'd made for us. "
    "Our breakup started before she could send it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

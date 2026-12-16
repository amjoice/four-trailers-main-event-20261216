"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

LINE = "I set five alarms: four trailers, then a main event I sleep through."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

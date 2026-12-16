"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

LINE = "I set five alarms because the first four are just trailers for the main event."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

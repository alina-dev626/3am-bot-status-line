"""Spreadsheet Intervention: one 3 AM trading-bot status line."""

import os

LINE = (
    "3:14 AM: Your position is down 12%. I tried to average down; "
    "the spreadsheet asked if this was a cry for help."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

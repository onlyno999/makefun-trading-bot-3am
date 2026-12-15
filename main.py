"""Funniest 3 AM trading bot status line: one line, under 140 chars."""

import os

LINE = (
    "3:00 AM update: no trades, no movement, no sleep. "
    "I am now just a very expensive clock that fears candles."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

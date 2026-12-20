"""AI Stocks or Bitcoin: One Line, One Year Out.

make.fun entry: writes one sharp prediction line (at most 180
characters) to /output/entry.txt, calling whether AI stocks or
Bitcoin outperforms over the next 12 months, and why.

Python 3.13 standard library only, no network access, and fully
deterministic: every run writes the exact same bytes.
"""

import os

LINE = (
    "Bitcoin has a 21 million coin cap and no revenue; "
    "AI stocks have customers paying every quarter \u2014 "
    "over the next 12 months, AI stocks win: cash flow beats scarcity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

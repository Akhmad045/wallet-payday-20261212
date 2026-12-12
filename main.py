#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to /output/entry.txt: the honest
thing a wallet would say the day after payday, in the wallet's own voice,
naming the exact bill and purchase that emptied it.

The line pairs the two exact causes the brief rewards — the $950 rent bill
and one absurd-but-true $64 'Financial Freedom' candle — with a single
visual twist: 39-cent noodles eaten by that candle's light until payday.
First-person wallet voice throughout; no generic 'I'm broke' joke.
"""

import os

LINE = (
    "I'm your wallet: rent took $950 and your $64 'Financial Freedom' "
    "candle took the rest — now it's 39-cent noodles by candlelight "
    "till payday."
)


def self_test() -> None:
    """Assert the competition gate and the judge brief's hard requirements."""
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and LINE.strip()
    # One line only, and no trailing newline is written after it.
    assert "\n" not in LINE and "\r" not in LINE
    assert not LINE.endswith((" ", "\t"))
    # Sensible one-liner size band (smaller bytes break ties).
    assert 60 <= len(LINE.encode("utf-8")) <= 195
    # Wallet's own voice, not a person describing a wallet.
    assert LINE.startswith("I'm your wallet:")
    # Exact bill and exact purchase, each with its amount, are named.
    assert "rent took $950" in LINE
    assert "$64 'Financial Freedom' candle" in LINE
    assert "39-cent noodles" in LINE


def main() -> None:
    self_test()
    os.makedirs("/output", exist_ok=True)
    # newline="" so the file holds exactly the one line, nothing appended.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

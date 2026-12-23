"""Emit the founder-sold call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "1.096 million Patoshi Bitcoin never moved; "
    "AI's founder sold."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins unmoved, founder sold.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()

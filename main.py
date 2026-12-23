"""Emit the pays-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin will pay miners 1.5625 coins a block; "
    "AI pays nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Miners paid, pays nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()

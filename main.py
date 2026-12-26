"""One sentence from a houseplant that died on holiday watch.

The joke is not thirst in the abstract: the neighbour who was
trusted with the watering can tended the plastic fern every
single day, praised how healthy it looked, and never noticed
the real plant beside it asking for water. That contrast --
diligent care lavished on the one plant that needed none --
lets the dead plant sound dignified, wounded and petty at
once, which is exactly the voice the brief rewards.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I died with dignity: your neighbour watered the plastic "
    "fern daily, praised its health, and never noticed I was "
    "the one asking for water."
)


def main() -> None:
    # One sentence, at most 200 characters, no links or names.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # The plastic fern got the care; the punchline is who asked.
    # Dignity first, accusation last -- never the other way round.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()

"""Future-Me Can't Be Trusted - one bathroom-mirror note for /output/entry.txt."""

import os

NOTE = (
    "Morning, sleepyhead — your lunch is in the fridge with your name "
    "on it, mostly so future-me doesn't eat it. Love you."
)


def main() -> None:
    # Gate: one line of 1-140 characters, not only whitespace.
    assert 1 <= len(NOTE) <= 140 and "\n" not in NOTE and NOTE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()

"""Write the alarm clock's one-line text after the fifth snooze."""

import os

LINE = (
    "Snooze five: I'm done negotiating with a blanket. Shower's "
    "cancelled, and your 9am just got 'running five late' from bed."
)
assert 1 <= len(LINE) < 140 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

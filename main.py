"""The Honest Excuse: one line for the boss, written to /output/entry.txt."""

import os

LINE = (
    "Honestly, I spent Monday renaming it final_v2_REAL, Tuesday in a "
    "meeting about the deadline, and Friday watching the deadline become "
    "the only thing on this project that shipped on time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

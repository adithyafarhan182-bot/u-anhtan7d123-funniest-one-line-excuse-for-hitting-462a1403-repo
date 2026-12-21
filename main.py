"""Write the one-line snooze excuse for the make.fun judge."""

import os

ENTRY = (
    "Please, alarm, five more minutes — I already got up, showered, "
    "and made breakfast in my dream, and I refuse to do today twice."
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, never blank.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

"""Entry for The One-Sentence Office Joke-Off.

Exactly one sentence, under 200 characters: one original joke
about office life. The program validates the gate and writes the
sentence to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "Every morning, eight of us spend fifteen minutes taking turns "
    "saying 'no blockers' to the one problem that has blocked us "
    "since March."
)


def build_entry() -> str:
    """Return the office joke: one sentence, one meeting, one lie.

    Revised draft: "Every morning" sets the ritual, "the one
    problem" names the lie instead of "a problem" hiding it.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one sentence, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) < MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.endswith("."), "entry must end its one sentence"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()

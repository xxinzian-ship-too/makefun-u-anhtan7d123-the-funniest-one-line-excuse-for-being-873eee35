"""The Funniest One-Line Excuse for Being Late to Work.

The excuse blames the cat, which is both believable and impossible to
disprove: the keys ended up in the water bowl, so the narrator arrived
late, damp, and smelling of tuna and defeat.  Each adjective escalates
the humiliation.  This script checks the line against the bounty gate
and writes it to ``entry.txt`` in the same directory as this file.
"""

from pathlib import Path

# The exact submission line, with the cat as the named culprit.
LATE_EXCUSE = (
    "My cat hid my keys in her water bowl, so I arrived late, damp, "
    "and smelling faintly of tuna and defeat."
)

# Bounty gate: one line, at most 140 characters.
CHARACTER_CAP = 140
EXPECTED_LINES = 1

# Culprit, hiding place and consequences that must not be edited away.
REQUIRED_DETAILS = (
    "My cat hid my keys",
    "water bowl",
    "arrived late",
    "tuna and defeat",
)


def count_physical_lines(text: str) -> int:
    """Count lines in the text; empty text has none."""
    return text.count("\n") + 1 if text else 0


def assert_length_ok(text: str) -> None:
    """Fail if the excuse is empty or longer than the cap allows."""
    if not text.strip():
        raise ValueError("excuse is empty")
    if len(text) > CHARACTER_CAP:
        raise ValueError(
            f"excuse is {len(text)} chars, cap is {CHARACTER_CAP}"
        )


def assert_shape_ok(text: str) -> None:
    """One line only, with no stray padding or double spaces."""
    if count_physical_lines(text) != EXPECTED_LINES:
        raise ValueError("excuse must be exactly one line")
    if text != text.strip():
        raise ValueError("excuse has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("excuse contains a double space")


def assert_details_ok(text: str) -> None:
    """Make sure the cat, the bowl and the tuna all survive."""
    missing = [item for item in REQUIRED_DETAILS if item not in text]
    if missing:
        raise ValueError(f"excuse is missing details: {missing}")


def validate_excuse(text: str) -> str:
    """Apply the full gate and return the excuse unchanged."""
    assert_length_ok(text)
    assert_shape_ok(text)
    assert_details_ok(text)
    return text


def entry_path() -> Path:
    """Locate ``entry.txt`` next to this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    excuse = validate_excuse(LATE_EXCUSE)
    target = entry_path()
    target.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)
    print(f"wrote {target} ({len(excuse)}/{CHARACTER_CAP} chars, 1 line)")


if __name__ == "__main__":
    main()

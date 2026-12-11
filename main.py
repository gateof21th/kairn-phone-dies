"""Phone Dies at 1%: One-Line Joke Contest entry.

The joke takes a sideways angle on the familiar 1% panic: instead of
the charger sprint or the goodbye text, the owner's own panic face
becomes the problem. Between 2% and 1% the wide eyes and clenched jaw
age them visibly, so the phone that knows their face best stops
recognizing it. The turn lands in one breath, and the joke is on the
owner, not the phone.

Running this module writes the single line to /output/entry.txt.
"""

from pathlib import Path

# Competition contract: exactly one line, at most 140 characters.
MAX_CHARACTERS = 140
OUTPUT_PATH = Path("/output/entry.txt")

LINE = "At 1%, my phone's Face ID stops recognizing me — fair, panic aged me nine years since 2%."


def validate(line: str) -> None:
    """Enforce the one-line, length-capped entry contract."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARACTERS}"
        )


def self_check(line: str) -> None:
    """Guard the joke's beats, not just the formal contract.

    Both battery percentages carry the setup and the turn, the line
    must not waste characters on padding, and the deadpan final
    full stop is part of the timing.
    """
    assert "1%" in line and "2%" in line, "both battery beats required"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert line.endswith("."), "punchline ends with a full stop"
    assert "  " not in line, "single spacing only"


def write_entry(line: str, path: Path = OUTPUT_PATH) -> None:
    """Write the validated line, with one trailing newline, to path."""
    validate(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    self_check(LINE)
    write_entry(LINE)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()

"""Write one line about a phone dying at 1% to /output/entry.txt."""
from pathlib import Path

LINE = "At 1%, my dying phone's Face ID stops recognizing me — fair, panic has aged me nine years since 2%."

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_CHARS = 140
LINE = "I'm at 3%, so please don't resuscitate me with that bent gas-station cable—just let me die with dignity."
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry text must be a single line.")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(cleaned)}")
    cleaned.encode("utf-8")
    return cleaned


def write_entry(text: str, output_path: Path = OUTPUT_PATH) -> Path:
    entry = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(entry, encoding="utf-8")
    os.replace(tmp_path, output_path)
    written = output_path.read_text(encoding="utf-8")
    if written != entry:
        raise RuntimeError("Written entry failed round-trip verification.")
    return output_path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()

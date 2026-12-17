"""Write the one group-chat reply that ends the argument."""

from pathlib import Path

ENTRY = "Nobody’s changing their mind — we’re just auditioning for who gets blamed later."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25


def validate(entry: str) -> None:
    words = entry.split()
    if not words:
        raise ValueError("Entry must not be empty.")
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"Entry has {len(words)} words; the limit is {MAX_WORDS}."
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single reply on one line.")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

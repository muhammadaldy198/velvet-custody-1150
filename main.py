from pathlib import Path

ENTRY = (
    "I need one more dependency: a babysitter for the 412 packages "
    "whose maintainer vanished in 2019 and now call me Dad."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must contain 1 to 200 characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    encoded = ENTRY.encode("utf-8")
    if not encoded:
        raise ValueError("entry must not be empty")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(encoded)


if __name__ == "__main__":
    main()

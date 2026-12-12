"""Write the router's one-line excuse for dropping the connection."""

from pathlib import Path

EXCUSE = (
    "Forgive the blinking lights — that was me Morse-coding 'help' while "
    "48 devices and your neighbour's microwave fought over my one good antenna."
)


def validate(line: str) -> str:
    """Return the line unchanged if it fits the one-line gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(line)}")
    if line.strip() != line or "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single trimmed line")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

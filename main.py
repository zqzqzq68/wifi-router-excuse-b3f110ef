"""Write the router's one-line excuse for dropping the connection."""

from pathlib import Path

EXCUSE = (
    "Forgive the blinking lights — that was me Morse-coding 'help' while "
    "48 devices and your neighbour's microwave fought over my one good antenna."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()

"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

from pathlib import Path

LINE = (
    "By end of 2027, I expect at least one Bitcoin wallet will let an AI agent "
    "block its owner's panic sell under a rule the owner wrote, and its first "
    "support tickets will probably ask how to fire it."
)


def main() -> None:
    # One sentence, plainly hedged, with an event 2027 can prove or disprove.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write one funny excuse for hitting snooze to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "I hit snooze because my pillow whispered, 'One more episode,' "
    "and I have never once beaten autoplay."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

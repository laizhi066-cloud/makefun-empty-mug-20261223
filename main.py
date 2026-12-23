# A desk mug, empty since noon, texts its owner at 3 p.m.
# The handle is keeping records and preparing a complaint.
import os

ENTRY = (
    "3 p.m. text: you promised 'one more coffee' at noon. "
    "I have been dry for 3 hours and my handle is filing a complaint."
)
MAX_CHARS = 160


def validate(text: str) -> None:
    if text.count("\n"):
        raise ValueError("one line only")
    if len(text) > MAX_CHARS:
        raise ValueError("over the character limit")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(len(ENTRY), "chars written")


if __name__ == "__main__":
    main()

# An empty desk mug texts its owner at 3 p.m. begging for a refill.
# Dry since noon; the handle has started keeping records.
import os

LINE = "3 p.m. text: you promised 'one more coffee' at noon. I have been dry for 3 hours and my handle is filing a complaint."
LIMIT = 160

def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

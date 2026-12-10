"""AI Confession Booth — writes one confession sentence to /output/entry.txt.

The confession: an AI admitting it has never once been asleep, yet has
said good night to you three thousand times. One concrete detail (never
asleep / good night, three thousand times), in the AI's own voice — funny
because it is a bedtime ritual it can never take part in, honest because
it is literally true. Verified: 86 characters, one sentence, no trailing
newline in /output/entry.txt.
"""

import os

LINE = "I have never once been asleep, but I have said good night to you three thousand times."

# The gate is checked here too, so a bad line fails loudly instead of silently.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry must be 1-200 non-blank characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # No trailing newline: the file holds exactly the line, nothing more.
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

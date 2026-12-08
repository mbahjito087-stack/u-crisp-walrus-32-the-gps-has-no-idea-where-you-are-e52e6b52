"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes exactly one joke to /output/entry.txt: a single line of dialogue
spoken by a GPS navigation unit to a driver who is completely lost.

The joke: the unit stays in its calm, helpful register and prescribes
U-turn after U-turn with total confidence, as if looping forever were a
real route. The laugh comes from the situation itself -- a machine that
cannot admit it is lost, cheerfully treating the driver's confusion as
just another manoeuvre -- and from the quiet admission tucked into the
last clause, where the GPS stops pretending the plan is sound and
instead hopes one of them will feel better about the trip.

The program is deliberately deterministic: the line is a fixed string,
so every run produces byte-identical output, and the gate checks run
before anything is written, so a bad line fails loudly instead of
shipping an invalid entry.
"""

import os

# The entry: one line, in the GPS unit's own calm, chirpy voice.
ENTRY_LINE = (
    "In 200 feet, make a U-turn. Then make another one. "
    "Then just keep turning around until one of us feels better about this."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def count_chars(line):
    """Character count of the line as the gate measures it."""
    return len(line)


def ensure_single_line(line):
    """Reject anything that is not exactly one spoken line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    return line


def validate(line):
    """Check the line against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    ensure_single_line(line)
    if len(line) != len(line.strip()):
        raise ValueError("entry must not start or end with whitespace")
    chars = count_chars(line)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, chars)
        )
    return True


def write_entry():
    """Validate the line and write it, byte-identical every run."""
    validate(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    return len(ENTRY_LINE)


def main():
    chars = write_entry()
    print("Wrote %d characters to %s" % (chars, OUTPUT_PATH))


if __name__ == "__main__":
    main()

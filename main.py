"""Your Game Character's One-Line Yelp Review of How You Play.

The reviewer is Lydia, the Skyrim housecarl whose famous line about
being sworn to carry the player's burdens every Skyrim player knows.
The joke turns that oath into a workplace grievance: consent to carry
burdens was never consent to haul 400 cheese wheels, the classic
hoarding-player inventory dump. The closing line pays off both the
two-star rating and the burden gag at once: the missing second star
is itself buried in her inventory, right next to the cheese.

This program has no network access and no inputs. It writes exactly
one line, the review below, to /output/entry.txt.
"""

from pathlib import Path

# The entry: a two-star Yelp review in Lydia's voice. The star row,
# the quoted oath, the cheese wheels, and the inventory punchline all
# have to survive in a single line, so the text is kept verbatim here
# and validated before it is written.
ENTRY = "★★☆☆☆ Lydia here: 'I am sworn to carry your burdens' was not consent to haul 400 cheese wheels across Skyrim. Two stars—the second is in my inventory with the cheese."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
NEWLINE = chr(10)


def validate(entry):
    """Fail loudly if the entry ever stops being one clean line."""
    if NEWLINE in entry or chr(13) in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) != 166:
        raise ValueError("entry length changed: " + str(len(entry)))
    if not entry.startswith("★★☆☆☆ "):
        raise ValueError("entry must open with its two-star rating")
    return entry


def write_entry(entry):
    """Write the validated entry plus one trailing newline."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(entry + NEWLINE, encoding="utf-8")


def main():
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()

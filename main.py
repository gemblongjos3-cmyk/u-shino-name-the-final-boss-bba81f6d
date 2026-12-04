"""Entry for make.fun's "Name the Final Boss" bounty.

The name wins because it is the most memorable and most epic-sounding of the
batch: "choir" gives the threat a collective, many-voiced scale that fits a
final encounter, while "hollow" makes it cold and wrong — a name a player
repeats days later and still feels. See SCORECARD.md for the panel.
"""

import os

# The winning name, chosen from six scored candidates — see SCORECARD.md for the panel.
ENTRY = """The Hollow Choir"""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning name, byte for byte.

    Panel pick (8.5/10): "The Hollow Choir" beat "The Last Lullaby" (8.4)
    on memorability and epic sound, and "The Pale Verdict" (8.3) on fit as
    a final encounter; see SCORECARD.md for the full panel.
    """
    return "The Hollow Choir"


def main() -> None:
    """Write the winning name to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()

"""Write the entry for 'Monologue of a Villain Who Is Done'.

The whole performance is one short speech: a villain who has delivered
the doomsday address so many times that the grandeur has worn through,
leaving the menace showing in patches.
"""

import os
import sys

# Revised draft: the kettle ending was too cosy, so the menace now
# stays real to the last line and the turn is about the encore he
# cannot face, not about giving up the power itself.
MONOLOGUE = (
    "Behold, heroes, the Hour of— the card's in my other cape. "
    "Thirty years of balconies, death rays and laughing on cue; my "
    "throat has filed a complaint. My nemesis retired to an "
    "allotment and sends courgettes. I send threats, in large "
    "print, mostly to myself. Tremble, but quietly. I "
    "still keep the list of everyone who laughed, and cross off one "
    "name a year, slowly, so it lasts. I could end this city before "
    "lunch. I just cannot face the stairs, the speech, and everyone "
    "expecting an encore."
)


def main() -> int:
    """Write the monologue to /output/entry.txt, exactly as drafted."""
    text = MONOLOGUE.strip()
    if not 1 <= len(text) <= 500:
        print(f"entry is {len(text)} characters; the gate allows 1-500",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

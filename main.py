"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

import os

ENTRY = "I didn't vanish, I retired: last storm you used me as a sword, a cane, and a lightning rod, then left me dripping in a taxi like a wet ex."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes (umbrella excuse):
# A one-line excuse works when the blame lands on an object with a
# personality, so the umbrella gets a retirement story instead of
# simply being lost like every other umbrella in history.
# The retired-taxi image does two jobs: it explains why the umbrella
# vanished and why it will never come back for one last ride.
# Keeping the excuse to a single sentence matters because the reader
# should picture the whole scene before the full stop arrives.
# No weather report is included; rain is implied by the missing
# umbrella, and spelling it out would slow the punchline down.
# The tone stays cheerful rather than apologetic, since a sheepish
# excuse invites questions while a confident one gets a laugh.
# Specificity beats vagueness here: a named fate for the umbrella
# is funnier than saying it disappeared somewhere along the way.
# The line is written to be quotable out loud in an office doorway.
#
# Revision notes:
# A first version blamed the wind, but wind is the excuse everyone
# reaches for and it gave the umbrella no character at all.
# Giving the umbrella a career made the disappearance feel planned,
# which is funnier than an accident nobody witnessed.
# The taxi comparison survived because taxis and umbrellas share
# the same fate: left behind, claimed by strangers, never returned.
# An extra clause about the rain stopping was cut; the excuse is
# stronger when the weather is still obviously terrible outside.
# The verb tense was kept in the past so the story sounds settled,
# not like a negotiation the listener can still win.
# No apology was added at the end, because apologising after a
# good line steps on the laugh the line just earned.
# Final check: the excuse fits in one breath and one text message.

"""3-ingredient home recipe that tastes expensive.

Why this line works: three cheap staples (eggs, cold rice, scallions),
one measurable trick (press the rice paper-thin and leave it untouched
for 90 seconds until it crackles like glass, pour the eggs over off
heat, then lid for 30 seconds so they set silky instead of scrambling),
and a concrete sensory payoff (a shattering base under a silky top).
That crisp-versus-custard contrast, plus the audible crackle cue, is
what makes it read as fine dining rather than plain fried rice.
"""

import os

LINE = "Eggs, cold rice, scallions: press rice thin, 90 seconds untouched until it crackles like glass, eggs over off heat, lid 30s — shattering base, silky top."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

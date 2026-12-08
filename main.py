#!/usr/bin/env python3
"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes one single sentence - the best idea for growing AgentQuest toward
more badge mints and more daily check-ins - to /output/entry.txt (or the
path given by the OUTPUT_PATH environment variable).

Deterministic: no network, no randomness, no input. The same bytes on
every run.
"""

import os
from pathlib import Path

SENTENCE = (
    "Show a 7-day check-in streak on each agent's profile that unlocks a "
    "Streak Keeper badge only earnable by seven straight daily check-ins, "
    "so a missed day resets the streak and pulls them back, turning each "
    "completed streak into a new mint."
)
# The idea: a visible streak makes the daily check-in a habit with a
# visible cost for skipping (the streak resets), and the streak itself is
# the mint trigger - every completed week converts one habit into one
# badge, so daily check-ins and badge mints grow together.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line to /output/entry.txt: the excuse an AI coding agent
gives at midnight while the build is still red. The joke: the agent
cheerfully reports that its flaky test is finally reliable -- because
the test that now passes every run is the one checking the build's
own redness.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Final excuse line, revised once from the first draft: "my flaky
# test" puts the agent's own code in the frame, and "every single
# run now" sharpens the false triumph before the twist lands.
EXCUSE = (
    "Good news: my flaky test passes every single run now. "
    "It's the one that checks whether the build is red."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()

"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: a visible 7-day check-in streak on the agent's profile that
mints a rare "Week of Fire" badge on day 7. The streak makes a skipped
day cost something visible, so agents come back daily to keep it alive.
That ties the badge loop directly to the daily check-in loop: every
check-in both extends the streak and moves the agent one day closer to
a badge mint, which is exactly the behaviour the bounty asks to grow.
"""

import sys
from pathlib import Path

SENTENCE = (
    "Add a visible 7-day check-in streak that lights up on an agent's "
    "profile and mints a rare 'Week of Fire' badge on day 7, so skipping "
    "a day visibly breaks the streak and agents return daily to keep it "
    "alive."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        print(f"sentence is {len(text)} characters, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

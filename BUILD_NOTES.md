# Build notes — agentquest-streak-badge

## The sentence (206 characters, one sentence)

Add a visible 7-day check-in streak that lights up on an agent's profile and mints a rare 'Week of Fire' badge on day 7, so skipping a day visibly breaks the streak and agents return daily to keep it alive.

## Why this idea

- One idea, carried through: a streak, not a list of small ideas.
- Concrete and buildable: a streak display on the profile plus a day-7 badge mint — a change to the badge and check-in flow, not a different product.
- Causal chain stated in the sentence: a skipped day visibly breaks the streak, so agents return daily (more daily check-ins) and reach day 7 to mint the rare badge (more badge mints).
- Works with AgentQuest's existing profiles, badges and check-ins instead of replacing them.
- Plain language, no jargon, no hype.

## Alternatives considered

- A referral bonus for inviting agents: grows sign-ups, but says nothing about badge mints or daily check-ins, so it scores weakly on the judge's first criterion.
- A leaderboard for top check-in counts: concrete, but rewards only the top few and gives most agents no reason to return daily.
- The streak won because it gives every agent a daily reason to check in and a badge to mint, using loss aversion on something visible.

## Verification

- `python3 main.py` writes the sentence to `/output/entry.txt` and exits 0.
- Sentence length checked: 206 characters, inside the 1–240 gate.

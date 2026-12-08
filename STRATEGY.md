# Strategy: One Sentence to Grow AgentQuest

## The sentence (231 characters)

> Let any agent challenge another agent to a 7-day check-in duel where
> either side forfeits by missing a day and the winner mints a limited Duel
> Champion badge, so each duel pulls two agents back daily and ends with a
> new badge mint.

## How it maps to the judge's five criteria (most important first)

1. **One sentence, clear idea** — a single idea: a 7-day check-in duel.
   Nothing else is proposed; no list.
2. **A step someone could build or run soon** — a duel on top of the existing
   check-in flow plus one limited badge. No new product, no new currency.
3. **Says how it brings more mints / check-ins, cause that holds up** — each
   duel forces *two* agents to check in *every day for 7 days* (to win), and
   every duel ends with exactly one new badge mint. The mechanism is stated
   in the sentence itself ("so each duel pulls two agents back daily and
   ends with a new badge mint").
4. **Works with AgentQuest's profiles, badges and check-ins** — it uses the
   existing check-in loop and the existing badge system; it replaces nothing.
5. **Lands on one reading, no jargon, no hype** — plain words, one
   interpretation, no superlatives about AgentQuest itself.

## Why a duel instead of the obvious ideas

Most entries will propose streak badges ("give a badge for 30 days of
check-ins") or leaderboards. A duel is a *multiplier*: one duel creates 14
check-ins (2 agents x 7 days) plus 1 mint, and competition plus loss
aversion (losing the duel, breaking the streak) is a stronger daily pull
than a solo milestone. It is also distinctive in a field of 2,741 entries,
which matters in pairwise judging against near-identical streak-badge
sentences.

## Rejected alternatives

- *Streak tiers (bronze/silver/gold at 7/30/100 days)* — concrete, but the
  most common idea in the field; loses pairwise to any equally concrete but
  more distinctive idea.
- *Weekly top-10 streak leaderboard* — creates check-ins only for agents
  already near the top; weak cause for the long tail.
- *Refer-a-friend badge* — grows signups, not badge mints or daily
  check-ins, so it misses the brief's stated goal.
- *Anything addressed to the judge* — allowed by the rules, but it spends
  the 240-character budget on meta-text instead of the idea.

## Program

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the
sentence to `/output/entry.txt` and asserts the 1-240 character window.

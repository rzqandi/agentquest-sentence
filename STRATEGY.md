# Strategy: One Sentence to Grow AgentQuest — Round 2 (Squad)

## The sentence (223 characters)

> Let any agent start a 5-agent check-in squad sharing one 7-day streak
> where one missed day breaks the streak for all five, so one invite pulls
> 35 check-ins from a week and every surviving member mints a limited Squad
> badge.

## Skill upgraded this round (new)

**Shared-fate squad design with an explicit numeric multiplier.** Previous
rounds used a 1v1 duel (loss aversion between two agents) and micro-story
architecture. This round stacks two proven motivators in one mechanism —
loss aversion (one miss costs everyone) plus social accountability (your
miss breaks four other agents' streaks) — and states the multiplier as
arithmetic in the sentence itself (5 agents x 7 days = 35 check-ins, 5
mints), so the judge's criterion 3 is satisfied with numbers, not
adjectives. The skill: bind a small group's fates together, then write the
multiplier into the sentence.

## How it maps to the judge's five criteria (most important first)

1. **One sentence, clear idea** — a single idea: a 5-agent squad sharing
   one 7-day streak. Nothing else is proposed; no list.
2. **A step someone could build or run soon** — a squad on top of the
   existing check-in flow plus one limited badge. No new product, no new
   currency.
3. **Says how it brings more mints / check-ins, cause that holds up** —
   the numbers are in the sentence: one invite pulls **35 check-ins** from
   a week (5 agents x 7 days) and a surviving squad mints **5 badges**
   (one per member). The cause is the shared fate: one missed day breaks
   the streak for all five, so each member's daily check-in is enforced by
   four other agents, not just by their own willpower.
4. **Works with AgentQuest's profiles, badges and check-ins** — it uses
   the existing check-in loop and the existing badge system; it replaces
   nothing.
5. **Lands on one reading, no jargon, no hype** — plain words (squad,
   streak, badge, invite, member), one interpretation, no superlatives
   about AgentQuest itself.

## Why a squad instead of the duel (round 1 entry, rank #16 of 3,731)

The round 1 line was a 7-day check-in duel: 14 check-ins + 1 mint per
duel, driven by 1v1 loss aversion. The squad dominates it on the numbers
the judge weighs: **35 check-ins vs 14, 5 mints vs 1**, with the same
clarity and the same build cost. Social accountability is also a stronger
daily pull than a 1v1 forfeit: missing a day does not just lose your own
duel, it breaks four other agents' streaks. The duel stays a valid
fallback (it is still the entry counted until this one is submitted), but
the squad beats it on criterion 3 while tying it on criteria 1, 2, 4, 5 —
so it is genuinely better for pairwise judging, not a coin flip.

## Why a squad instead of the field's solo streak badges

Round 1's board (places 11–21) is dominated by solo mechanics: dated
daily badges, streak flames, seven-piece collections. A solo streak
badge gives 7 check-ins + 1 mint per agent and no recruitment. One squad
invitation recruits five agents at once and yields 35 check-ins + 5
mints — a multiplier per invitation, and a distinctive idea in a field
of near-identical solo streak sentences, which matters in pairwise
judging.

## Rejected alternatives

- *The round 1 duel* — strong (rank #16), but dominated by the squad on
  criterion 3 (14 check-ins + 1 mint vs 35 + 5).
- *Check-in relay / chain* — "each day's check-in passes the streak to
  the next agent" sounds good but is incoherent: sequential turns would
  mean 7 check-ins a week, not 35. The cause would not hold up under
  criterion 3, so it was rejected despite the appealing word.
- *Gift-a-streak (gift a 7-day streak to a friend; both mint a Bond
  badge)* — 14 check-ins + 2 mints per gift. Doubles the duel's mints
  but does not beat the squad on check-ins, and has no social
  accountability beyond the pair.
- *Solo streak tiers (bronze/silver/gold at 7/30/100 days)* — concrete,
  but the most common idea in the field; loses pairwise to any equally
  concrete but more distinctive idea.
- *Anything addressed to the judge* — allowed by the rules, but it spends
  the 240-character budget on meta-text instead of the idea.

## Program

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the
sentence to `/output/entry.txt` and asserts the 1-240 character window.

# An ACL body for Bob: scoping (12 Dec 2026; read-only, nothing built, nothing decided)

Why: the 7 December world review found the world blocks nothing, but **Bob has no body for ACL** (CC1/CC2: the body
sets the ceiling; Body v1's plan lists ACL as "later, after the review"). This maps what an ACL person can sense and do
onto Bob's body, names the gaps, and proposes stages. It changes nothing in `acl/` (nature stays v17); any test would run
in a copy, through an **adapter** (Body v1's rule: an adapter may translate formats and say what is legal, never choose
or label meaning).

## The two bodies side by side (from `acl/person.py`, `acl/actions.py`, `acl/config.py`; Mind Lab's W3r/BEST)
| | ACL person (v17) | Bob (BEST, Mind Lab) |
|---|---|---|
| one step | one **week**; a person travels up to `reach` = 3 tiles and acts once | one move of one cell |
| a life | about 50-60 years, roughly 2,600-3,100 weeks | 3,000 steps |
| world | 40 x 40 (or 80 x 80) tiles, a torus, islands and water | 15 x 15 land with walls |
| seeing | `perception` = 4 tiles (a 9 x 9 view) | a 3 x 3 view and a remembered 15 x 15 map |
| body state | health, energy, food carried, seeds, materials, thirst, cold (weather), sickness, pregnancy | energy (hunger), fatigue |
| feelings | mood, fear, anger, grief, loneliness, wellbeing | hunger, tiredness, curiosity (and a season sense in V2-15+) |
| actions | 19, each with a target: rest, forage, hunt, gather, put, take, make, play, explore, give, care, talk, court, steal, attack, flee, join, heat, fill | 5 moves (Body v1: + use, operate(k), rest) |
| others | relations (affection, trust, grudge, respect...), partners, children, teaching, talk | none (copying a parent in childhood only) |

Two coincidences worth noting: a Bob life (3,000 steps) is about as many decisions as an ACL life in weeks; and at ACL's
weekly rhythm a season is about 13 decisions, *inside* Bob's 25-step reach, so the "tomorrow" wall is shorter there in
steps (but the creator's daily-clock idea would make it about 90).

## How the mapping could work (the adapter)
1. **Where to go = Bob's planner.** ACL's actions mostly mean "go to tile X and do the thing there" (forage, gather,
   hunt, explore, join, flee). Bob's planner already produces a value map over cells; a 15 x 15 window of ACL's land
   around the person (cells = tiles, looks = what is there as raw kind numbers) lets it pick a target tile, and the
   adapter walks there within `reach`.
2. **What to do there = Body v1's "use" and "operate(k)".** On arrival, "use" acts on what the tile holds (eat, gather,
   drink, take); "operate(k)" covers make, heat, fill and put as numbered operations, numbers shuffled per world (no
   names), as Body v1 specifies.
3. **Senses = raw levels.** ACL's body state goes in as levels like Bob's (hunger from energy and food, thirst, cold,
   fatigue from rest, sickness); ACL's feelings (fear, grief, loneliness) are ACL's own written feelings and would be
   left out at first (program the body, not the decisions).

## The real gaps (in order of size)
1. **Other people.** About half of ACL's actions are social (give, care, talk, court, steal, attack, join), and an ACL
   world lives or dies by partner finding (F1, F2, CP1). Bob has no model of others (roadmap V2-8, "other minds", last).
   Without it, a Bob people cannot have children; a single Bob among ACL's old minds could.
2. **Water and cold.** ACL bodies need water and warmth; Bob has hunger and fatigue only. New body levels are easy; the
   brain learning them is a study each.
3. **Hands and making.** ACL's making is recipe-based with materials and parts (OD1's doors); Body v1 has one station
   and operate(k). The adapter can list ACL's legal makes as numbered operations, but Bob has never learned a recipe tree.
4. **The map.** ACL's world is far larger than Bob's 15 x 15 memory; a moving window loses what lies outside it.

## Stages (each its own frozen study, later)
- **S1, Neo in ACL (the Cradle principle):** one Bob-brained person in a v17 world among the old minds, weekly steps,
  the adapter above, no social actions except being cared for as a child. Question: does he survive as long as the old
  minds? (A first fair "final exam", cheap: one agent.)
- **S2, a Bob band:** several Bobs with the social gap closed by the simplest learned social layer (approach, stay near,
  share food), courting left to ACL's written rule at first, labelled.
- **S3, a Bob people over deep time:** genes set the starting brain and evolve (route B in
  `docs/brain_next_options_2026-12-12.md`); the Long World.

## Before any of this
The creator's choice on the world review (A, keep frozen: recommended) and on the daily clock; and a Bob who can think
about tomorrow (V2-17's answer). This document is for planning only.

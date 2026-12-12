# Anticipation and the body: what other fields know (12 Dec 2026)

Written while V2-17 (hunger that remembers, fixed) runs, at the creator's request to "do researches and everything
useful". **What was read:** search records and abstracts only (titles, venues, DOIs and summary lines), no full texts.
A source suggests; only a frozen study decides.

## 1. Regulation that predicts need: allostasis
- **Sterling, P. (2012). Allostasis: a model of predictive regulation. *Physiology & Behavior* 106(1), 5-15.
  doi:10.1016/j.physbeh.2011.06.004** (record + summary). Efficient regulation means anticipating needs and preparing to
  meet them before they arise, rather than correcting errors after the fact (homeostasis).
- **Barrett, L. F. and Simmons, W. K. (2015). Interoceptive predictions in the brain. *Nature Reviews Neuroscience* 16,
  419-429. doi:10.1038/nrn3950** (record + abstract). The brain issues predictions about the body's internal state;
  allostatic control and interoception are one predictive system.
- **For Bob:** this is the scientific name for what V2-16 and V2-17 try to build: a learned prediction of the body's
  future need that acts now. V2-17's ANTIC2R arm (anticipated need also hurts) is close to Barrett and Simmons's picture,
  where the felt state *is* the prediction.

## 2. Animals that prepare for winter use a cue, not a memory of last winter
- **Siberian hamster (Phodopus sungorus)**: day length (photoperiod) triggers anticipatory changes in autumn, before
  food falls: less food intake and body weight, fur change, later torpor (records: AJP-Regulatory 2009; PMC3946023;
  PMC2662045, which found short days raised foraging but not hoarding above long-day levels).
- **Read for Bob:** in real animals much of the "anticipation" is **evolved**, set by genes that read a reliable cue,
  not learned by each individual from last winter's pain. ACL's design already says genes set the starting brain and
  evolve (CLAUDE.md, "the brain will be a neural network"). So there are two honest routes to "prepare for winter":
  learning within a life (V2-15 to V2-17) and evolution across generations (not yet tested in Mind Lab). If V2-17 fails,
  the evolutionary route is the natural next candidate: let the weight from the season sense to the reward map be
  inherited and selected by survival.

## 3. Learning the time of a meal: food-anticipatory activity
- **Mistlberger, R. E. (1994). Circadian food-anticipatory activity: formal models and physiological mechanisms.
  *Neuroscience & Biobehavioral Reviews* 18(2), 171-195. doi:10.1016/0149-7634(94)90023-x** (record + abstract). Animals
  fed at a fixed time of day become active before the meal; bees, birds and mammals share it; best modelled by a
  food-entrainable clock plus memory for its phase.
- **For Bob:** anticipation of a *regular* event can be learned, but it rests on an internal clock. Bob has no clock;
  V2-17's slow traces are the smallest step toward one. A test with a regular, cue-less event (food at fixed intervals)
  would separate "has a sense of time" from "reads a warning".

## 4. Body schema: knowing one's own size
- **Warren, W. H. and Whang, S. (1987). Visual guidance of walking through apertures: body-scaled information for
  affordances. *J. Exp. Psychol.: Human Perception and Performance* 13(3), 371-383. PubMed 2958586** (record +
  abstract): people start rotating their shoulders when the aperture is narrower than about **1.30 times shoulder
  width**; passability is perceived in body-scaled terms. (This is the study cited in the book's Chapter 25; the number
  is confirmed.)
- **Hoffmann, M., Marques, H. G., Hernandez Arieta, A., Sumioka, H., Lungarella, M. and Pfeifer, R. (2010). Body schema
  in robotics: a review. *IEEE Trans. Autonomous Mental Development* 2(4), 304-324. doi:10.1109/TAMD.2010.2086454**
  (record): surveys how biology and robots represent the body; a starting point for the body-model study.
- **For Bob (the creator's squeeze idea, 12 Dec):** a test can measure the same thing as Warren and Whang: the gap
  width at which a learned two-cell Bob starts to turn *before* reaching the gap, versus only after bumping.

## 5. Learning and evolution together (for route B)
- **Hinton, G. E. and Nowlan, S. J. (1987). How learning can guide evolution. *Complex Systems* 1, 495-502** (record +
  abstract). In a simulated population, learning within a life makes partly-right genes worth having, so evolution finds
  hard solutions far faster, even though nothing learned is inherited (the Baldwin effect).
- **For Bob:** a strong argument for combining the two routes rather than choosing: Bobs that partly learn the warning
  (even weakly, as in V2-15) could make an inherited season connection worth selecting. A population study would test
  this (it needs many generations, so new computers).

## 6. Bob's reward has a name: homeostatic reinforcement learning
- **Keramati, M. and Gutkin, B. (2014). Homeostatic reinforcement learning for integrating reward collection and
  physiological stability. *eLife* 3, e04811. PubMed 25457346** (record + summary only). A formal theory in which reward
  is the reduction of the body's distance from its setpoints, linking the hypothalamus (needs) with the reward system,
  and accounting for behaviours that classical drive-reduction could not.
- **Then read (12 Dec, 09:17 by the clock; through an automated summary of the open full text at
  PMC4270100, not a line-by-line reading):** drive D(H) = sum over needs of |setpoint - state|^(n/m); reward
  r = D(H_t) - D(H_t + K_t), the drop in drive an outcome causes. **Anticipatory responding is learned:** when a cue
  predicts a coming deviation (their example: a cue that predicts a fall in body temperature), the agent learns to
  respond *before* it, even pushing the state *past* the setpoint, because that minimises the future deviation. They
  also argue discounting is needed for stability (without it, the agent would postpone recovery).
- **For Bob:** Bob's reward is this reward (squared deficits). Two differences explain why he did not anticipate in
  V2-15: (1) in their example the cue comes shortly before the challenge, while Bob's warning comes 200-365 steps
  early, beyond his discount's reach (the wall); (2) Bob's drive counts only hunger *below* 150, so filling up past the
  setpoint costs him nothing, unlike their |setpoint - state| that also penalises overshoot. So Bob's failure is purely
  the time gap, not a cost of filling up, which supports the memory routes (V2-17, V2-19's look-back) over changing
  the reward.

## What to do with this
1. If V2-17's gate or main run fails, the evolutionary route (section 2) and a clock test (section 3) are better next
   candidates than another learned-memory variant.
2. The body-model study (section 4) has a clean, published human measure to copy.
3. Both go to the council and the creator first.

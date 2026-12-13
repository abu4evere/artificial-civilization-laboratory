# Own goals, habits and learning without forgetting: reading for V2-22 and option F (13 Dec 2026)

Read while V2-22 runs (Mind Lab `brain_v2/V222`, "can Bob's own little pull grow into a goal?"). What was read is
labelled. A source suggests; only a frozen study decides.

## 1. Allport (1937), "The Functional Autonomy of Motives", American Journal of Psychology 50: 141-156
**Read: the full text** (Classics in the History of Psychology, York University:
https://psychclassics.yorku.ca/Allport/autonomy.htm), through a summarising fetch; the key lines quoted below were
returned verbatim.
- Claim: adult motives grow out of earlier drives but become self-sustaining and independent of them: "Whatever bond
  remains, is historical, not functional." Examples: the sailor who still longs for the sea when rich; the musician who
  plays without the old rebuke; the miser who keeps hoarding.
- Evidence he cites: circular (self-perpetuating) reflexes; the Zeigarnik effect (unfinished tasks keep a tension); rats
  that persist in a learned habit when sated; rhythms that outlive their trigger; neuroses that become their own motive.
- **His criterion, new for us:** "it is, then, only mechanisms-on-the-make (in process of perfecting) that serve as
  drives." A perfected skill (walking) needs an outside motive; what stays a motive by itself is a striving that is never
  complete (art, science, craft).
- **Why it matters for Bob:** exploring "the edge of the known" is never complete: the frontier keeps moving. Of all
  the pulls inside Bob, it is the one Allport's criterion would pick as able to become a motive of its own. V2-21 found
  exactly that pull as the nearest thing to "his own"; V2-22 tests whether it outlives its pay.

## 2. Daw, Niv and Dayan (2005): habits = model-free, goals = model-based
**Read: search records and abstracts only** (Nature Neuroscience 2005; the framework as summarised by Princeton papers
by Daw and colleagues). Goal-directed control adjusts at once to devaluation, contingency changes and shortcuts
because it plans over a model of the world; habits (model-free values) learn only from experienced reward and cannot
use new information.
- **For Bob:** Bob is partly both. His planner (value iteration over his remembered map) is model-based in Daw's sense:
  a newly seen wall changes his route at once. His reward-map weights are learned from reward like model-free values.
  So V2-22's blocked-route probe tests the model-based side (does he find a new way to the frontier?), and phase B's
  extinction tests the value side.

## 3. Miller, Shenhav and Ludvig (2019), "Habits without values", Psychological Review
**Read: the search record only** (bioRxiv full text returned 403). The idea as recorded: habits can form by
**repetition alone**, without reward values, beside a goal-directed system.
- **For Bob:** Bob has no value-free, repetition-based learning; every change in his brain comes from reward prediction
  errors (A2C). So in Bob a "habit that outlives its pay" can only come from slow unlearning or from the planner's
  structure, not from repetition. If V2-22's pull does not outlive its pay, a repetition-based habit system is a
  candidate brain part (a possible future option, not proposed now).

## 4. Shen, Dasgupta and Navlakha, "Algorithmic insights on continual learning from fruit flies" (arXiv 2107.07617, 2021)
**Read: the abstract** (arXiv). The fly's olfactory circuit learns new odour associations with little forgetting by
two tricks: (1) **sparse, high-dimensional coding**: different odours activate non-overlapping neurons; (2) **only the
synapses of the active neurons change**: everything else is frozen while learning. The authors say the algorithm is a
perceptron with these two changes, and that it "significantly boosts continual learning performance".
- **For Bob (option F):** this is a concrete recipe for V2-10's wall (learning Crafter overwrote home). Bob's reward map
  reads a 45-number filter per feeling over a 3 x 3 patch: dense, shared by every world. A fly-style version would
  expand the local patch into a sparse code and let only the active part learn. A small first test could compare it
  with V2-11's frozen-planner head. To be drafted after V2-22, with the council.

## Sources
- [Allport (1937), Classics in the History of Psychology](https://psychclassics.yorku.ca/Allport/autonomy.htm)
- [Functional Autonomy (Springer encyclopedia entry)](https://link.springer.com/rwe/10.1007/978-3-319-24612-3_1381)
- [Daw lab papers on model-based vs model-free control (Princeton)](https://www.princeton.edu/~ndaw/d11a.pdf)
- [Habits without Values (bioRxiv record)](https://www.biorxiv.org/content/10.1101/067603v4.full)
- [Shen, Dasgupta, Navlakha (arXiv 2107.07617)](https://arxiv.org/abs/2107.07617)

# Memory at several speeds: published work bearing on V2-23 (13 December 2026, night)

Why: V2-23 tests whether Bob's hunger memory, read at several speeds (traces at 25/100/400 steps), lets him prepare
for a winter whose warning is half as long as the one he trained with. These sources say what the brain and machine
learning already know about many time scales. A source suggests; only the frozen study decides.

What was read is labelled on each line. Nothing here was read in full text.

## The brain keeps many speeds at once
- **Bernacchia, Seo, Lee, Wang (2011), "A reservoir of time constants for memory traces in cortical neurons",
  Nature Neuroscience 14:366-372** (abstract, via Europe PMC).
  - Monkeys played a competitive game. Neurons in prefrontal, cingulate and parietal cortex kept a memory of past rewards.
  - Their time constants ranged from hundreds of milliseconds to tens of seconds, with a power-law distribution, the
    same in all three areas.
  - The authors' reading: the right speed can be picked according to the task, instead of one fixed speed.
  - Bearing: a bank of trace speeds (MULTI) is a biologically ordinary property, not a named invention. A power law
    suggests spacing the speeds geometrically (25, 100, 400 is geometric, ×4).
- **Masset, Tano, Kim, Malik, Pouget, Uchida, "Multi-timescale reinforcement learning in the brain"** (Nature 2025,
  doi 10.1038/s41586-025-08929-9; bioRxiv 2023) (abstract record via Europe PMC, plus Harvard MCB's news story).
  - Dopamine neurons each discount the future at their own fixed rate, so their learning signals come at many horizons.
  - Each neuron's rate is a property of the cell: it was correlated across two tasks.
  - Agents that learn at several horizons did better than single-horizon agents, most of all when reward patterns shift.
  - Bearing: this is a different knob from V2-23's. V2-23 varies the speeds of the **inputs** (traces); Masset varies the
    **discount** of the prediction (several horizons). If V2-23 fails, a natural next arm is a hunger predictor with
    several discounts (for example 0.98, 0.995, 0.999), each felt, with Bob free to weigh them.

## Machine learning
- **Shankar and Howard (2012), "A scale-invariant internal representation of time", Neural Computation 24(1)**
  (abstract, via Europe PMC).
  - A set of leaky integrators with a spread of decay rates holds a Laplace transform of the recent past.
  - An inversion step rebuilds the history as "time cells".
  - Accuracy blurs evenly at every time scale, instead of cutting off at one.
  - Bearing: V2-23's traces are exactly such leaky integrators, but only three, and without the inversion. With 3
    speeds the representation is coarse; a dense bank (say 8 speeds) is the scale-invariant version.
- **Kabir, Mochizuki-Freeman, Tiganj (2024), "Deep reinforcement learning with time-scale invariant memory"**
  (arXiv 2412.15292) (abstract).
  - Puts the Shankar-Howard memory into deep RL agents.
  - The agents learn robustly across a wide range of time scales, unlike LSTM agents.
  - Bearing: the closest machine-learning analogue to V2-23's question, whether one memory carries over to a time
    scale it did not train on. Their tasks and transfer details were not read.
- **Fedus, Gelada, Bengio, Bellemare, Larochelle (2019), "Hyperbolic discounting and learning over multiple horizons"**
  (arXiv 1902.06865) (search record and abstract summary only).
  - Learning value at many horizons approximates hyperbolic discounting with ordinary TD learning.
  - As an auxiliary task, it often improved the Rainbow agent.
  - Bearing: the same family as Masset; supports the "several discounts" follow-up.

## What this suggests for after V2-23 (not decided; each would need council, a frozen plan and the creator's yes)
1. If MULTI passes, test whether the speed bank also carries over the other way: a longer warning, or a mix.
2. If MULTI fails but its fast trace carries weight (the clamps show it), the speeds may be right but the 200-step
   training never rewards using the fast one. Then a mixed-warning training arm, which the council named in round 1.
3. If MULTI fails and the clamps show nothing, try several **discounts** (Masset; Fedus) instead of several input speeds.
4. Later, a dense, power-law bank of speeds (Bernacchia; Shankar and Howard) as a general body property, if the
   coarse bank shows any sign of working.

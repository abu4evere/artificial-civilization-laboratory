# Paper 1: related work, read so far (14 December 2026)

For paper 1 ("a learning agent that prepares for winter"; outline `D:/mindlab/papers/paper1_winter/outline.md`).
What was read is labelled on each entry. A source suggests; only our frozen studies decide. Nothing here is cited
unread.

## Foresight in animals (the question the paper borrows)
- **Raby, Alexis, Dickinson & Clayton (2007), "Planning for the future by western scrub-jays", Nature 445:919-921,
  doi 10.1038/nature05575.** Read: abstract (Europe PMC). Jays cached food where they would be hungry the next
  morning, and cached a food type where it would be missing tomorrow. The authors present this as evidence against the
  Bischof-Köhler hypothesis (only humans act for a need they do not feel now).
  - For us: Bob's preparation is the agent version of this question. But Bob's need is made felt by his memory, so
    in Bischof-Köhler terms he does not act *without* a current motivation: the memory creates one. The paper should
    say this plainly. It is the mechanism, and the honest limit.
- **Mulcahy & Call (2006), "Apes save tools for future use", Science 312:1038-1040, doi 10.1126/science.1125456.**
  Read: abstract. Bonobos and orangutans selected, carried and kept tools for use 1 h and 14 h later.
- **Suddendorf & Corballis (2007), "The evolution of foresight: What is mental time travel, and is it unique to
  humans?", Behavioral and Brain Sciences 30(3):299-313, doi 10.1017/S0140525X07001975.** Read: abstract. Mental time
  travel lets humans foresee and shape specific futures; the authors find "no convincing evidence" of it in other
  animals; it is made of several sub-mechanisms.
- **Brea & Gerstner (2019), "A memory-augmented reinforcement learning model of food caching behaviour in birds",
  Conference on Cognitive Computational Neuroscience (CCN 2019).** Read: full text of pages 1-2 (abstract and
  introduction). A structured RL model with latent hunger variables for motivation, an associative memory of caching
  events, and reward-modulated caching and retrieval policies; in quantitative agreement with 22 jay experiments. It
  frames the debate: jays' future-oriented caching read as mental time travel (Raby et al. 2007) against a
  mnemonic-associative account in which earlier actions are re-evaluated (Clayton et al. 2005; Dickinson 2011).
  - **For us, the key framing:** Bob's felt memory is an associative mechanism of exactly this second kind: a learned
    prediction of his own need, felt now, drives preparation. Bob shows that such a mechanism suffices for
    warning-specific preparation in a learner (with the U sham and the probes), without mental time travel. That is
    the honest claim, and it places paper 1 inside a live debate.

## Need-based (homeostatic) reinforcement learning (the theory Bob's reward belongs to)
- **Keramati & Gutkin (2014), "Homeostatic reinforcement learning for integrating reward collection and physiological
  stability", eLife, doi 10.7554/eLife.04811.** Read: abstract. Reward = reduction of the distance to a physiological
  setpoint; reward seeking and stability are the same thing. The theory accounts for anticipatory responding,
  meaning animals "learn to act predictively" against future homeostatic challenges.
  - For us: Bob's reward (10 × fall in hunger² + tiredness²) is this drive-reduction reward. Keramati & Gutkin's
    anticipation comes from temporal discounting over predicted states. Our V2-15 is a direct test of that route in a
    learner: a longer discount alone did not produce preparation. V2-17's felt prediction did.
- **Juechems & Summerfield (2019), "Where does value come from?", Trends in Cognitive Sciences 23(10),
  doi 10.1016/j.tics.2019.07.012.** Read: abstract. Agents track current and desired internal states and minimise the
  distance to goals across several value dimensions.
- **Yoshida, Arikawa, Kanazawa & Kuniyoshi (2024), "Modeling long-term nutritional behaviors using deep homeostatic
  reinforcement learning", PNAS Nexus 3(12):pgae540, doi 10.1093/pnasnexus/pgae540.** Read: full text through a
  summarising fetch (PMC), so details to be checked before citing. A simulated quadruped, PPO, reward = drop in the
  squared distance of a 2-D nutrient state from its setpoint (the same form as Bob's). Long-term diet patterns depend on
  the weights of the drives. **No seasons, no anticipated scarcity, no storing ahead.**
  - For us: the closest modern neighbour in method. It supports the reward form, and does not overlap the result.
- Yoshida et al. (2024), "Emergence of integrated behaviors through direct optimization for homeostasis", Neural
  Networks: search record only.

## Anticipation in deep RL (the risk for V2-24)
- **Labash, Fletzer, Majoral & Vicente (2023), "Emergence of adaptive circadian rhythms in deep reinforcement
  learning", ICML 2023 (arXiv 2307.12143).** Read: abstract. Agents foraging in an environment with a reliable periodic
  variation developed an endogenous, entrainable rhythm and adapted to phase shifts without retraining.
  - For us: a standard recurrent learner can internalise and anticipate a regular rhythm. So V2-24's GRU might well
    learn to prepare. That is why the baseline matters, and why our signature test (W against U, where autumn
    predicts nothing) and the setpoint ceiling (no immediate reward for storing above 150) are the key points.
- Adaptive patch foraging in deep RL agents (TMLR 2023, arXiv 2210.08085): search record only.
- World models unlock optimal foraging strategies in RL agents (arXiv 2512.12548): search record only.

## Planning architecture
- Tamar et al. (2016), value iteration networks: to read (Bob's planner is a VIN descendant).

## Where paper 1 stands against this (the assistant's reading, to be confirmed by the remaining reading)
1. Drive-reduction rewards and deep homeostatic agents exist (Keramati & Gutkin; Yoshida 2024). Bob's reward is not new.
2. Learned anticipation of regular cycles exists (Labash 2023).
3. Not found so far: a learner that **stores energy before an announced scarcity because of the warning**, shown
   with a sham world where the warning predicts nothing, a limit test (short warning), and an inside reading. Also not
   found: the specific mechanism, a learned forecast of one's own need felt as present need, which turns a
   200-step credit problem into an immediate one.
4. Behavioural ecology of reserves: **McNamara & Houston (1990), "The value of fat reserves and the tradeoff between
   starvation and predation", Acta Biotheoretica (doi 10.1007/BF00047272): search record only**; small wintering
   birds should neither minimise nor maximise reserves but optimise them (search summary of the review PMC2442386,
   record only). For us: Bob's world has no predation cost of carrying energy, only the cap at 200; a limit to name.
5. Value iteration networks: **Tamar, Wu, Thomas, Levine & Abbeel (2016), NeurIPS 29:2154-2162 (arXiv 1602.02867).**
   Read: abstract. Value iteration as a differentiable convolutional module trained end to end; better generalisation
   to unseen domains. Bob's MoveVIN descends from it.
6. Still to search before writing: "fat reserves" models in behavioural ecology (optimal body mass under seasonal or
   unpredictable food), and any RL work on caching or hoarding agents.

## Brain size and organisation (added 16 Dec 2026, for the creator's "connected, not just big" claim)
- **Herculano-Houzel, Avelino-de-Souza, Neves, Porfírio, Messeder, Mattos Feijó, Maldonado & Manger (2014), "The
  elephant brain in numbers", Frontiers in Neuroanatomy 8:46, doi 10.3389/fnana.2014.00046.** Read: abstract (Frontiers
  page). African elephant brain: 257 billion neurons, about 3 x the human brain; 97.5% (251 billion) in the cerebellum;
  cerebral cortex 5.6 billion, about a third of the human cortex (16.3 billion). The authors relate human cognitive
  abilities to the number of cortical neurons, not whole-brain size.
  - For us: supports "organisation and placement, not total size"; it does not say fewer neurons are better.

## Read 16 Dec 2026 (the "TO READ" sources for paper 1)
- **Fedus, Gelada, Bengio, Bellemare & Larochelle (2019), arXiv 1902.06865.** Read: abstract, introduction and Section 6
  (the PDF). Values learned at n_gamma discounts from a shared network approximate hyperbolic discounting with ordinary
  TD/Q-learning; independently, learning several horizons is an auxiliary task that often improves C51 and Rainbow on
  Atari.
- **Masset, Tano, Kim, Malik, Pouget & Uchida (2025), Nature 642(8068):682-690, doi 10.1038/s41586-025-08929-9.**
  Read: full text on PMC (PMC13254605) through a summarising fetch. Dopamine neurons in mice carry prediction errors
  with diverse discount factors, stable per neuron across tasks; agents learning value at several discounts in
  parallel can separate reward size from timing, infer timing early and adapt their horizon. Re-read the results
  directly before submission.
- **Brodin (2007), "Theoretical models of adaptive energy management in small wintering birds", Phil Trans R Soc B
  362(1486):1857-1871, doi 10.1098/rstb.2006.1812.** Read: full text on PMC (PMC2442386) through a summarising fetch.
  Optimal winter reserves are intermediate (starvation risk falls, predation and mass costs rise with fat); reserves
  rise when food is less predictable. Replaces McNamara & Houston (1990) in paper 1: that paper's abstract is
  withheld by the publisher, so it was not read and is not cited.

# How other researchers build curiosity (20 Dec 2026)

Asked by the creator before deciding how Bob's curiosity should work ("find other researchers how they work with the
curiosity, and then we will decide"). Context: Bob's curiosity (learning progress) was silent in the assembled
portable brain; the council's round table is in `D:/mindlab/design/portable_brain/roundtable_curiosity_2026-12-20.md`.
Label on each item: what was actually read. A source suggests; only a frozen study decides.

## Machine curiosity

1. **Oudeyer, Kaplan et al., Intelligent Adaptive Curiosity and the Playground Experiment (2005-2007).**
   Read: full text of the 2005 paper "Intelligent Adaptive Curiosity: Learning Progress and Development"
   (pyoudeyer.com/SS305OudeyerP-Y.pdf), key passages extracted.
   - Curiosity = learning progress: the robot seeks situations "neither too predictable nor too unpredictable".
   - The sensorimotor space is split into regions (a region splits after 250 examples); in each region progress =
     the drop in mean prediction error between now and a short time ago: window θ = 25, delay τ = 15. So their
     progress is measured over ~40 recent examples in a region, much shorter than Bob's 500-step slow average.
   - They compare errors *within the same region*, because comparing across different activities "has no obvious
     meaning" and rewards shifting from hard to easy activities.
   - Curiosity was the robot's only drive (no hunger); the AIBO on a play mat went through stages of increasing
     complexity that nobody wrote (looking, then biting/bashing objects, then vocalising to a peer robot).
   - They maximised only the next-step expected reward, to keep the study simple.
2. **Gottlieb & Oudeyer (2018), "Towards a neuroscience of active sampling and curiosity", Nature Reviews
   Neuroscience 19:758-770.** Read: abstract (Europe PMC).
   - Distinguishes information *sampling* (reducing uncertainty for a known task) from information *search*
     (open-ended discovery of new tasks).
   - Both depend on preferences over cognitive states, including learning progress; these preferences are
     "non-instrumental" and can sometimes interfere with external goals, but they are useful heuristics in large
     worlds where rewards are sparse and unknown in advance.
3. **Schmidhuber (1990-2010), "Formal Theory of Creativity, Fun, and Intrinsic Motivation", IEEE TAMD 2(3).**
   Read: search-result summary of the abstract and his page; not the full text.
   - Intrinsic reward = compression progress: how much better the learner's model predicts/compresses its history
     after learning. The same idea as learning progress, stated in bits.
4. **Pathak et al. (2017), ICM, ICML.** Read: search-result summary. Curiosity = prediction error of the
   consequences of one's own actions, in a feature space learned by predicting the action from two states (so
   features keep only what the agent can affect).
5. **Burda et al. (2018/2019), "Large-Scale Study of Curiosity-Driven Learning" and RND.** Read: search-result
   summaries. Prediction-error curiosity falls into the "noisy TV" trap: an agent in a maze became stuck watching a
   screen of random noise. This is why Bob uses progress, not error.
6. **Hou, An, Du (2025, revised 2026), "Beyond Noisy-TVs: Noise-Robust Exploration Via Learning Progress
   Monitoring", arXiv 2509.25438.** Read: abstract page. Rewards *model improvement* between iterations rather than
   error or novelty, with a second network that predicts the expected error; reports better exploration in mazes
   and higher Atari scores than earlier methods. Closest recent work to Bob's design and to the council's
   "old-versus-new model on the same transition" proposal (GPT, Gemini: Kim et al.'s γ-Progress, 2020; not read).

## Curiosity in animals and people

7. **Kidd & Hayden (2015), "The Psychology and Neuroscience of Curiosity", Neuron 88:449-460.** Read: abstract.
   Curiosity is a basic element of cognition and a motivator for learning, but there is no agreed definition; they
   suggest studying the motivations for information-seeking in its natural (ethological) context rather than
   arguing about the definition.
8. **Smith & Gasser (2005), "The Development of Embodied Cognition: Six Lessons from Babies", Artificial Life 11.**
   Read: search-result summary. Intelligence grows from a body acting in the world; babies "educate themselves,
   without teachers, simply by interacting with the world". Fits the creator's point that Bob must first learn his
   own body (his buttons) by using it.

## How curiosity and hunger meet in real animals (the creator's question)

9. **Keramati & Gutkin (2014), "Homeostatic reinforcement learning...", eLife.** Read: abstract. Reward = how much
   an outcome brings the internal state back toward its set point; seeking reward is then the same as keeping the
   body stable. **Bob's body reward is already this** (felt badness = sum of squares of needs; reward = its drop).
10. **Burnett et al. (2016), "Hunger-Driven Motivational State Competition", Neuron 92:187-201.** Read: abstract.
    In mice, hunger (AgRP neurons) suppresses competing drives (thirst, anxiety, innate fear, social interaction),
    "often only when food is accessible"; choices integrate internal state, the situation and expected yield.
11. **Kamath et al. (2025), "Hunger modulates exploration through suppression of dopamine signaling in the tail of
    the striatum".** Read: abstract (Europe PMC). **Hunger increases exploration** and risk-taking, including
    directed exploration of a novel object, through dopamine in the tail of the striatum, under the same hunger
    neurons.

**What 9-11 mean for Bob (Claude's reading, to be tested, not concluded):** the picture is not simply "hungry means
less curious". Hunger pushes animals to explore *more*, but toward finding food, and pushes aside other drives when
food is within reach. Curiosity is a separate built-in drive (as the creator said), and the body's state changes how
strongly the drives pull. In Oudeyer's work curiosity ran alone; in the animal work the body's state decides which
drive leads. No source gives a single exchange rate between learning and eating.

## Points for the creator's decision
- Measuring progress over a short recent window in each situation (Oudeyer: ~40 examples) fits Bob's sample counts
  better than the current 500-step average; the council said the same.
- The body's own state can set how strongly curiosity pulls, with no exchange-rate number chosen by us; the animal
  evidence says hunger reshapes exploration (more, food-directed) rather than simply switching it off.
- Correction to what Claude told the creator earlier today ("starving, you look for food, not puzzles"): the mouse
  evidence says hunger *increases* exploration; what it suppresses are other drives when food is accessible.

# Oudeyer's three recommended papers (read 8 Dec 2026)

Recommended by Pierre-Yves Oudeyer in his reply to the creator (7 Dec 2026). How read: paper 1 full text (pages 1-6 of
11 closely); papers 2 and 3 from their official abstract pages only.

1. **Oudeyer, P.-Y. and Smith, L. B. (2016). How evolution may work through curiosity-driven developmental process.**
   *Topics in Cognitive Science* (received 2014; the file is named "TopicsCogSci14").
   - Curiosity = choosing activities by **learning progress**: the reward is how fast your prediction errors are
     *falling* in that activity, not novelty or uncertainty. What's already predictable is boring; what can't be
     learned is boring; the "progress niches" in between are interesting.
   - Architecture (R-IAC): a prediction model learns what actions do; a meta-model tracks how its errors change in
     each region of experience; action choice favours regions with high progress, chosen probabilistically so new
     regions still get tried.
   - The Playground robot (a learner robot on a play mat with toys and a teacher robot): with nothing pre-programmed,
     it went through stages: body babbling, one movement at a time, actions toward objects in the wrong way, then
     grasping, bashing, and finally vocalising to the teacher. The stages were the same in outline across runs but
     differed in detail. A curriculum organised itself.
   - Claim: such self-organised development can shape and constrain evolution (e.g. the origins of language).
2. **Colas, C., Karch, T., Moulin-Frier, C. and Oudeyer, P.-Y. (2022). Language and culture internalization for
   human-like autotelic AI.** *Nature Machine Intelligence* 4.
   - "Vygotskian autotelic agents": agents that set their own goals grow far more when they live among others and take
     in their language and culture as thinking tools. Language helps invent new goals, explore and combine skills.
3. **Colas, C., Karch, T., Sigaud, O. and Oudeyer, P.-Y. (2022). Autotelic agents with intrinsically motivated
   goal-conditioned reinforcement learning: a short survey.** *JAIR* 74.
   - "Autotelic" agents make, choose and pursue their own goals. They need a way to represent goals, to judge whether
     a goal was reached, and to pick which goal to practise next (often by learning progress). A survey of methods and
     open problems.

## What it means for Bob (the assistant's reading)
- Bob's curiosity today is about the **staleness** of his map (go where he hasn't looked lately), not learning
  progress. Oudeyer's version would reward Bob for getting *better at predicting* something.
- Bob already has small prediction parts whose errors can be watched: the meaning table (what colours do), the bump
  filter (can I enter here?), and his value estimates. Their falling error is a ready-made learning-progress signal.
- CX3's collapse (Bob learned to sleep in Crafter) is exactly what a learning-progress reward should prevent: sleeping
  teaches nothing, so it earns no progress reward.
- Paper 3 speaks to the creator's question to Levin ("goals of his own"): it is the main computational path to agents
  that choose their own goals.
- Paper 2 points toward ACL itself: minds that grow by taking in others' language and culture.

# Long-term credit assignment: how AI research links a late reward to an early choice (12 Dec 2026)

Why now: V2-15 found Bob's wall is credit over time (the winter's pain comes 165-365 steps after the moment to act), and
V2-16 / V2-17 try a slow memory of hunger. These are the main published answers to the same problem. **What was read:**
search records and abstracts; for TVT also an automated summary of the full text (see below). A source suggests; only a frozen study decides.

## The three ideas
1. **Temporal Value Transport (TVT).** Hung, C.-C., Lillicrap, T., Abramson, J., Wu, Y., Mirza, M., Carnevale, F.,
   Ahuja, A. and Wayne, G. (2019). Optimizing agent behavior over long time scales by transporting value. *Nature
   Communications* 10, 5223. doi:10.1038/s41467-019-13073-w (record + abstract; then, 12 Dec 09:18 by the clock, an
   automated summary of the open full text, PMC6864102: value at the recall moment is added to the reward of the
   recalled past steps, in proportion to the read weight, only when the read is strong and only to steps more than
   about 1/(1-gamma) back; the authors note it learns slowly and can hurt tasks needing only short-term credit). An agent with an episodic memory
   *recalls* a past moment when it later needs it, and the value of what happens later is "transported" back to that
   recalled moment, so a choice can be credited across a long, distracting gap that ordinary discounting cannot bridge.
2. **RUDDER.** Arjona-Medina, J. A., Gillhofer, M., Widrich, M., Unterthiner, T., Brandstetter, J. and Hochreiter, S.
   (2019). RUDDER: return decomposition for delayed rewards. *NeurIPS 32* (record + abstract). A sequence model predicts
   the final return; the reward is then moved to the key events where that prediction changes, so learning sees the
   credit at the moment that mattered. Reported to be much faster than TD(lambda) and reward shaping on delayed-reward
   tasks.
   (Arxiv page read 12 Dec 09:18: it works on finite, episodic tasks, decomposing each episode's return; Bob's lives are
   episodes of up to 3,000 steps, so the setting fits; the paper's return model is an LSTM, much larger than Bob.)
3. **Hindsight Credit Assignment (HCA).** Harutyunyan, A., Dabney, W., Mesnard, T., Azar, M. G., Piot, B., Heess, N.,
   van Hasselt, H. P., Wayne, G., Singh, S., Precup, D. and Munos, R. (2019). *NeurIPS 32*, arXiv:1912.02503 (record +
   abstract). Learn, given an outcome, how relevant each past decision was ("in hindsight"), and credit decisions by that.

## What it means for Bob
- All three agree that **discounting alone is the wrong tool for long gaps** (V2-15's LONG: a longer discount made Bob
  worse) and that the fix is a **memory of past moments** used when the outcome arrives. V2-16/V2-17's memory predicts
  forward from the present; TVT and RUDDER instead look *back* from the outcome to the moment that mattered. That is
  closest to the creator's words: "last winter's hunger teaches this autumn".
- **A candidate if V2-17 fails (for the council, not decided):** an episodic recall step in the spirit of TVT. Bob keeps
  a short notebook of moments (his senses and what he did); when a winter hurts, he recalls the notebook moments most
  like the onset of that winter (the autumn ones, by similarity of senses, not by any label) and adds the winter's pain
  to their value in learning. Nothing names autumn; the recall is by similarity. Bob's V2-4 notebook (sleep
  consolidation) is a ready base.
- **Honesty about scale:** these methods were shown with large networks and much compute. Bob is about 280 numbers; a
  small version must be shown to work on a toy case first (a feasibility pilot), as V2-15's oracle pilot was.

## Sources
- [Hung et al. 2019, Nature Communications](https://www.nature.com/articles/s41467-019-13073-w)
- [Arjona-Medina et al. 2019, NeurIPS](https://proceedings.neurips.cc/paper/2019/hash/16105fb9cc614fc29e1bda00dab60d41-Abstract.html)
- [Harutyunyan et al. 2019, NeurIPS](https://proceedings.neurips.cc/paper/2019/hash/195f15384c2a79cedf293e4a847ce85c-Abstract.html)

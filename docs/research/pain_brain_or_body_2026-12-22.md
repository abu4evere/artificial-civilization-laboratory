# Does pain belong to the brain or the body? And what could Bob get without a gift? (22 Dec 2026)

Asked by the creator: "we gotta find answer to does pain belongs to brain or body question ... how does it actually work
and what we can change or add it without gifting or scripting anything". Their view the same evening: no pain put into
Bob; he learns what is bad and good himself; it stays in the brain; it must work in any body; "I am not sure what should
we do" (local book notes, memory). Each item says what was read. A source suggests; only a frozen study decides.

## Answer
**Both, in three layers.** The body *detects* harm; the brain makes it *bad*; experience teaches *when and where* it
comes. The hurting itself is in the brain. The first two layers are inborn in animals; only the third is learned.

| layer | in animals | what happens when it is missing | Bob today |
|---|---|---|---|
| 1. A signal from the body | nociceptors | no pain at all, many injuries (1, 2) | hunger only |
| 2. "This is bad" | brain (insula, amygdala) | the signal is felt but does not matter, and protection is not learned (3, 4) | `felt()`: hunger squared, in the brain |
| 3. "This leads to bad" | learned predictions (5) | slow, clumsy protection (6) | the value network (the scorer) |

## Evidence
1. **Break the body's signal and pain is gone.** Cox et al. 2006, *Nature*, 10.1038/nature05413. Read: abstract (PubMed).
   A broken sodium channel (SCN9A) in the harm-sensing nerves left otherwise healthy people unable to feel pain.
2. **Living without it is hard.** Case reports: an 18-month-old found because of repeated serious tongue and finger
   biting (Soussou et al. 2019, J Dent Child 86:109-112; abstract, PubMed); a 9-year-old with old and unhealed fractures
   (PMC3087230; read through a page summary). That form of the condition (CIPA) also affects sweating and often
   thinking, so it is not a clean "no pain" case. Protection comes from parents' watching, clothing and footwear.
3. **Keep the signal, break the "bad".** Berthier, Starkstein & Leiguarda 1988, *Ann Neurol*, 10.1002/ana.410240109.
   Read: abstract (PubMed). Six patients with damage to the insula sensed touch normally but did not withdraw or care, and
   "seemed unable to learn appropriate escape or protective responses".
4. **The "bad" has its own cells.** Corder et al. 2019, *Science*, 10.1126/science.aap8586. Read: abstract (PubMed).
   Silencing one group of amygdala cells in mice removed the unpleasantness; detection and reflexes stayed.
5. **Learned pain predictions look like Bob's learning rule.** Seymour et al. 2004, *Nature*, 10.1038/nature02581.
   Read: abstract (PubMed). Human brain activity while learning to predict pain follows temporal-difference learning.
   Seymour 2019, *Neuron*, 10.1016/j.neuron.2019.01.055 (abstract and search summary): pain is a control signal whose
   core job is to steer behaviour away from harm.
6. **Experience is needed too.** Melzack & Scott 1957, 10.1037/h0047770. Read: only descriptions of it (search summary of
   later reviews and Melzack's book). Dogs raised without ordinary knocks reacted oddly to flame and pinprick and needed
   more trials to learn avoidance; they did learn.
7. **The official definition** (IASP; Raja et al. 2020, *Pain*, 10.1097/j.pain.0000000000001939; abstract, notes read
   through a page summary): pain and nociception (the nerve signal) are different things, and people learn the concept of
   pain through life.
8. **Where "bad" comes from at all.** Singh, Lewis & Barto 2009, *Where Do Rewards Come From?* Read: parts of the full
   text. Primary rewards are "hard-wired by the evolutionary process"; predictors of them become learned (secondary)
   rewards; and all reward signals are made inside the animal, not by the world.

**Added later the same evening** (the creator: "two people can have the exact same injury ... and feel completely different
levels of pain"):
- Coghill, McHaffie & Yen 2003, *PNAS*, 10.1073/pnas.1430684100. Read: abstract (PubMed). People who say the same heat
  hurts them more also show stronger activity in pain-related brain areas: the difference is real, not exaggeration.
- Koyama et al. 2005, *PNAS*, 10.1073/pnas.0408576102. Read: abstract (PubMed). Expecting less pain clearly lowered both
  the felt pain and the brain activity. So what the brain has learned to expect changes how bad the same signal is.
- For Bob: the same crash can come to mean different things to two Bobs with different pasts, through the learned value
  only. The starting badness (hunger squared) is the same in every Bob.

## In machines
9. **A separate memory for bad.** Mahajan, Tong, Lee & Seymour 2025, *eLife*, 10.7554/eLife.101371. Read: abstract; the
   first half of the full text through a page summary. Beside ordinary learning, a second stream learns only from
   punishment, so later gains cannot wash the danger out. It is trusted more when the agent is unsure, less as it learns.
   Simulations: safer, and almost as efficient; a fixed strong fear made agents miss the reward. **Given by hand there:
   the punishment signal, and which actions count as withdrawal** (the second would be a script for Bob).
10. **MaxPain** (Elfwing & Seymour 2017) and follow-ups: two value functions, reward and punishment. Read: search summary.
11. **Learned fear.** Lipton et al. 2016-18, *Intrinsic Fear*, arXiv 1611.01211. Read: abstract page and search summary.
    A small network learns which states came shortly before a catastrophe and warns about them; made because agents
    forget rare disasters. The catastrophe signal and how far back to look are given.
12. **Review.** Mahajan & Seymour 2026, *Natural and engineered safe reinforcement learning*, 10.1038/s44271-026-00542-4.
    Read: abstract; most of the text through a page summary. Separate streams keep fear memories from being
    overwritten; some harms are too severe to learn by trial and error (others' mistakes or inborn priors help); too much
    fear fails to update.
13. **Body needs alone can go far.** Yoshida et al. 2024, *Neural Networks* 177 (search summary): deep agents whose only
    aim is keeping their inner state steady developed combined behaviours. Man & Damasio 2019, *Nat Mach Intell*,
    10.1038/s42256-019-0103-7 (search summary): give machines a body they must keep within safe limits.

## What this says about the creator's view
- **Right:** the hurting is made in the brain, not in the skin; what is dangerous is learned; it should travel with the
  brain into any body.
- **The one thing that is not learned, in any animal found here:** that *something* is bad to begin with. Patients who
  lost that (3) could not learn protection either. For Bob that starting point is hunger, already approved.

## Options for Bob, against the no-gift rule
| option | what is built in | gift? | any body? | my view |
|---|---|---|---|---|
| A. Nothing new | hunger, curiosity | no | yes | the baseline; first see if it already works (look inside, running) |
| **B. A separate "bad memory" in the brain** | a second value stream that learns only from needs getting worse, trusted more when Bob is unsure | **no**, if it never names walls or actions and reads only the needs he already has | **yes** | **best next test, after the Button World cause is fixed** |
| C. Learned fear of what came before a life ended (11) | "the end is special" and how far back to look | borderline: it writes that death is bad | yes | not now; B covers it, since a crash already sends hunger to its maximum |
| D. A damage signal from the body | one more unlabelled need, only in bodies that have such a sensor | no meaning is written, but it adds a body feeling; the creator says no for now | only some bodies | leave it; maybe a real robot has one (heat, strain), then ask again |
| E. Evolution chooses what feels bad | genes set the needs; survivors keep them | the least written of all | yes | the long road, for ACL's deep time |
| Not allowed | "walls hurt", fixed avoiding moves, pain at chosen places | yes | no | never |

**If B is tested:** arms = today's Bob; B; a sham whose bad memory learns from shuffled moments; random moves. Worlds with
different bodies (Snake, no eyes, Button World), the same settings in all. It must not make him timid: apples, meals and
exploration must hold, since too much fear is the known failure (9, 12), and the first Bob's blame for poison spread into a
general "don't bite" that cost him about a quarter of all his food (V2-30). Known risk: hunger always creeps up, so B must learn from worsening beyond the usual creep, by a rule that is the
same in every body.

# I Borrowed a Trick From a Fly, and My Tiny AI Forgot Less

*He knew where he was. He knew what was in front of him. He could hardly put the two together.*

In my last story I told you about Bob, a small artificial brain. He grew up in one house, lived in another, and when he came home he no longer knew what to eat there. At the end I promised to tell you what happened next, whatever it was.

Here it is. First a no, then a surprise, and then a fly.

*(AI tools help me build Bob, and an AI assistant helped me write this post from my lab notes. The experiments, the numbers and the failures are real, and all of them are public.)*

## The no

The question was simple. The food stays the same and only the walls change. Does Bob still know what to eat?

About half of it. On my scale, 100 means he is always right and 0 means he knows nothing. At home he had 82. Behind walls he had never seen, he had 46.

I had an idea how to help him there. I wrote down how much it had to help before I ran it. It helped a little, and less than I had asked for. So the answer is no, and I did not keep it.

But the same test showed me something I had not asked about. I had also tried the new house with the rule turned around, so that the good food was now the bad one. There the grown-up Bobs, every kind of them, lived worse on average than a newborn who knew nothing. **Knowing something wrong was worse for him than knowing nothing at all.**

## The surprise

So I asked a different question. What if Bob never has to move? What if he lives in both houses from the day he is born, one life here, one life there?

Then there is nothing to forget. Both houses are fresh in his mind all the time.

He still could not do it well. I counted the rooms where his first bite was right in both houses. After 10,000 steps it was 18 or 19 out of 100. Somebody who moves by dice gets 22.

I looked inside him. From his inner numbers I could read which house he was in, 99 times out of 100. I could also read which food was in front of him, 97 times out of 100.

**He knew where he was. He knew what was in front of him. He could hardly put the two together.**

And that was my fault. The part of Bob that guesses what will happen next only *weighs* things. It can learn "this food is good". It can learn "this house is good". But "this food is good *in this house*" is not a sum of the two. A bigger Bob of the same kind did no better.

So a part of what I had called forgetting was probably something else. There was hardly room in him for two opposite rules, and the two houses were pulling at the same place.

## The fly

I had been asking myself if animals hold an answer to this. That is how I came to the fly.

A fruit fly has a small place in its brain where it learns which smells are good and which are bad. Two things about it are strange. [The wiring into its cells looks random](https://doi.org/10.1038/nature12063), as if somebody had thrown dice. And for any smell, [only a few of the cells speak](https://doi.org/10.1523/JNEUROSCI.1099-11.2011). The rest stay silent.

So I gave Bob 200 small cells like that. Each one listens to only 7 of his inner numbers, picked by dice, and this wiring never changes. Only the loudest tenth may speak. That way "this food in this house" and "this food in that house" wake up different cells, and he can learn something different about each.

Then I wrote down the rules, locked them, and let 96 new Bobs be born.

[chart_both_houses.png]
*Both houses from birth. The dashed line is a Bob who has only one rule to learn.*

From 18.5 to 46.4. And when he moved from one house to the other, the way he did in my first story, this happened:

[chart_left_of_home.png]
*The same exam at home, taken again and again while he lives somewhere else.*

After 3,000 steps away he knew more of his old home, and he knew more of the new house too. Everything I had tried in these houses before took from one to give to the other.

## What I have to say about it

**He still forgets.** He starts at 77 and ends at 19. That is less forgetting. It is not a cure.

It also has a price. When only the walls change and the rule stays, Bob with the fly's cells starts out worse than the old Bob. Cells that are good at telling two places apart are less good at seeing that two places are alike. And in the first few hundred steps after he moves, he forgets a little faster, not slower.

It is not a new trick either. Other people have [taken this idea from the fly](https://arxiv.org/abs/2107.07617) and have shown that cells like these [make a learning machine forget less](https://arxiv.org/abs/2401.13034). What I found is something about Bob: that his forgetting was hiding a second problem, and that I had built it into him myself.

And all of this happened in two tiny rooms with two kinds of food. I took a first look in two bigger worlds, with 24 practice Bobs, and there I could not see a clear help. So this answers one question, not all of them.

But I keep thinking about the first part. For days I asked why he forgets. It turned out that I should have asked first whether he could ever have known it.

*The plans, written before the tests, and the full results are public: [the same food behind other walls](https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/findings_same_thing.md) and [the fly's cells](https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/findings_fly_cells.md). The first story: [My Tiny AI Moved House and Forgot Its Home](https://medium.com/@pro100gamer0009/my-tiny-ai-moved-house-and-forgot-its-home-9308964cb0d7). More about Bob: [khudoyberdiev.com](https://khudoyberdiev.com/).*

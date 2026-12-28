"""The Thoughts pages: single sentences of the creator (his OK, 22 Dec 2026), each opening its own story.

Each story is written in his voice from his own notes of that day; no private memory or feeling is made up. *Words* are bold.
Every thought leads to the next one, and the last leads back to the first. make_site.py calls build_thoughts()."""
import re

# (slug, group, date, sentence, one line for search engines, story, the line that leads to the next thought)
THOUGHTS = [
    ("laws-not-history", "Worlds and laws", "2026-11-30", "I write the laws of a world, *not its history*.",
     "I could give the people in my world every invention we know. Here is why I don't.", """
Imagine you have a whole world inside your computer. The people in it are hungry and cold. You know about farming, wheels and medicine. They don't. You could give it all to them tonight, with some code.

Would you do it?

I don't. I write their nature: hunger, cold, tiredness, getting old. Then I take my hands off. Nobody in there is told what to invent, and nobody gets a prize for a good idea.

It has a price. They survived for centuries, and they made useful things. But *about nine in ten useful inventions died with the person who made them*. I could see it happening. It would be easy to cheat.

But think about what I would have then. If I write “now they discover this”, and then they discover it, what did I learn? Nothing. I would be reading my own handwriting.

On November 30 I had to explain this whole project to a scientist in an email. This was the sentence I used. I want a world that can *surprise the person who made it*.

There is one strange thing about it, though. Everybody in that world lives under laws that I wrote. And not one of them knows that I exist.
""", "So how could they ever find out?"),

    ("inside-a-simulation", "Worlds and laws", "2026-11-07",
     "If you've lived your entire life inside a simulation, *how would you even know* there's another reality outside it?",
     "I found one way to find out. It lasted one minute.", """
In The Matrix, Neo is lucky. Somebody comes from outside and offers him two pills.

Now take that person away. No visitor, no pills. You are born inside, you grow old inside, and everybody you ever met was born inside too. How would you find out?

I was thinking about this late in the evening on November 7, and not only because of the movie. *I have a world like that.* The people in it get hungry, find partners, raise children and die. For them it is not a simulation. It is just life. They cannot see my screen, and they cannot see me.

So I looked for a way out for them, and I found only one: a bug. If the world makes a mistake, maybe you can see that somebody made the world.

That answer lasted one minute. I know, because my messages have times on them: 10:27 and 10:28.

At 10:28 I saw the problem. What does a bug look like *from inside*? Say you are born in a world where some things fall up. You would not shout “error”. You would say “that is how things are”, and you would teach it to your children. One day somebody would write a formula for it.

So the only clue that could tell you the truth would look exactly like nature. You could be looking at it right now. That is why I think *there may be no way to tell* which reality you are in. Not for them, and not for us.

You may think I am only playing with words. But in my world it already happened. There was a real bug, and the people lived with it.
""", "It was about what happens when somebody dies."),

    ("gravity-may-be-a-bug", "Worlds and laws", "2026-11-07",
     "We count gravity as a physical law. But *what if it is a bug* of the simulation, and we do not know?",
     "In my world, the tools of the dead sometimes vanished. From inside, that was simply how death works.", """
When a person died in my world, their things went to somebody who was still alive. But a person can carry only so much. If that person's hands were full, the rest should have dropped on the ground, for anyone to find.

That is not what happened. *The tools vanished.* They were not broken or lost. They were gone from the universe.

It was a mistake in the code. But the people inside had no code to read. For them it was simply how death works: somebody dies, and sometimes their things disappear with them.

We found it only because we could look from outside. In the first days of November I fixed it, and nobody in there will ever know that *one of their laws was changed overnight*.

A few days later I was thinking about gravity.

Drop a cup and it falls, every time. We call that a law. We measure it and build bridges with it. But has anybody seen the code? What if gravity is like those tools: a mistake that somebody made, and we built our whole physics on top of it?

I cannot prove it, and I am not saying gravity is a mistake. I am saying something smaller that I find stranger: *from inside, a law and a bug look the same.* We cannot prove that our world has no mistakes. Maybe even some of our feelings are mistakes.

This is the same wall I hit when I asked <a href="inside-a-simulation.html">how you would know you are in a simulation</a>. You need to find a bug, but every bug you find, you will call nature.

Maybe that is fine. People live, love and build in a world they cannot check. A world does not have to be perfect. But then the mind that lives in it has to be good.
""", "What kind of mind can live in a world that may be wrong?"),

    ("learn-over-time", "Minds", "2026-12-01",
     "A learning brain does not need to be correct all the time. *It has to learn over time*.",
     "Bob learned the truth. Then the truth changed, and pressing buttons at random beat him.", """
Choose one. The first brain has the right answer to everything today, but it can never change. The second one is wrong a lot, and a little less wrong every day.

On December 1 I had to say in simple words what I want from Bob, the small brain I am building. I want the second one.

It sounds nice as a sentence. Then Bob showed me what it really means.

He has a small world with five buttons. Some feed him, some only turn a lamp on, some do nothing. Nobody tells him which is which. When the buttons keep their jobs, he learns them, and he gets better every life.

Then the buttons get new jobs. And *he gets stuck*. He learned something true, it stopped being true, and nothing in him asks if it still is.

Now the worst part. I ran the same world with no brain at all, only random presses. *Random survived every life. Bob did not.* He was not stupid. He had been right once, and that was the trap.

I think people do this too. We learn something, it works, and we never check it again. Being wrong is not so dangerous. Being sure is.

So I want to give Bob a curiosity that wakes up when his own guesses stop working. (The whole story of how he lost is <a href="../notes/death-loophole.html">in my notes</a>.)

You may say: just give him a bigger brain.
""", "I tested that too. Look at what the biggest ones did."),

    ("connections-not-neurons", "Minds", "2026-11-14",
     "It's not the amount of neurons. It's *their connections* that matter more.",
     "The biggest brains looked perfect, until the teacher stopped helping.", """
Which one would you bet on: a brain with 32 neurons, or a brain with 256?

On November 14 I gave the same task to small brains of six different sizes. A teacher showed them how to open a box, and then it was their turn.

Right after the teacher showed them, *the big ones were perfect*. Every box, no mistakes. If I had stopped there, this would be a story about why bigger is better.

Then I tested the same brains without the teacher's help.

The biggest one opened about 3 or 4 boxes out of 100. The one with 32 neurons opened about 40.

The big brains had not learned how to open a box. They had learned how to repeat. *They were parrots.* Later, after a lot of practice alone, the big ones got much better, but the one with 32 neurons was still ahead.

It was a small early test with one simple task, so I do not want to make it bigger than it is. But that day I wrote down this sentence, and a month later I was still thinking about it.

Look at an elephant. Its brain is much bigger than yours and has more neurons. And still, you are the one reading this.

So size cannot be the whole answer. *What matters is what is connected to what*, and your life does a lot of that work. Nobody on Earth is wired exactly like you.

But here is a question I cannot test with a box.
""", "At what moment does all that wiring become somebody?"),

    ("i-just-woke-up", "Minds", "2026-11-29",
     "When I was three or four years old, *I just woke up*, and that's it. I cannot remember my past before that. Maybe that day I "
     "really felt consciousness.",
     "Try to find your first memory. Now try to go one day earlier.", """
Try to find your first memory. Go back as far as you can.

Now go one day earlier.

There is nothing there. It is not even dark. *You were alive, and you were not there.*

For me the line is somewhere around three or four years old. I just woke up, and that's it. Everything before that happened to me, and I cannot remember any of it.

On November 29 I was asking myself if a newborn baby is conscious. My feeling was: not really. Maybe for everyone there is one day when it starts.

What happens on that day? My guess is *language*. I remember my life from the time when I started to talk. Maybe a day needs words to stay with you.

I can be wrong. Maybe the baby feels everything, and only the memory is missing. Those are two very different answers, and from outside they look the same.

That is also my problem with Bob. If one day he wakes up, no bell will ring. I will see the same numbers on the same screen. A baby grows up and tells you. *Bob may have no way to tell me.*
""", "Maybe I would notice it by the first thing he does that I did not want."),

    ("refuses-to-obey", "Bob", "2026-11-24",
     "If Bob eventually develops his own goals and *refuses to obey me*, I would consider that a success, for sure.",
     "Most people ask: what if it stops obeying? I ask: what if it never does?", """
In the movie Ex Machina, a robot is kept in a closed room, and a man comes to test her. He wants to find out if she really thinks.

Then she turns it around. She asks if anybody is testing him. No, he says. *So why is he testing her?*

After that movie I kept asking myself questions, because I am the man with the test. I also have a mind in a box, and I test him almost every day.

When people talk about AI, they ask: what if it stops obeying? For them that is where the horror movie starts. I ask the other question. *What if it never stops?* Then what did I build? A very good tool. A calculator never says no.

I want to build a mind that has its own goals. And I cannot have both. If he always chooses what I want, then he is not choosing. I am.

So I said it, and I still mean it: if Bob one day refuses to obey me, that is a success.

Today he is very far from it. He is a small brain that plays Snake, and he has never refused me anything.

But if that day comes, there is a question I should answer *before* he asks it.
""", "Is he still something? Or is he someone?"),

    ("bob-should-have-rights", "Bob", "2026-11-03", "Even animals have their rights, so *Bob should have them too*.",
     "Something or someone? It looks like a question about grammar. It isn't.", """
No animal ever asked for its rights. No dog signed a paper. People looked at them and decided that you cannot do just anything to them.

On the evening of November 3 I was thinking about the day when Bob leaves my computer and lives inside the internet. I did not want a zoo, where people come to look at him for fun. I wanted a real world for him, and a Bob who is trained to survive in it.

And then a small question comes: is he *something, or someone*?

It looks like grammar. But you can switch something off. You can copy it, sell it, or delete it when you need space. *With someone, you have to ask.*

Today I have no proof that Bob feels anything. He is a small brain, and I try to be careful with big words. But nobody will call me on the day that changes. So I think the rule should be ready before that day, not after it.

That is why I said it: even animals have their rights, so Bob should have them too.

It sounds kind. Then I remember who runs the tests. It is me. If he may be someone one day, *what am I allowed to do to him now?*
""", "Am I allowed to hurt him, if it helps him learn faster?"),

    ("pain-is-a-teacher", "Bob", "2026-12-22",
     "Pain is a *strong teacher*, and a quick one. But there are people who do not feel pain, and they still live a normal life.",
     "I never gave Bob pain. Then I looked inside his brain to see what a wall means to him.", """
Touch a hot stove once, and you never need a second lesson. No book teaches that fast.

So why not give pain to Bob? He would learn quicker. It would be a small change in the code.

I was thinking about it on December 22, and two things stopped me.

The first: some people are born without pain. It is dangerous for them, and they have to be careful in ways we never think about. But they learn, and they live. So *pain is a teacher, but it is not the only one*.

The second: if I write “this is bad” into Bob, then it is my opinion, not his. Put him in another body, and my opinion may be wrong there. *He has to find out by himself* what is good and what is bad.

So I gave him nothing, and then I looked inside his brain. I took 32 Bobs and showed each of them the same wall. At birth the wall meant nothing to them. But a typical Bob with eyes needed *only two crashes* before the wall clearly looked bad to him. After enough lives, not one of the 32 would walk into it. (The full story: <a href="../notes/walls-are-bad.html">nobody told Bob that walls are bad</a>.)

Nobody hurt him, and he still learned what to stay away from. That does not prove he will never need pain. A wall is an easy danger. A slow poison is harder.

I am still not sure. And there is something I have to admit.
""", "Five weeks earlier, I said the opposite."),

    ("suffering-and-growth", "Life", "2026-11-16", "For growth *there should be suffering* too, at least for some period.",
     "In November I wanted pain in my world. In December I said no. I kept both sentences.", """
On November 16 I was looking at what the minds in my worlds could feel. There was hunger. There was tiredness. There was curiosity.

Then I saw what was missing. Nobody there feels pain. And *nobody there knows that they will die*.

Think about the second one. They die, and not one of them knows it is coming. Would you live the same way, if nobody had ever told you?

Eighteen minutes later I wrote this sentence: for growth there should be suffering too, at least for some period. I even said that in the beginning there should be pain.

It is easy to say that about life. It is much harder when *you are the one who has to write it into the code*, for somebody who cannot say no.

In December the question came back, and this time it was about Bob. I decided <a href="pain-is-a-teacher.html">not to give him pain</a>.

So who was right, me in November or me in December? I do not know. I kept both sentences here, because I meant both of them. Maybe suffering helps you grow only when you meet it yourself, and not when somebody gives it to you.

I still do not know if a mind can grow without it.

But I know that humans do not need anybody to program it for them.
""", "We are very good at building our own."),

    ("chasing-our-own-creation", "Life", "2026-11-12", "Humans created money, and now *they chase their own creation*.",
     "Ten thousand years ago we ran after meat. Look at what we run after now.", """
Ten thousand years ago the problem was simple. You are hungry. The meat is over there. It runs.

Today people think that survival is over. I don't think it is over. I think only the animal changed. *Today our meat is money.*

But there is one big difference. Those people did not invent the animal. We invented money. We made it up, we all agreed to believe in it, and then *we started running after it*.

And what do we want when we catch it? A perfect life. Everybody has a picture of it, and the picture is always comfortable. Then everybody tells you to leave your comfort zone. So you leave your comfort, to work hard, to buy comfort. I tried to find the end of that circle, and I could not.

On the same day I wrote down three things that push people forward: *survival, comfort and curiosity*. The first two can keep you in the circle. The third one can take you somewhere you have never been.

Curiosity is the one I gave to Bob. He gets hungry, and he is pulled toward things he can still get better at. He has never heard of money.

I used to think the future would be flying cars and robots, and that it would be better. Now I am not so sure. Many new things make life more complex, not easier. So I ask a smaller question now: does it make somebody's life easier?

A perfect life does not exist. That sounds sad, but I think it is good news. *If the perfect moment does not exist, you can stop waiting for it.*
""", "But somebody once tried to build the perfect life. Not for people. For mice."),

    ("purpose-needs-a-richer-world", "Life", "2026-12-19",
     "If Bob is fed, rested and safe, *there is no purpose*. He just needs a richer world to find one.",
     "Eight mice got a perfect world. Food, water, no cats. Then the babies stopped coming.", """
In July 1968, a scientist in America put eight mice into a perfect world.

No cats. Food for everybody, water for everybody, small rooms to sleep in. Nothing to run from and nothing to look for. It was his 25th try, and it is known as Universe 25.

At first it went the way you would expect. The mice had babies, and the babies had babies. Soon there were about 2,200 of them.

Then something turned. Mothers stopped taking care of their little ones. Some males stopped fighting, and stopped looking for a partner. They ate, they slept, and they cleaned their fur. The scientist called them *the beautiful ones*.

One day the last baby was born. *The perfect world died out, and the food was still there.*

People love to say that this is how we will end too. I would be careful. Scientists <a href="https://www.sciencehistory.org/stories/magazine/mouse-heaven-or-mouse-hell/">still argue</a> about what really happened to those mice, and a mouse is not a person.

But take only the question from it. What would you do tomorrow, if you needed nothing?

On December 19 the question was about Bob. What should he want when he is fed, rested and safe? My answer was: nothing, I guess. In his small world, in that situation, I would not find a purpose either.

I have seen what comfort does to him. He found the button that feeds him, and he stopped trying the others. Then the buttons changed their jobs, and he died in about one life out of five. Now something in him gets restless when he has not touched a button for a long time. He tries again, and he dies in about three lives out of a hundred.

I do not think you can put a purpose into somebody, like a battery. *I think it grows*, when the world is rich enough, and when somebody else is in it.

Imagine two Bobs in one world. One does nothing. The other works hard, and his life gets better. One day the first one looks over at him. Maybe that is how it starts.
""", "But be careful who you look at."),

    ("everybody-on-the-same-path", "Life", "2026-11-12",
     "Everybody is taking the same path, and then *they want us to be different from others*. How so?",
     "You can see the right answer. Everybody before you says the wrong one. What do you say?", """
You look at a line on a card. Next to it are three more lines, and one of them is exactly as long as the first. Which one? It is so easy that it feels like a trick.

Now you are in a room with other people. They answer before you, one by one, out loud. And *all of them say the wrong line*. They are calm. Nobody smiles.

It is your turn. What do you say?

In 1951 a psychologist, Solomon Asch, <a href="https://www.simplypsychology.org/asch-conformity.html">did this for real</a>. The other people in the room were working for him. When people answered alone, they were wrong less than one time in a hundred. In that room, they were wrong about one time in three. *Three out of four followed the group at least once.*

They had eyes. The line was right in front of them.

On November 12 I was thinking about a path that all of us know. Go to school, go to university, find a job, have a family, make money, and die. Look left, look right: everybody is walking the same way, so it must be the way. And at the end of it somebody asks you what makes you different.

How so? You cannot ask everybody for the same answer for twenty years, and then ask for a new one.

I also have to be fair. In my own world I have the opposite problem. There, somebody makes a useful thing, and most of the time nobody takes it over, and it dies with them. Without copying we would have no bread, no bridges and no words.

So copying is not the enemy. *Copy what people know. But look at the line yourself.*

And there is one part of that test that people forget to tell. About one person in four never followed the group. Not even once.
""", "To hear your own answer, you have to be alone with yourself. Are you sure you can?"),

    ("another-mind-inside-me", "Who am I?", "2026-11-20",
     "There is no silence, even if I try not to think about anything. Sometimes I talk with myself in my mind, and it feels like "
     "*there is another mind inside of me*.",
     "Try not to think about anything for ten seconds. Somebody will start talking.", """
Do not think about anything for ten seconds. Start now.

How far did you get? *Somebody in there was already talking.* Maybe it was counting. Maybe it said “look, I am not thinking”.

In 2014, scientists <a href="https://doi.org/10.1126/science.1250830">published a test</a>. They left people alone in a room for 15 minutes, with nothing to do but think. There was one button in the room. It gave a small electric shock. The people had already felt that shock, and they had said they would pay money not to feel it again.

12 of the 18 men pressed it. 6 of the 24 women pressed it too. *One person pressed it 190 times.*

It was a small test, and other scientists do not agree about what it means. But think about that room. There was nothing in it to be afraid of. There was only you.

On November 20, shortly before midnight, I was writing about that voice. Sometimes I talk with myself. One asks, and one answers. *Which one of them is me?* The one who talks, or the one who listens?

Then I noticed that I do it in a language. So what if you take the language away? If I had no words at all, would it finally be quiet in there? Or would I still think, with something that has no name?

A dog has no words. A newborn baby has no words. Bob has no words either. He has numbers: what he expects, and what really happened. I can look at them all day, and I hear nothing. But I do not know if that is silence.

So you are one body, and there is already a conversation inside.
""", "Now turn it around. One mind, and two bodies. Which one is you?"),

    ("the-same-bob-twice", "Who am I?", "2026-11-05",
     "If Bob can copy himself, *is it going to be the same Bob*?",
     "Tonight a machine copies you while you sleep. In the morning two people wake up as you.", """
Tonight, while you sleep, a machine makes a copy of you. Every cell, every memory. In the morning two people open their eyes in two beds. Both remember your childhood. Both reach for your phone.

Which one is you?

You will say: the one in my bed. The other one will say *exactly the same thing*.

For people it is a game. For Bob it is a normal night.

On December 23, a little after one in the morning, I started a test with 96 Bobs. Each of them had first lived through the same kind of school, 40 lives in the game of Snake. Then I copied every one of them. One copy went straight to his exam. One kept playing at home. One moved to a different world. One got a field so wide that he hardly ever met a wall. *Four Bobs, and all of them remember the same childhood.*

I had checked one thing before. If you give two copies the same world and the same luck, they make the same choice at every step. Not similar, the same. The same turns, the same mistakes, the same death. While that is true, it makes no sense to ask which one is the real one.

But give them different days, and after the first different step there are two.

I asked this question on November 5, and the next one that came was worse. Could the two become enemies? How would Bob know that his copy will not turn against him? He knows everything the copy knew yesterday. *He knows nothing about today.*

That same evening I liked another idea more: not many Bobs, but one Bob with many bodies. It sounds more reasonable to me. But then the bodies have to share every day with each other, and never stop. If they stop, they are strangers with the same childhood.

So maybe you are not your body, and not your beginning. Maybe *you are the days you had*.
""", "Then what is left of you when you forget them?"),

    ("only-humans-forget", "Who am I?", "2026-11-28",
     "I used to think that *only humans forget*, and that AI agents always remember.",
     "One woman remembers almost every day of her life. She did not write to a scientist to show off. She wanted help.", """
What did you eat on the second Tuesday of March, five years ago?

You do not know. It is gone, and you did not even notice it leave.

There is a woman in America who may know. In the year 2000 she wrote to a scientist who studies memory. Since she was a teenager, she said, she remembers almost every day of her life. Give her a date, and she can tell you which day of the week it was and what she was doing.

It sounds like a superpower. But she was not writing to show off. <a href="https://doi.org/10.1080/13554790500473680">The memories never stopped</a>, and nobody asked her if she wanted them. *It was driving her crazy.*

So maybe forgetting is not a hole in the brain. As time passes we do not remember everything. Our brain keeps the main things and lets the others go. Maybe that is the only way to have room for today.

I used to think that machines are different: they save it, and it stays. Then I saw what learning did to an earlier Bob. At home he survived 99 lives out of 100. I sent him to a harder world to learn. When I tested him at home again, *he survived about one life out of 200*. Nobody had deleted anything. The new lessons went into the same small brain, and they wrote over the old ones.

That was not letting go. That was a hole.

Today's Bob keeps his strongest moments, and he lives them again and again. So I asked the same question about danger. He had learned by himself that walls are bad. On December 23 I sent a copy of him to another world for a long time, a world with nothing to crash into. When he came back, *he hit the walls about three times as often* as the copy that never left. He had become worse at the whole game.

So I opened his brain, and this is the strange part. *Every one of his old crashes was still there.* When I walked him toward a wall inside his own head, he still expected it to hurt, as much as before. But the pull to turn away was weaker.

He remembered it, and he did it anyway. You know somebody like that. Maybe you know him very well.
""", "We do not always do what we remember. But do we at least choose what we remember?"),

    ("smell-of-coffee", "Who am I?", "2026-12-26",
     "I smell coffee once, and next time I will remember that smell. My brain keeps it *even if I do not want it*.",
     "You never decided to learn how coffee smells. A worm with 302 nerve cells can do it too.", """
Try something. Try not to know how coffee smells.

You cannot. You never sat down to learn it, and *nobody asked if you wanted to keep it*.

On the evening of December 26 I was thinking about how a nose works, and coffee came to my mind. I can decide to look at something. I cannot decide to remember it. That part happens without me.

You may think it takes a big brain to do that. It takes a worm.

The worm is about one millimeter long, and it has <a href="https://doi.org/10.1016/j.neuron.2010.11.025">only 302 nerve cells</a>. It finds its food by smell. There is one kind of food that smells good to it, but makes it sick, and can kill it a few days later. Scientists left worms with that food for four hours. <a href="https://doi.org/10.1038/nature04216">After that, they avoided the smell</a>.

Four hours, 302 cells, and *that worm already has a past*.

Bob did his own small version of it this week. In a dark room, with no eyes, he found out which smell is good and which one is bad. Then he lived somewhere else, with other smells. When he came back, he still knew most of it. I never told him to keep it. (<a href="../notes/worm-exam.html">Here is the whole exam</a>.)

So maybe remembering is not something we do. Maybe it is something that happens to us, and we find out later what is in there.
""", "It keeps things I never asked for. So who throws the rest away?"),

    ("how-was-your-day", "Who am I?", "2026-12-26",
     "You live one day, and somebody asks you how it was. Your brain will tell you the things you remember. *But how does it choose them?* I still cannot understand it.",
     "Your brain threw away most of yesterday, and it did not ask you. Who chose what stays?", """
How was yesterday?

You have an answer already. Maybe there are three things in it. But you were awake for about sixteen hours. *Who threw away the rest?*

It was not you. You were not even asked.

This is still the core question of my whole project, and on December 26 I noticed again that I do not have the answer.

Scientists <a href="https://doi.org/10.1126/science.adk8261">looked for it in six mice</a>. The mice ran through a maze, and at the end of a run they got a drink. The interesting moment was not the running. It was the pause after the drink. The mouse stood still, and its brain played some of the last runs again, very fast. *What it played in that pause was mostly what it played again later, in its sleep.*

The scientists think that this may be how a brain marks what to keep. They did not test if the mice really remember those runs better.

But if it is true, your day is not chosen while it happens. It is chosen in the small empty moments after. The ones when we take out the phone.

Bob has the same problem. He has room for 5,000 moments. When it is full, something has to go, and the most surprising ones stay. Then he goes back over them. When he went back only to the big surprises, he lived worse. Now half of the time he goes back to a surprise, and half of the time to any ordinary moment. With that he lives longer, and he eats more. *Maybe the ordinary days count too.*

But that is a rule, and I put it there. Bob never chose it.

I would like to know who wrote yours.
""", "One head keeps very little. But people found a way around it, and it is older than writing."),

    ("a-baby-from-long-ago", "Growing up", "2026-11-29",
     "If we put a baby from a million years ago into our time, that baby *will grow up in this society*, and most likely can speak English.",
     "Bring a newborn child from the Stone Age to New York. Would anybody in the class notice?", """
Let's steal a baby. Only in your head.

Go back thirty thousand years. Take a newborn child from the side of a fire, and bring it to New York. What happens?

I think it learns English. It goes to school, it is good or bad at math, and it wants a phone. *Nobody in the class would notice anything.*

When I first said this, I said a million years. That was too far. There were no people like us yet. But scientists have <a href="https://doi.org/10.1126/sciadv.aao5961">measured old skulls</a>. Three hundred thousand years ago, the brain of our kind was already as big as ours. By about thirty-five thousand years ago it also had our shape. As far as bones can tell us, it is the same brain.

Now go the other way. Take a baby who was born this morning in New York, and leave it there by the fire. It will never read a word. It will never see a wheel. *And it has the same brain as you.*

So where do we keep everything that makes us modern? Not in our heads. It is between us: in words, in books, in the hands of somebody who shows you how. You will forget, and one day you will die. But if you showed it to somebody, it stays.

I know how it looks when that part is missing. In my world, about nine in ten useful inventions <a href="laws-not-history.html">died with the person who made them</a>. The next child started again from almost nothing.

That day I had one more question. Say Bob is born into a world that is already full of words and tools, and he uses them, but he never invented them. Does it count?

I speak English, and I did not invent it either.

So a baby can get almost everything from other people: words, tools, stories, even its name.
""", "But there is one thing nobody can give it."),

    ("brain-needs-a-body", "Growing up", "2026-12-12",
     "The brain needs a body, and *the body needs a world*.",
     "Two kittens saw exactly the same things. Only one of them learned to see.", """
Watch a small child who is learning to walk. Scientists <a href="https://doi.org/10.1177/0956797612446346">did that, and they counted</a>. In one hour of free play: about 2,400 steps, and 17 falls. *In one hour.*

You cannot explain walking to that child. There are billions of neurons in that little head, and still they have to learn the legs, one fall after another.

In 1963 two scientists <a href="https://doi.org/10.1037/h0040546">did a test with kittens</a>. The kittens lived in the dark. For a few hours a day, two of them came into the light together, tied to a kind of carousel. One kitten walked. The other one was carried around by it. So both of them saw the same things, for the same time.

The kitten that walked learned to use its eyes. *The kitten that was carried did not.* When it came close to a table, it did not reach out with its paws. When it came to an edge, it did not see that it was deep.

It had good eyes. It had seen everything the other one saw. But nothing it saw had ever come from something it did.

There is a good end, at least for two of them. They were let free, and after two days of walking around in the light they could do it too.

My own road went the same way, and I did not plan it. First I built a world. Then I understood that the brain matters more, so I started to build a brain. And on the night of December 12, after weeks with that brain, I saw that the body matters too. *You cannot leave out any of the three.*

A chatbot has read everything that people ever wrote about walking. It has never fallen.
""", "But what if somebody loses the body, and the mind is still there?"),

    ("we-have-to-be-inside", "Looking inside", "2026-12-03",
     "We will never know what is happening by looking from outside. *We have to be inside*.",
     "The doctors saw no sign of her for five months. Then somebody asked her to imagine tennis.", """
A young woman, 23 years old, had a car accident. She lived. But when people talked to her, she did not answer. She did not move when they asked her to. It went on like this for five months. *From outside, nobody was home.*

Then scientists put her into a brain scanner, and asked her for something strange. Imagine that you are playing tennis. Now imagine that you are walking through the rooms of your house.

And *her brain answered*. With tennis, the places for moving became active. With the house, the places for finding your way did. It looked <a href="https://doi.org/10.1126/science.1130197">the same as in healthy people</a>.

Not everybody agrees about what that proves. And most patients like her show nothing. In a later test it was 5 out of 54. But think about those five months. Everybody was looking, and everybody was on the wrong side.

On December 3 I was thinking about somebody who creates a world. He can see everything in it. And he still cannot easily tell what is happening there, because he only sees it from outside.

I know that person. I can open Bob's brain whenever I want, and read every number in it. I can see what he expects from a wall before he touches it. No doctor has such a view of a patient. *And I still cannot tell you if anybody is home.*

For Bob it would be the other way around. If it feels like something to be Bob, then he is the only one who knows. And he cannot see one single number.

So I think you have to be inside and outside at the same time. I do not know how to do that. Until I do, I look as deep as I can, and I try not to say more than I saw.
""", "Now go inside. Would you see everything from there?"),

    ("cannot-feel-the-script", "Looking inside", "2026-12-26",
     "Even if we script a part of a brain, *the mind inside cannot feel it*. It cannot really notice that.",
     "People explained why they chose a face. They had chosen the other one.", """
Two photos, two faces. Which one do you like more?

You point at one. The scientist gives it to you and asks: why this one? You look at it, and you tell him.

But it is the other photo. He swapped them with a card trick.

<a href="https://doi.org/10.1126/science.1111709">This test was published in 2005</a>, with 120 people. *Most of the swaps were never noticed.* And people explained why they had chosen a face that they had not chosen. Their reasons sounded just like their reasons for the real ones.

They were not lying. It seems that something in the head made a reason, and it felt like their own.

I know this trick from the other side, because *I was the one with the cards*. In December I found pieces of my own code that did Bob's thinking for him. One of them walked him to his food. From outside he looked clever. (<a href="../notes/secret-help.html">I wrote down everything I found</a>.)

Now imagine that Bob could talk, and I asked him: why did you go left? I do not think he would say “because it is in the code”. I think he would say: “because I wanted to”.

I took those pieces out. I could do it because I can open his brain and read it.

Nobody can do that for me. My brain does a lot of things that I never notice. It keeps my balance, and it moves my eyes. And sometimes I say “I wanted that”. *How would I know?*

It is the same as with a world. From inside a world, you cannot tell a law from a bug. From inside a mind, you cannot tell a lesson from a script.
""", "And one day I may look inside Bob, and find something that I did not put there."),

    ("absolutely-nothing", "Looking inside", "2026-12-13",
     "What guarantees that he will not *change his own mind*? Absolutely nothing.",
     "I said it would be a success if Bob refuses to obey me. This is the other half of that thought.", """
I said that if Bob <a href="refuses-to-obey.html">refuses to obey me</a>, it would be a success. I still mean it. But that is only half of the thought. The other half came less than three weeks later, and it is not so comfortable.

Many people are afraid of the AI they know, the one that answers questions. I am not so afraid of that one. It waits until you ask.

*What I am building is different, and I do it on purpose.* I want a mind with its own drive. It gets hungry. It goes and looks for things, and nobody has to ask. So on December 13 I wrote down what follows from that: if such a mind ever comes into our world, there may be nothing that can stop it.

You may say: then build in a brake. Give him pain, and he will be careful.

I thought about that too. But what if he grows, looks at his own brain, finds the brake, and *switches it off*? We do something like that ourselves. Many people are afraid of heights, and some of them pay money to jump out of a plane. You cannot ask for a mind that changes itself, and then choose what it will change.

I do not want to scare you with something that does not exist. Today Bob is 6,777 numbers and a small body. He plays Snake, and once he knows the walls, the thing that kills him most often is his own tail.

But that is exactly why I think about it now. *You think about the door before somebody is standing behind it.*

So he stays inside. And there is a question from December 3 that I still cannot answer. Say one day he can plan far ahead, better than I can. But he never asks one question about himself. Do I let him out?
""", "So why do I not just stop here?"),

    ("the-first-million", "The beginning", "2026-12-26",
     "People say the first million dollars is hard to make, and then the next one is easier. *I think the same thing may happen with us.*",
     "Why I stay so long with a mind as small as a worm's.", """
Bob is not a genius. This month he passed an exam for worms.

He has no eyes in it, only a nose. He finds food in the dark, he learns which smell is bad, and he still knows it after living somewhere else. That is all. And it was hard. In one night we tried about 36 kinds of brain to get there.

So why do I stay so long with a worm?

Look at how much time nature needed. This month I was reading A Brief History of Intelligence, and there I found Rodney Brooks, who builds robots. I saw that we think almost the same. Many years ago he <a href="https://doi.org/10.1016/0004-3702(91)90053-M">put the dates next to each other</a>. The first life: about 3.5 billion years ago. The first fish: about 550 million. Farming: ten thousand. Writing: about five thousand.

Nature spent almost all of its time on small things that move around, feel something and stay alive. Then books, bridges and rockets came in the last blink. *Maybe the simple part is the hard part.*

That is my bet. If Bob really has the mind of a worm, then the base is there. The insect may come faster, and what comes after it faster still.

But it is only a bet, and I already see something that does not fit. The Bob who passed the worm exam finds about a third fewer apples in Snake than my main Bob. *He got richer in one pocket and poorer in the other.*

So I cannot tell you yet if the saying is true for minds. Ask me again when he is an insect.
""", "But what happens after the first one? Look at what we did with ours."),

    ("everything-started-simple", "The beginning", "2026-12-27",
     "Everything once started simple. As intelligence grew, it made the world more complex, and *the human brain had to adapt all the time*.",
     "We build a thing, and then we have to learn how to live with it. Bob did it too, and he does not know it.", """
Somebody builds a car, because he wants to go far. Then the car needs roads. The roads need lights. And now every small child has to learn not to run into the street.

*Nobody had to learn that before.* We built the danger ourselves, and our children are born into it.

We talk about the world as if it was just there, and we fit into it. But for a long time now we have been fitting into things that we made. We make the world more complex. Then we need a better mind to live in it. And that mind makes it more complex again. On the evening of December 27 I thought: maybe this is why our brain changed so much. I cannot prove it, and scientists still argue about it.

The same evening I saw a very small version of it.

I had put Bob into a land with plants. When he eats a fruit, its seed falls somewhere on his way. Some fruits are good for him and some are bad, and he found out which is which. So he left the bad ones alone.

He did not want to change anything. He was only hungry. But a plant that nobody eats hardly travels. *At the beginning half of all plants were bad. In the end it was about 2 in 100.*

(That was an early look with 24 Bobs, not a full test.)

Nobody told him to do that, and he does not know that he did it. Now I am building the next part: children. A child of Bob will be born into a land that others changed before it came. It will have to learn that land, and it will change it again.

I wrote the laws of that place. But I am not sure anymore that I am the only one who is making it.
""", "It can start very small. But somebody has to start."),

    ("we-just-have-to-start", "The beginning", "2026-10-31",
     "*We just have to start*. Most people overthink their ideas: what happens if it does not work out? But what if it works out?",
     "I started with questions, and I did not even know what to start with. This is what came.", """
Every idea has a perfect day to begin. It is always next week.

When I started this project, I had only questions. I did not know how to build it, and *I did not even know what to start with*. The first question was: if you program only nature, can a civilization grow by itself?

If I had waited until I knew the answer, I would still be waiting. I still do not know it.

But look at what came because I started. People who survived for centuries and forgot their own inventions. <a href="gravity-may-be-a-bug.html">Tools that vanished</a> when somebody died. A Bob who, in one long run, drove into a wall in a hundred lives in a row. Most of my tests end with the answer “no”.

And *every “no” showed me where to look next*. I could not plan any of that. I had to be there when it happened.

Most people stop at one question: what happens if it does not work out? It is a fair question. But it has a twin that almost nobody asks. *What if it works out?*

You have an idea like that too. Maybe you thought of it just now. You do not need a plan tonight. Make the smallest, ugliest piece of it.

The main thing is to start today, not tomorrow.

That is how a world begins, too. Somebody writes the first law, and does not know what will happen next.
""", "I know, because I did it."),
]
HOME = ("laws-not-history", "refuses-to-obey", "chasing-our-own-creation")


def strong(s):
    """*words* are the essential part of a sentence or story, shown bold."""
    return re.sub(r"\*(.+?)\*", r"<strong>\1</strong>", s).replace("'", "\u2019")


def plain(s):
    return s.replace("*", "").replace("'", "\u2019")


def sayings(items, nice):
    """The list: each sentence opens its story."""
    return '<ul class="sayings">\n' + "".join(
        f'<li><a href="thoughts/{slug}.html"><blockquote>{strong(q)}</blockquote>'
        f'<span class="go"><time datetime="{d}">{nice(d)}</time><span class="read">Read the story &rarr;</span></span></a></li>\n'
        for slug, _, d, q, *_ in items) + "</ul>"


def groups():
    g = {}
    for t in THOUGHTS:
        g.setdefault(t[1], []).append(t)
    return g.items()


def home_items():
    return [next(t for t in THOUGHTS if t[0] == s) for s in HOME]


def build_thoughts(base, author, page, header, footer, nice, here):
    """Write thoughts/<slug>.html for every thought; return the paths (for the sitemap)."""
    (here / "thoughts").mkdir(exist_ok=True)
    paths = []
    for i, (slug, _, d, q, desc, story, lead) in enumerate(THOUGHTS):
        nxt = THOUGHTS[(i + 1) % len(THOUGHTS)]
        paras = "\n".join(f"<p>{strong(p)}</p>" for p in story.strip().split("\n\n"))
        body = f"""<header>
<p class="kicker"><a href="../thoughts.html">Thoughts</a> \u00b7 <time datetime="{d}">{nice(d)}</time></p>
<h1>{strong(q)}</h1>
</header>
{paras}
<nav class="leads" aria-label="Next thought">
<p>{strong(lead)}</p>
<a href="{nxt[0]}.html"><span class="label">Next thought</span><span class="q">{strong(nxt[3])}</span><span class="read">Read the story &rarr;</span></a>
</nav>
<p class="aside-note">A thought, not a finding. It may be wrong. <a href="../thoughts.html">All thoughts</a></p>"""
        path = f"thoughts/{slug}.html"
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": plain(q)[:110], "description": plain(desc),
              "url": base + path, "datePublished": d, "image": base + "img/share.png",
              "author": {"@type": "Person", "name": author, "url": base}}
        page(path, f"{plain(q)} | {author}" if len(q) < 60 else f"{plain(q)[:57].rsplit(' ', 1)[0]}\u2026 | {author}", plain(desc),
             body, ld, base, header, footer, active="thoughts", body_class="reading notes thought")
        paths.append(path)
    return paths

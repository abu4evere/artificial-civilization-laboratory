"""The Thoughts pages: single sentences of the creator (his OK, 22 Dec 2026), each opening its own story.

Each story is written in his voice from his own notes of that day; no private memory or feeling is made up. *Words* are bold.
Every thought leads to the next one, and the last leads back to the first. make_site.py calls build_thoughts()."""
import re

BOLD_FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@700&family=EB+Garamond:wght@600'
              '&display=swap" rel="stylesheet">\n')  # only for the pages with bold thoughts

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
""", "And then there is only one thing left to do."),

    ("we-just-have-to-start", "Life", "2026-10-31",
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
             body, ld, base, header, footer, active="", body_class="reading notes thought", extra_head=BOLD_FONTS)
        paths.append(path)
    return paths

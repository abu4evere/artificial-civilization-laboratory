"""Build the public website (GitHub Pages): the creator's personal site, with ACL as one of its projects.

    python site/make_site.py [repo-name]     -> site/*.html, notes/, redirects for old pages, sitemap.xml, robots.txt

The creator's personal site in the manner of danielmiessler.com (22 Dec 2026: "turn that website into more like this
portfolio website"): a home page that says hello in the creator's own voice with link buttons down the side, a
projects page, ACL's own project page (the research-style page of earlier that day), Bob's brain, the notes and
About. A menu bar and a footer on every page. Every number names its record, and says when a plan was not frozen. Old pages
are kept as tiny redirects so links already shared do not break. It holds no book text; THOUGHTS are single sentences of the
creator's own, picked for the site at his request (22 Dec 2026).
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
REPO = sys.argv[1] if len(sys.argv) > 1 else "artificial-civilization-laboratory"
BASE = "https://khudoyberdiev.com/"
GITHUB = f"https://github.com/abu4evere/{REPO}"
AMAZON = "https://www.amazon.com/dp/B0HNVKRLFL"
GOOGLE_PLAY = "https://play.google.com/store/books/details?id=R10gEgAAQBAJ"
ORCID = "https://orcid.org/0009-0005-9088-1546"
ABOUT_CHANGED = "2026-12-29T11:36:00-05:00"  # when the text of the About page last changed; Google wants the time and time zone too, a bare date is "invalid"
NAME = "Artificial Civilization Laboratory (ACL)"
AUTHOR = "Abdurashid Khudoyberdiev"
# The same name in the spellings people use (spellings differ)
AUTHOR_ALT = ["Abdurashid Khudayberdiyev", "Abdurashid Khudoyberdiyev", "Abdurashid Khudayberdiev",
              "Abdurashid Xudoyberdiyev"]
MINDLAB = "https://github.com/abu4evere/mindlab-brain"
CRADLE = "https://github.com/abu4evere/cradle"
TODAY = date.today().isoformat()
NOW_DATE = "2026-12-30"  # the day the "What I'm working on now" text was last changed: set by hand, it is not the day of the build
# about.html is a real page again (11 Dec 2026); the others stay tiny redirects so shared links do not break
OLD_PAGES = ["book.html", "method.html", "faq.html",
             "findings/why-inventions-disappear.html", "findings/why-small-worlds-die-out.html"]

TITLE = "Artificial Civilization Laboratory (ACL)"
DESCRIPTION = ("The Artificial Civilization Laboratory (ACL) is an artificial civilization simulation that tests whether "
               "civilization and intelligence can emerge from nature alone. An independent research project: open code "
               "and records, experiments with plans frozen before the data, and a book.")

LD = [{"@context": "https://schema.org", "@type": "ResearchProject", "name": "Artificial Civilization Laboratory",
       "alternateName": ["ACL", "Artificial Civilization Lab"], "url": BASE + "acl.html", "description": DESCRIPTION,
       "founder": {"@type": "Person", "name": AUTHOR, "alternateName": AUTHOR_ALT, "url": BASE + "about.html"},
       "sameAs": [GITHUB, MINDLAB]},
      {"@context": "https://schema.org", "@type": "Book", "name": "The World That Nobody Wrote, Part One",
       "alternativeHeadline": "How I Tried to Build a Civilization Instead of Simulating One",
       "author": {"@type": "Person", "name": AUTHOR}, "isbn": "9798163874385", "numberOfPages": 87,
       "about": "Artificial Civilization Laboratory", "sameAs": [AMAZON, GOOGLE_PLAY],
       "offers": {"@type": "Offer", "url": AMAZON, "availability": "https://schema.org/InStock"}}]

from make_game import build_game  # noqa: E402
from make_signup import ON as SIGNUP, confirmed_body, counter, signed_up_body, signup_box, subscribe_body  # noqa: E402
from make_thoughts import build_thoughts, groups, home_items, sayings  # noqa: E402
from make_notes import page as notes_page  # noqa: E402
from make_notes import (LINE, WASH, Sketch, _person, build as build_notes, nice,  # noqa: E402
                        posts as note_posts)

NAV = [("Home", "", "home"), ("Notes", "notes/", "notes"), ("Thoughts", "thoughts.html", "thoughts"), ("Projects", "projects.html", "projects"),
       ("Watch Bob", "atlas.html", "atlas"), ("About", "about.html", "about")]
GITHUB_ME = "https://github.com/abu4evere"
MEDIUM = "https://medium.com/@pro100gamer0009"


# On a phone the links sit behind one "Menu" button. Without JavaScript the button stays hidden and the links stay on the page.
MENU_JS = ('(function(h){var b=h.querySelector(".menu-btn");b.hidden=false;h.classList.add("folds");b.onclick=function(){'
           'b.setAttribute("aria-expanded",h.classList.toggle("open"))};h.onkeydown=function(e){if(e.key==="Escape"&&h.classList.contains("open")){'
           'b.click();b.focus()}}})(document.currentScript.parentNode)')


def site_header(prefix="", active=""):
    """The menu bar on every page; `prefix` is the way back to the site's root ("" or "../")."""
    links = []
    for label, href, key in NAV:
        url = (prefix + href) or "./"
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{url}"{cur}>{label}</a>')
    links.append(f'<a href="{GITHUB_ME}">GitHub &#8599;</a>')
    return (f'<header class="site-head"><div class="wrap"><a class="brand" href="{prefix or "./"}">'
            f'<span class="brand-mark">{AUTHOR}</span></a>'
            f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" hidden>Menu</button>'
            f'<nav class="site-nav" id="site-nav" aria-label="Site">{"".join(links)}</nav></div>'
            f'<script>{MENU_JS}</script></header>')


def site_footer(prefix=""):
    home = prefix or "./"
    by_email = f'\n<li><a href="{prefix}subscribe.html">Stories by email</a></li>' if SIGNUP else ""
    return f"""<footer class="site-foot"><div class="wrap">
<div class="f-brand"><p class="brand-mark">{AUTHOR}</p><p>Student and independent researcher in New York, building the
Artificial Civilization Laboratory and Bob.</p><p class="f-motto">Nature is programmed. History is written by nobody.</p></div>
<div><h4>Explore</h4><ul><li><a href="{home}">Home</a></li><li><a href="{prefix}projects.html">Projects</a></li>
<li><a href="{prefix}notes/">Notes from the lab</a></li><li><a href="{prefix}about.html">About</a></li>{by_email}
<li><a href="{MEDIUM}">Stories on Medium</a></li></ul></div>
<div><h4>Projects</h4><ul><li><a href="{prefix}acl.html">ACL</a></li><li><a href="{prefix}bob.html">Bob's brain</a></li>
<li><a href="{CRADLE}">Cradle</a></li><li><a href="{AMAZON}">The book</a></li></ul></div>
<div><h4>Code</h4><ul><li><a href="{GITHUB_ME}">GitHub</a></li><li><a href="{GITHUB}">ACL records</a></li>
<li><a href="{MINDLAB}">Mind Lab records</a></li></ul></div>
<p class="f-small">&copy; 2026 {AUTHOR} &middot; updated {TODAY}</p>
</div></footer>{counter()}"""


def shell(path, title, desc, body, ld, body_class, og_type="website", extra_head=""):
    """A full page (home, projects, ACL) with the shared head."""
    canon = BASE + ("" if path == "index.html" else path)
    (HERE / path).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{extra_head}<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}img/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="img/favicon-180.png">
<meta name="theme-color" content="#f2eadb">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..600&family=Patrick+Hand&family=Alegreya+Sans+SC:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=59">
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body class="{body_class}">
{body}
</body>
</html>
""", encoding="utf-8")


ICON = {  # small line icons for the side buttons (16 x 16, drawn here)
    "projects": '<path d="M1.8 4.2h4.3l1.5 1.6h6.6v7.4H1.8z"/>',
    "notes": '<path d="M3 13.2l.9-3.1 7.2-7.2 2.2 2.2-7.2 7.2zM9.8 4.2l2.2 2.2"/>',
    "bob": '<circle cx="8" cy="8" r="6.2"/><circle cx="6" cy="7" r=".7" fill="currentColor"/>'
           '<circle cx="10" cy="7" r=".7" fill="currentColor"/><path d="M5.8 9.8c1.2 1.1 3.2 1.1 4.4 0"/>',
    "film": '<rect x="1.8" y="3" width="12.4" height="10" rx="1.2"/><path d="M6.6 5.9v4.2l3.6-2.1z" fill="currentColor"/>',
    "book": '<path d="M8 4.2C6.8 3.3 4.8 3 2 3.2v9.4c2.8-.2 4.8.1 6 1 1.2-.9 3.2-1.2 6-1V3.2c-2.8-.2-4.8.1-6 1zM8 4.2v9.4"/>',
    "about": '<circle cx="8" cy="5.4" r="2.6"/><path d="M2.8 14c.4-2.9 2.6-4.6 5.2-4.6s4.8 1.7 5.2 4.6"/>',
    "medium": '<g fill="currentColor" stroke="none"><circle cx="4.6" cy="8" r="4.1"/><ellipse cx="11.2" cy="8" rx="2.05" ry="3.9"/>'
              '<ellipse cx="14.8" cy="8" rx=".75" ry="3.5"/></g>',
    "github": '<path fill="currentColor" stroke="none" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17'
              '.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53'
              '.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31'
              '-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04'
              ' 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54'
              ' 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>',
}


def side_button(href, label, icon):
    return (f'<a href="{href}"><svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{ICON[icon]}</svg>'
            f'<span>{label}</span></a>')


NOTES_NEWEST = list(reversed(note_posts(GITHUB, MINDLAB)))
NOTE_ROWS = "".join(f"""<li><a href="notes/{n['slug']}.html"><time datetime="{n['date']}">{nice(n['date'])}</time>
<span><span class="t">{n['title']}</span><span class="s">{n['summary']}</span></span></a></li>
""" for n in NOTES_NEWEST[:3])

THOUGHTS_DESC = f"Sentences by {AUTHOR} about worlds, minds, Bob and life. Thoughts, not findings."
shell("thoughts.html", f"Thoughts | {AUTHOR}", THOUGHTS_DESC, f"""{site_header("", "thoughts")}
<main class="thoughts"><div class="wrap">
<header class="page-head"><h1>Thoughts</h1>
<p class="sec-lede">Sentences from my own notebook. Open one to read the story behind it. They are thoughts, not findings, and
some of them may be wrong.</p></header>
{"".join(f"<section><h2>{h}</h2>{sayings(items, nice)}</section>" for h, items in groups())}
</div></main>
{site_footer("")}""", [{"@context": "https://schema.org", "@type": "WebPage", "name": "Thoughts", "url": BASE + "thoughts.html",
                       "author": {"@type": "Person", "name": AUTHOR, "url": BASE}}], "me-page")

# The personal home page (22 Dec 2026), in the creator's own voice, after danielmiessler.com
HOME_TITLE = f"{AUTHOR} | Independent researcher, New York"
HOME_DESC = (f"{AUTHOR} is a student and independent researcher in New York who builds the Artificial Civilization "
             "Laboratory (ACL), a world where only nature is programmed, and Bob, a small brain that learns only from "
             "its own life.")
HOME_LD = [{"@context": "https://schema.org", "@type": "WebSite", "name": AUTHOR, "url": BASE},
           {"@context": "https://schema.org", "@type": "Person", "name": AUTHOR, "alternateName": AUTHOR_ALT,
            "url": BASE, "description": HOME_DESC,
            "knowsAbout": ["artificial intelligence", "artificial life", "agent-based simulation", "neural networks"],
            "sameAs": [GITHUB_ME, MEDIUM, GITHUB, MINDLAB, AMAZON]}]
SIDE = (f"""<div class="side-main">{side_button("projects.html", "Projects", "projects")}{side_button("bob.html", "Bob's brain", "bob")}"""
        f"""{side_button("notes/", "Notes", "notes")}</div>
<div class="side-more">{side_button("acl.html#film", "The ACL film", "film")}{side_button(AMAZON, "The book", "book")}"""
        f"""{side_button(MEDIUM, "Medium", "medium")}{side_button(GITHUB_ME, "GitHub", "github")}{side_button("about.html", "About me", "about")}</div>""")
# Bob's atlas, where nobody can miss it (31 Dec 2026, the creator: "put that somewhere noticable"): a piece of his land that moves, right after the question.
WATCH = """<div class="watch" data-land="atlas/window.json">
<a class="watch-land" href="atlas.html?night" aria-label="Watch Bob: open his atlas"><canvas></canvas></a>
<button class="watch-stop" type="button" hidden>Pause</button>
<div class="watch-row"><p>A recording of some Bobs looking for food. Orange fruit feeds them, purple makes them hungrier. Nobody told them.</p><a class="watch-go" href="atlas.html?night">Watch Bob</a></div>
</div>
<script src="watch.js?v=2" defer></script>"""

# One real family's brain, moving (31 Dec 2026, the creator: "put that picture into website ... build and add some animations"); family.js draws it.
RECORDS = "https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/"
FAMILY = """<figure class="fig family" data-family="family.json" hidden>
<div class="fam-top"><canvas class="fam-brain" aria-hidden="true"></canvas>
<div class="fam-say"><p class="fam-gen">The first parent</p>
<p><b class="fam-cells">24</b> brain cells</p><p>keeps <b class="fam-moments">5,000</b> moments</p><p><b class="fam-size">1.0 times</b> the size of the first parent&rsquo;s brain</p>
<button type="button">Play</button></div></div>
<div class="fam-plot"><canvas aria-hidden="true"></canvas><input type="range" min="0" max="81" step="1" value="0" aria-label="Generation"></div>
<figcaption>Each dot is a brain cell, orange when it is new. Each mark on the ring is 100 moments he can keep. The blue line is
the size of the whole brain, cells and memory together; the thin lines are families in 13 other lands. Drag to go back and forth.</figcaption></figure>
<script src="family.js?v=2" defer></script>"""

HOME_BODY = f"""{site_header("", "home")}
<main class="me">
<div class="me-grid">
<div class="me-main intro">
<h1 class="only-read">Abdurashid Khudoyberdiev, independent researcher</h1>
<p class="hi">Hi,</p>
<p>My name is <a href="about.html">{AUTHOR}</a>. I'm a student and an independent researcher in
New York. I've been working on this since September 2026.</p>
<p class="ask">I want to find out one thing: <span>can a mind that thinks for itself, and a culture that builds on itself, grow from
nothing but simple laws of nature, with no answers written in?</span></p>
{WATCH}
<p>So first I built <a href="acl.html">a world of early people</a> where only nature is programmed. They survived for
centuries, but about nine in ten of their useful inventions died with the person who made them. The world was fine.
The minds were too simple.</p>
<p>Now I'm building <a href="bob.html">Bob</a>, a small brain that learns only from his own life. There is no language
model inside him, and nobody tells him what anything means. He has lived as a button presser, a snake, a snake in
3D, and a <a href="notes/without-eyes.html">snake with no eyes</a>. If you want to feel how little he gets, <a
href="be-bob.html">be Bob for three minutes</a>.</p>
<p>I write down what happens, including what fails, in my <a href="notes/">notes from the lab</a>. My main studies
are planned and frozen before there is any data, attacked by a panel of AI reviewers, and checked twice. Most answers are
\u201cno\u201d, and they stay in the record.</p>
<p>I use AI tools as assistants for coding, checking and review. The questions, the decisions and the direction are
mine.</p>
</div>
<aside class="side" aria-label="Links">{SIDE}</aside>
<div class="me-main me-rest">

<section class="me-sec">
<h2>What I'm working on now</h2>
<ul class="now">
<li><strong>A copy of Bob did better in all three of his worlds.</strong> This copy learns straight from relief: what he sensed and
did just before his hunger went down. I tested it with 120 new Bobs and 24 new lands, and the plan was locked before the first
one was born. In Snake the copy ate about 9 apples a life, against about 6. In Button World he was much less hungry, and in the
land he had almost four times as many children. But random presses are still better than him in Button World. This way of
learning is not my invention, and my main Bob has not changed yet.</li>
<li><strong>The land chose, not me.</strong> Children could inherit how much they trust a new part of the brain, one that learns
what each move brings. The first ones did not use it at all. After about 40 generations, every land that lived on was full of
Bobs who trust it. I built the part, the land did the choosing. Bigger brains were a different story: they grew where growing
was free, but I could not see that they lived better.</li>
<li><strong>Something bad now, something good later.</strong> I made a land with cold water. Going in makes Bob hungrier at once, and
a meal comes after it. When the meal came right away, he went in. I asked again with new Bobs, and for him I could not show it a second
time. When it comes 5 or 20 steps later, I could not show it in either look, even though it would be worth it. These are early
looks. So my question is still: how does a mind learn to look further ahead?</li>
</ul>
<p class="updated">Updated {nice(NOW_DATE)}</p>
</section>

<section class="me-sec">
<h2 id="family">One family, 81 generations</h2>
<p class="sec-lede">Bobs have children in their land. A child gets the way its parent's brain is built, with small random changes, but not
what the parent learned. This is one real family, from the first parent to the newest child.</p>
{FAMILY}
<p class="aside-line">Nobody told the brains to grow. Here a bigger brain cost nothing. But I could not see that the bigger ones lived better. <a
href="bob.html#family">More about it</a></p>
</section>

<section class="me-sec">
<div class="sec-head"><h2>Thoughts</h2><a class="text-link" href="thoughts.html">All thoughts &rarr;</a></div>
<p class="updated">My own sentences. Some of them may be wrong.</p>
{sayings(home_items(), nice)}
</section>

<section class="me-sec">
<div class="sec-head"><h2>Latest notes</h2><a class="text-link" href="notes/">All notes &rarr;</a></div>
<ul class="note-rows">
{NOTE_ROWS}</ul>
</section>
{signup_box()}
</div>
</div>
</main>
{site_footer("")}"""
shell("index.html", HOME_TITLE, HOME_DESC, HOME_BODY, HOME_LD, "me-page",
      extra_head='<meta name="google-site-verification" content="A2cUnqQfhJHbxhupCtxqF2Zxo8TpFhgormO1F3wDHWM">\n')


def cradle_sketch():
    sk = Sketch(640, 360, 211, "A small child standing among three grown-ups, drawn by hand.")
    sk.wash_poly([(0, 0), (640, 0), (640, 360), (0, 360)], WASH["sage"])
    sk.line(40, 300, 600, 300, color=LINE["sage"], width=2.4)
    for x, sc in ((170, 2.2), (300, 2.3), (480, 2.2)):
        _person(sk, x, 236, sc)
    _person(sk, 390, 262, 1.25)
    sk.text(390, 120, "?", size=44, color=LINE["bronze"])
    return sk.svg()


PROJECT_CARDS = f"""<article class="card">
<a class="card-img" href="acl.html"><img src="img/scene_fire.jpg" alt="Early people around a fire by the sea in ACL" width="1280" height="720" loading="lazy"></a>
<div class="card-body">
<p class="tag">The world &middot; since September 2026</p>
<h3><a href="acl.html">Artificial Civilization Laboratory (ACL)</a></h3>
<p>A world of early people where only nature is programmed: bodies, senses and physics. They survived for centuries,
but most of their inventions died with them. The world is frozen while the minds are rebuilt.</p>
<p class="more"><a href="acl.html">Project page &rarr;</a><a href="acl.html#film">The film &rarr;</a><a href="{GITHUB}">Code and records &rarr;</a></p>
</div>
</article>
<article class="card">
<a class="card-img" href="bob.html"><img src="img/notes/snake3d.jpg" alt="Bob as a green snake on three stacked boards" width="600" height="445" loading="lazy"></a>
<div class="card-body">
<p class="tag">The mind &middot; Mind Lab, since November 2026</p>
<h3><a href="bob.html">Bob's brain</a></h3>
<p>A small neural network that learns only from his own life, with no language model inside. One shared core moves
from body to body: a button presser, a snake, a snake in 3D, and a snake with no eyes.</p>
<p class="more"><a href="bob.html">Project page &rarr;</a><a href="atlas.html">Watch Bob &rarr;</a><a href="notes/">Notes &rarr;</a><a href="{MINDLAB}">Code and records &rarr;</a></p>
</div>
</article>
<article class="card">
<a class="card-img sketch" href="{CRADLE}">{cradle_sketch()}</a>
<div class="card-body">
<p class="tag">A sister project</p>
<h3><a href="{CRADLE}">Cradle</a></h3>
<p>Can a learning child keep up with an ordinary life among AI people?</p>
<p class="more"><a href="{CRADLE}">Code and records &rarr;</a></p>
</div>
</article>
<article class="card">
<a class="card-img cover" href="{AMAZON}"><img src="img/book_cover.jpg" alt="Cover of The World That Nobody Wrote, Part One" width="600" height="900" loading="lazy"></a>
<div class="card-body">
<p class="tag">The book</p>
<h3><a href="{AMAZON}">The World That Nobody Wrote, Part One</a></h3>
<p>How I tried to build a civilization instead of simulating one: the story of ACL's first stage, in my own words.</p>
<p class="more"><a href="{AMAZON}">Get it on Amazon &rarr;</a></p>
</div>
</article>"""
PROJECTS_BODY = f"""{site_header("", "projects")}
<main class="projects">
<div class="wrap">
<header class="page-head">
<p class="eyebrow">Projects</p>
<h1>What I'm building</h1>
<p class="sec-lede">One question, a few projects. The code and the record of every study are open.</p>
</header>
<div class="cards two">
{PROJECT_CARDS}
</div>
</div>
</main>
{site_footer("")}"""
shell("projects.html", f"Projects | {AUTHOR}", "The projects of " + AUTHOR + ": the Artificial Civilization "
      "Laboratory (ACL), Bob's brain (Mind Lab), Cradle and the book The World That Nobody Wrote.",
      PROJECTS_BODY, [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Projects", "url": BASE +
                       "projects.html", "author": {"@type": "Person", "name": AUTHOR, "url": BASE}}], "me-page")

# --------------------------------------------------------------------------------------------------------------------
# Two reading pages (11 Dec 2026, the creator: "we should add our new things there"): Bob's brain, and the researcher.
# The home page stays one screen; these are plain articles on the same parchment. Every number is from a final,
# blind-recomputed study record (Mind Lab: brain_v2/*/findings.md; ACL: experiments/INDEX.md).
def article(path, title, description, body, ld, active="", robots=""):
    (HERE / path).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
{'<meta name="robots" content="' + robots + '">' + chr(10) if robots else ""}<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="article">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}img/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.ico" sizes="any">
<meta name="theme-color" content="#eae0cd">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..600&family=Alegreya+Sans+SC:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=59">
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body class="reading">
{site_header("", active)}
<article class="sheet">
{body}
</article>
{site_footer("")}
</body>
</html>
""", encoding="utf-8")


# ACL's own page (26 Dec 2026, the creator: "just make ordinary page just like other pages"): a plain article like Bob's.
# Records: raft E1; water vessel E6 (autopsy.md); inventions CA1; partners F1 and F2; sight SA1.
article("acl.html", TITLE, DESCRIPTION, f"""
<header>
<p class="kicker">ACL · the world, since September 2026</p>
<h1>ACL: a world where only nature is programmed</h1>
<p class="lede">Can civilization and intelligence grow from nature alone? To find out, I built the Artificial
Civilization Laboratory: a world of early people where only bodies, senses and physics are programmed. There is no list
of inventions, no reward for inventing, and no language model. Everything else has to be learned.</p>
</header>

<h2>What ACL is</h2>
<p>Twenty people wake up on a set of islands knowing nothing. They get hungry, tired and cold, find partners, raise
children and grow old. Stone can be struck, wood floats, seeds grow. Whatever they come to make, believe or pass on,
they find for themselves, or it never exists. <strong>Nature is programmed. History is written by nobody.</strong></p>

<figure class="fig photo" id="film"><video controls preload="none" playsinline poster="img/scene_fire.jpg" width="1280" height="720" aria-label="The ACL film">
<source src="img/acl_film.mp4?v=2" type="video/mp4">Your browser cannot play this video.</video>
<figcaption>The ACL film, under three minutes.</figcaption></figure>

<h2>What happened in their worlds</h2>
<ul class="can">
<li><strong>They lived for centuries.</strong> But not every world made it. Many small ones died out, mostly because
people could not find partners, not because of hunger.</li>
<li><strong>They invented the raft in their first year,</strong> and almost never used it.</li>
<li><strong>Someone made a water vessel, and it was never filled.</strong> The person who had it was never thirsty, and
the thirsty people had none.</li>
</ul>

<h2>What went wrong</h2>
<ul class="cannot">
<li><strong>Nobody built on anybody else's work.</strong> About nine in ten useful inventions were never learned by
anyone but the person who made them, and died with that person.</li>
</ul>
<p>The world was fine. The minds were too simple. So in November 2026 I froze the world and started building a mind from
scratch. His name is <a href="bob.html"><strong>Bob</strong></a>, and one day he should go back to ACL.</p>

<h2>How it is kept honest</h2>
<p>There are about 190 studies in ACL so far. For the main ones I write down what counts as a yes before there is any
data, AI models attack the plan, and then it is frozen. Most answers are no, and they stay in the
<a href="{GITHUB}/blob/master/experiments/INDEX.md">public list of every study</a>.</p>

<h2 id="book">The book</h2>
<div class="book-row"><img src="img/book_cover.jpg" alt="Cover of The World That Nobody Wrote, Part One" width="600" height="900" loading="lazy">
<p><strong>The World That Nobody Wrote, Part One</strong> is the story of ACL's first stage, in my own words: building a
world with no answers written in, and what happened to the people who lived in it. You can get it on
<a href="{AMAZON}">Amazon</a> or <a href="{GOOGLE_PLAY}">Google Play</a>.</p></div>

<p class="links"><a href="{GITHUB}">ACL code and every study record</a> · <a href="bob.html">Bob's brain</a> ·
<a href="notes/">Notes from the lab</a> · <a href="{CRADLE}">Cradle</a></p>
""", active="projects", ld=LD)

BOB_DESC = ("Bob is a tiny neural network brain that learns only from its own life: no language model, no answers "
            "written in. What it can do, what it cannot do yet, and how each step is tested.")
article("bob.html", "Bob: building a mind one part at a time | ACL", BOB_DESC, f"""
<header>
<p class="kicker">Mind Lab · the brain behind ACL</p>
<h1>Bob: building a mind one part at a time</h1>
<p class="lede">ACL's people survived, found partners and lived for centuries, but they never built on what they
learned: about nine in ten useful inventions died with the person who made them. The world was not the problem. The
minds were. So in November 2026 I froze the world and started building a mind from scratch. I call him Bob.</p>
</header>

<h2>What Bob is</h2>
<p>Bob is a very small neural network, about ten thousand numbers, nothing like a large AI model, and <strong>no language
model inside</strong>. Nobody tells him what anything means. Only two things push him: his body's feelings (today that is
only hunger), and a pull toward things he is still getting better at or has not tried for a long time, a kind of curiosity based on
Pierre-Yves Oudeyer's idea of learning progress. How he learns, remembers and looks a few steps ahead is built in too. What anything means is
not. That he has to find out by living.</p>
<p>His brain is <strong>portable</strong>: one shared core of 6,777 numbers that can move from body to body, with a
small extra part for each new body. So far he has lived as a button presser, as a snake, and as a snake in 3D. The goal
is a brain that keeps learning in any world, with any body, and then goes back to ACL.</p>

<figure class="fig photo brain-play"><div class="brain-box"><a href="img/bob_brain.webp"><img src="img/bob_brain.webp" srcset="img/bob_brain_900.webp 900w, img/bob_brain.webp 1560w" sizes="(max-width: 760px) 100vw, 622px" alt="A drawing of one Bob's brain. On the left, dots for what he senses in eight directions and his hunger. In the middle, a ring of 24 cells inside a ring of 200 small cells, 19 of them active. On the right, his three moves; go left, toward the food, is green." width="1560" height="1352" loading="lazy"></a></div>
<div class="brain-row" hidden><span>The order is real, the speed is not.</span><button type="button">Play again</button></div><figcaption>One real moment in one Bob's brain. He is hungry, there is good food one step to his left, and he goes left.</figcaption></figure>
<script src="brain_play.js?v=1" defer></script>
<p>Each line shows how much one cell pushed another at that moment: the thicker, the stronger. Blue pushes up, orange
pushes down, and an orange line into a move means he expects less hunger from it. This Bob is from a test: the outer ring, 200 cells
wired like a fly's, is not in the standard Bob yet. The drawing is simpler than the real thing. Some in-between steps
are joined into one line, the names are mine (he only gets numbers), and the part that imagines three steps ahead and
makes the choice is left out.</p>

<p>Want to feel how little he gets? <a href="be-bob.html"><strong>Be Bob for three minutes</strong></a>, a small game.</p>
<p>Want to watch him? <a href="atlas.html"><strong>Bob's atlas</strong></a> has recordings of him in seven worlds. You can follow
one Bob, see his hunger, and see what reaches his nose. They were made for watching, not as results.</p>

<aside class="callout new">
<p class="badge">New &middot; December 2026</p>
<h2>A fresh start, without hidden help</h2>
<p>On 18 December I found that my code had been quietly helping the first Bob: a parent whose moves I had written,
reflexes that knew where food was, a map seen from above, the meaning of a cry written straight into his memory. It
made him look smarter than he was. So I started the portable brain from scratch, with every built-in part on one short
written list. The story is in <a href="notes/secret-help.html">When I was secretly helping my AI</a>.</p>
</aside>

<h2 id="family">One family, 81 generations</h2>
<p>Many Bobs live in one land, where food is limited and a child costs food. A child gets the way its parent's brain is built, with
small random changes, but not what the parent learned. This is one real family, from the first parent to the newest child.</p>
{FAMILY}
<p>Nobody told the brains to grow. In this land a bigger brain cost nothing, and in all 14 lands that lived on, brains ended bigger than the
first parent's: about 2.6 times in the middle, more than luck alone makes them. Where a bigger brain cost a lot of food, they shrank. But
bigger was not better yet: I could not see that the bigger ones lived better (<a href="{RECORDS}long_look_v1.md">the record</a>). This
family stopped at 96 cells for a while, because that is the most my program allows.</p>

<h2>What he can do now</h2>
<ul class="can">
<li><strong>Find food with only a nose.</strong> Without eyes, new Bobs learned which smell is good and which is bad. They
scored <span class="num">83 of 100</span> before they moved to another place and <span class="num">74</span> when they came back, where 0 is
guessing. 75 of 96 did everything alone. This is a second Bob with a changed brain (<a href="notes/worm-exam.html">the worm
exam</a>).</li>
<li><strong>Come home and live well.</strong> My main Bob got a better way to go back over old memories. In a test with 720 new
Bobs he lives <span class="num">164 steps</span> a life in Snake after his trips to another world, against 122 before the
change, and eats 5.2 apples, against 3.4 (<a href="{MINDLAB}/blob/master/design/portable_brain/findings_who_lives_best.md">the
test</a>).</li>
<li><strong>Learn straight from relief (a copy of him).</strong> The copy connects what he sensed and did with his hunger going
down. In a test with 120 new Bobs and 24 new lands, planned before the first one was born, he ate <span class="num">9.4</span> apples a
life in Snake against 5.6 for my main Bob, was less hungry in Button World (4.9 of 100 against 11.2), and had 233 children for
every 100 Bobs against 60. When I mixed up his reliefs, all of it was gone. Random presses still do better in Button World (4.0)
(<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/life_lines_v2.md">the test</a>). My main Bob has not changed.</li>
<li><strong>Tell neighbors apart by smell (the copy, an early look).</strong> I put him between two other bodies. One always took the
food, the other always left it. Nobody told him which was which. After a while he went to the side of the one who leaves it, and when they
swapped roles, he learned it again the other way round. He did not learn to stay away from the one who takes
(<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/who_is_who_v1.md">the record</a>).</li>
<li><strong>Come to a call (the copy, an early look).</strong> A sound means nothing to him until something good follows it. About half of
24 Bobs learned to come when another body calls (<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/voice_v1.md">the record</a>).</li>
<li><strong>Learn Snake from nothing.</strong> Random moves get about 0.3 apples per life. Bob got 0.85 at first, and
<span class="num">7.83</span> after I fixed a bug that made crashing look better than staying alive (<a
href="notes/death-loophole.html">the story</a>).</li>
<li><strong>Learn 3D Snake.</strong> The brains I tested there reach an apple in <span class="num">42% to 55%</span> of
their lives. Random moves do in 3% to 4%.</li>
<li><strong>Start faster in a new body.</strong> A brain that lived in another world first did better in 3D Snake than
a fresh one: <span class="num">+7 points</span> on the hardest boards (<a href="notes/practice-transfer.html">the
test</a>).</li>
</ul>

<h2>What he cannot do yet</h2>
<ul class="cannot">
<li><strong>Adapt when the rules change.</strong> In Button World the buttons get new jobs every life. Bob used to get
stuck and survived 81% of his lives. Now the longer he hasn't tried something, the more it pulls him again, and he
survives 97% (<a href="{MINDLAB}/blob/master/portable/studies/curiosity_wake/findings.md">the test</a>). But random presses
still survive every life, and I see no sign yet that he learns the new jobs any better.</li>
<li><strong>Be good at everything with one brain.</strong> The Bob who passed the worm exam finds 36% fewer apples in Snake than
my main Bob. I tried one who might do both, and he came out a little worse in two things. The new copy is better in
three worlds, but he has not taken the worm exam yet.</li>
<li><strong>Want something when he needs nothing.</strong> In a land where he is always full, he looks for nobody, has no
favorite place and goes round in small circles (<a href="{MINDLAB}/blob/master/design/portable_brain/stays_full_v1.md">the
record</a>).</li>
<li><strong>Use another Bob.</strong> Some fruits are too hard for one body. Two Bobs do open them together sometimes, but
nothing shows that they learned it (<a href="{MINDLAB}/blob/master/design/portable_brain/new_acl_v1.md">the record</a>).</li>
<li><strong>Call for help himself.</strong> I gave the copy one more move, a sound, and a fruit that takes two to open. He comes when
others call, but I could not show that he learned to call (<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/voice_v1.md">the record</a>).</li>
<li><strong>Keep all he learned.</strong> After his first trip to another world my main Bob has about half of his Snake skill
left. He gets it back quickly, but he does lose it.</li>
<li><strong>Survive in Crafter.</strong> In this small Minecraft-like game every Bob lives only a little longer than random moves.
Zombies kill him, and he acts much the same when one stands beside him. (An early look, not a full
test.)</li>
<li><strong>Carry real skill from one world to another.</strong> Practice in flat Snake did not measurably help in 3D
Snake. What carried over was a general warm start, not Snake skill.</li>
<li><strong>Tell situations apart by himself.</strong> His curiosity still lumps "lamp on" and "lamp off" together. A
fix (version 1.2) was tested in December and did not work yet.</li>
<li><strong>Look far ahead.</strong> Cold water makes him hungrier at once, and a meal comes after it. When the meal came right away, he
went in the first time I looked, but with new Bobs I could not show it again. When it comes 5 or 20 steps later, I could not show
it in either look, even though it would be worth it. Copies who look further ahead did not clearly do better. (Early looks, not full tests:
<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/hungry_ground_v1.md">the first</a>, <a
href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/look_further_v1.md">the second</a>.)</li>
<li><strong>Choose goals of his own.</strong> Nothing I have seen shows it yet.</li>
</ul>

<h2>Older results, being run again</h2>
<p>The first Bob (November to mid-December) planned around walls, survived lands he had never seen, and prepared for a
warned winter (he survived it in 44 lives of 100, against 5 for an untrained Bob). That Bob had the hidden help
described above, so <strong>these results do not count until they are run again with a clean Bob</strong>. One clean
rerun is done: with that help removed, he still survived 77% of lives on new lands, and none when his learned meanings
were scrambled. The records stay public, with the audit beside them.</p>

<h2>How it is kept honest</h2>
<ul class="honest">
<li>The main studies' plans and predictions are frozen before any data exists.</li>
<li>Those plans are criticised by several AI models acting as a review panel first.</li>
<li>Their key results are recomputed independently, without seeing the original analysis.</li>
<li>Small early tests skip some of these steps, and their records say so.</li>
<li>Everything built into Bob is on one written list, and the code is checked against it.</li>
<li>Failures stay in the record. Most studies answer "no", and corrections are added openly, never rewritten.</li>
</ul>
<p>Across ACL, Mind Lab and Cradle (a sister project: can a learning child grow up among AI people?) there are now more
than 250 plans that were frozen before the runs.</p>

<aside class="callout next">
<h2>Next</h2>
<p>Children, again. After <a href="#family">the family above</a> I let children inherit one more thing: how much they trust a new part that learns what each move brings. The first ones
did not use it at all. After about 40 generations, all 15 lands that lived on were full of Bobs who trust it
(<a href="https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/fifth_number_v1.md">the record</a>). I built the part and opened the door. The land did the choosing. It was
one step, not endless growth.</p>
<p>Now, in a practice land, children inherit how much they remember and how far back a lesson reaches, and I watch what birth and
death choose. It is still running. One day, a real robot body.</p>
</aside>

<p class="links"><a href="notes/">Notes from the lab</a> · <a href="{MINDLAB}">Mind Lab code and every study record</a>
· <a href="{GITHUB}">ACL code and records</a> · <a href="{CRADLE}">Cradle</a> · <a href="{AMAZON}">The book about ACL's
first part</a></p>
""", active="projects", ld=[{"@context": "https://schema.org", "@type": "Article", "headline": "Bob: building a mind one part at a time",
       "description": BOB_DESC, "url": BASE + "bob.html", "dateModified": TODAY,
       "author": {"@type": "Person", "name": AUTHOR, "alternateName": AUTHOR_ALT, "url": BASE + "about.html"},
       "about": ["artificial intelligence", "neural networks", "cognitive architecture", "artificial life"]}])

ABOUT_DESC = (f"{AUTHOR} is an independent researcher and student in New York who builds the Artificial Civilization "
              "Laboratory (ACL) and Mind Lab, and wrote The World That Nobody Wrote.")
article("about.html", f"{AUTHOR} | Artificial Civilization Laboratory", ABOUT_DESC, f"""
<header>
<p class="kicker">About</p>
<h1>{AUTHOR}</h1>
<p class="aka">Also written {", ".join(AUTHOR_ALT[:-1])} or {AUTHOR_ALT[-1]}</p>
<p class="lede">I am a student and an independent researcher in New York. I want to know whether a mind that thinks for itself, and a culture that builds on itself, can grow from
nothing but simple laws of nature, with no answers written in.</p>
</header>

<h2>Projects</h2>
<ul>
<li><strong><a href="acl.html">Artificial Civilization Laboratory (ACL)</a></strong>: a world of early people where only
nature is programmed. About 190 studies so far, 151 of them with a plan frozen before the run.</li>
<li><strong><a href="bob.html">Mind Lab</a></strong>: building Bob, a small neural brain that learns only from its own
life, one ability at a time.</li>
<li><strong><a href="{CRADLE}">Cradle</a></strong>: can a learning child keep up with an ordinary life among AI
people?</li>
<li><strong><a href="{AMAZON}">The World That Nobody Wrote, Part One</a></strong>: the book about ACL's first stage.</li>
</ul>

<h2>How I work</h2>
<p>My main studies are planned and frozen before any data, criticised by a panel of AI models, and recomputed
independently. I use AI tools as assistants for coding, checking and review. The questions, decisions and direction are
mine. Failures stay in the record.</p>

<p class="links"><a href="{MEDIUM}">Medium</a> · <a href="{ORCID}">ORCID</a> · <a href="https://github.com/abu4evere">GitHub</a> · <a href="{GITHUB}">ACL records</a> ·
<a href="{MINDLAB}">Mind Lab records</a> · <a href="{AMAZON}">The book on Amazon</a></p>
""", active="about", ld=[{"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE + "about.html", "dateModified": ABOUT_CHANGED,
       "mainEntity": {"@type": "Person", "name": AUTHOR, "alternateName": AUTHOR_ALT, "url": BASE + "about.html",
                      "description": ABOUT_DESC,
                      "knowsAbout": ["artificial life", "agent-based simulation", "neural networks",
                                     "cognitive science", "cultural evolution"],
                      "sameAs": [ORCID, "https://github.com/abu4evere", MEDIUM, GITHUB, MINDLAB, AMAZON]}}])


if SIGNUP:
    article("subscribe.html", f"New stories by email | {AUTHOR}", f"Get the new stories and notes by {AUTHOR} by email: about "
            "Bob, about a world with its own people, and about the questions they leave.", subscribe_body(),
            ld=[{"@context": "https://schema.org", "@type": "WebPage", "name": "New stories by email", "url": BASE + "subscribe.html"}])
    for _path, _name, _body in (("signed-up.html", "One more click", signed_up_body()),
                                ("confirmed.html", "You\u2019re on the list", confirmed_body())):
        article(_path, f"{_name} | {AUTHOR}", "New stories by email.", _body, robots="noindex",
                ld=[{"@context": "https://schema.org", "@type": "WebPage", "name": _name, "url": BASE + _path}])


def redirect(path):
    """A link already shared to an old ACL page lands on ACL's project page."""
    target = "../" * path.count("/") + "acl.html"
    out = HERE / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{TITLE}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}acl.html">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}");</script>
</head><body><p><a href="{target}">{TITLE}</a></p></body></html>
""", encoding="utf-8")


for _p in OLD_PAGES:
    redirect(_p)

# The blog (22 Dec 2026): notes/, built by make_notes.py
NOTES = build_notes(BASE, AUTHOR, AUTHOR_ALT, GITHUB, MINDLAB, TODAY, site_header, site_footer)
THOUGHT_PAGES = build_thoughts(BASE, AUTHOR, notes_page, site_header, site_footer, nice, HERE)
GAME = build_game(BASE, AUTHOR, article)

(HERE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in ("", "acl.html", "projects.html", "bob.html", GAME, "atlas.html", "thoughts.html", "about.html", *(["subscribe.html"] if SIGNUP else []), *NOTES, *THOUGHT_PAGES))
    + "</urlset>\n", encoding="utf-8")
(HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
(HERE / ".nojekyll").write_text("", encoding="utf-8")
(HERE / "llms.txt").write_text("\n".join([
    f"# {AUTHOR}",
    "",
    f"> {HOME_DESC} Also written {', '.join(AUTHOR_ALT)}.",
    "",
    f"- [Home]({BASE}): who I am and what I am working on now",
    f"- [Projects]({BASE}projects.html)",
    f"- [ACL: {NAME}]({BASE}acl.html): {DESCRIPTION} An agent-based world of hunter-gatherers: no list of inventions, "
    "no reward for inventing, no language models.",
    f"- [Bob's brain]({BASE}bob.html): Mind Lab, a small neural brain that learns only from its own life",
    f"- [Be Bob]({BASE}{GAME}): a three-minute game with the rules of one of Bob's worlds",
    f"- [Bob's atlas]({BASE}atlas.html): recordings of Bob in seven of his worlds, made for watching",
    f"- [Notes from the lab]({BASE}notes/): short posts about building Bob, in plain words",
    f"- [Thoughts]({BASE}thoughts.html): sentences of mine about worlds, minds and life; thoughts, not findings",
    f"- [About]({BASE}about.html)",
    f"- [ACL code and every experiment record]({GITHUB}) (public; all rights reserved)",
    f"- [Mind Lab code and records]({MINDLAB})",
    f"- [The book: The World That Nobody Wrote, Part One]({AMAZON})",
]) + "\n", encoding="utf-8")
print("built the site for", BASE)

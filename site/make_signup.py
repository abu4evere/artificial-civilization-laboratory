"""New stories by email, and the visitor counter (24 Dec 2026, the creator: "put the like sign-up page to the website ... so we can
send them email. Also, let me know how can I see how many users interacting with the website").

The site is plain files with no server, so two services do the work. Both stay off until their code is written here:
- KIT_FORM: the number of the form at kit.com. Kit keeps the addresses, sends the emails and puts the unsubscribe link in them.
- COUNTER: the code at goatcounter.com. It counts visits without cookies.
SITE_PREVIEW=1 shows the form with no service behind it (only for looking at it on the PC)."""
import os

KIT_FORM = "10379935"
COUNTER = "khudoyberdiev"
PREVIEW = os.environ.get("SITE_PREVIEW") == "1"
ON = bool(KIT_FORM) or PREVIEW


def form(where):
    """A plain form that works without JavaScript; `where` keeps the field's id unique on the page."""
    action = f"https://app.kit.com/forms/{KIT_FORM}/subscriptions" if KIT_FORM else "#"
    return f"""<form class="signup-form" action="{action}" method="post">
<label for="email-{where}">Your email</label>
<div class="signup-row"><input id="email-{where}" type="email" name="email_address" required autocomplete="email"
placeholder="you@example.com"><button class="btn primary" type="submit">Sign up</button></div>
</form>"""


def signup_box(prefix=""):
    """The small box under every story and note, and on the home page."""
    if not ON:
        return ""
    return f"""<section class="signup" aria-label="New stories by email">
<h2>The next story, by email</h2>
<p>When I write a new one, I can send it to you.</p>
{form("box")}
<p class="signup-small">Only new stories and notes. One click and you are out. <a href="{prefix}subscribe.html">What happens
to your address</a></p>
</section>"""


def subscribe_body():
    counted = ("""
<h2>And the visits?</h2>
<p>I count how many people open each page, with <a href="https://www.goatcounter.com/">GoatCounter</a>. It uses no cookies, and
it does not tell me who you are.</p>""" if COUNTER or PREVIEW else "")
    return f"""
<header>
<p class="kicker">By email</p>
<h1>Get the next story</h1>
<p class="lede">I write short stories about Bob, about the world I built, and about the questions they leave me with. Leave
your email, and the next one comes to you.</p>
</header>
{form("page")}
<h2>What you get</h2>
<p>The new stories and notes from this website, as they come. Nothing else. There is no password and no account.</p>
<h2>What happens to your address</h2>
<p>It is kept by <a href="https://kit.com/privacy">Kit</a>, the service that sends the emails for me. I use it only for these
stories, and I do not give it to anybody else. Every email has a link at the bottom. One click, and you are off the list.</p>{counted}
"""


# The two pages after signing up (24 Dec 2026). Kit's own pages carry an advertisement for Kit; the form in Kit sends people here
# instead: signed-up.html after the form, confirmed.html after the button in the email.
AFTER = {"signed-up.html": ("purpose-needs-a-richer-world", "the-same-bob-twice", "brain-needs-a-body"),
         "confirmed.html": ("i-just-woke-up", "only-humans-forget", "we-have-to-be-inside")}


def stories(slugs):
    from make_thoughts import THOUGHTS, plain, strong
    by = {t[0]: t for t in THOUGHTS}
    return '<ul class="notes-list after">\n' + "".join(
        f'<li><a href="thoughts/{s}.html"><span class="t">{plain(by[s][4])}</span>'
        f'<span class="s">{strong(by[s][3])}</span></a></li>\n' for s in slugs) + "</ul>"


def signed_up_body():
    return f"""
<header>
<p class="kicker">By email</p>
<h1>One more click</h1>
<p class="lede">An email is on its way to you. Open it, click the button inside, and you are on the list.</p>
</header>
<p>Can\u2019t find it? Look in your spam folder. The sender is Abdurashid Khudoyberdiev.</p>
<h2>While you wait</h2>
{stories(AFTER["signed-up.html"])}
"""


def confirmed_body():
    return f"""
<header>
<p class="kicker">By email</p>
<h1>You\u2019re on the list</h1>
<p class="lede">Thank you. The next story will come to you.</p>
</header>
<h2>Until then</h2>
{stories(AFTER["confirmed.html"])}
"""


def counter():
    """On every page, from the footer."""
    if not COUNTER:
        return ""
    return (f'\n<script data-goatcounter="https://{COUNTER}.goatcounter.com/count" async '
            'src="//gc.zgo.at/count.js"></script>')

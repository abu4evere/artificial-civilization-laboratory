"""Be Bob (23 Dec 2026, the creator: "is it possible to put this into our website too?"): a small game with the rules of Bob's two houses
(Mind Lab, portable/worlds/two_houses.py; compared step by step before it went in). Everything runs in the visitor's browser; nothing is saved or sent.
make_site.py calls build_game(). BOB is what the real Bob did (Mind Lab, findings_two_houses.md, first try, 48 Bobs of today's kind; worked out twice)."""

PATH, TITLE = "be-bob.html", "Be Bob"
DESC = "Wake up in a room knowing nothing, find out which food is good, move to another house, and come home. Do you still know it? A three-minute game."
RECORD = "https://github.com/abu4evere/mindlab-brain/blob/master/design/portable_brain/findings_two_houses.md"
BOB = f"""<p><strong>Bob forgot his home.</strong> 48 Bobs lived in two houses like these. In the first house, a Bob's first bite was the
right food 95% of the time. Then he moved, and learned the second house too: 83%. Back home he was right only <strong>35%</strong> of the
time. That is worse than guessing, which gives 50%: he now followed the second house's rule at home. Bobs who never moved were still right 97% of the
time.</p>
<p class="small">This is a first look, in two small houses, with an earlier Bob. <a href="{RECORD}">The full record</a>. A changed Bob later kept
most of what he knew in <a href="notes/worm-exam.html">his worm exam</a>.</p>"""

STYLE = """<style>
.game { --c0: #e8b04b; --c1: #6fb7c9; --c2: #e07a5f; --c3: #a5c882; --night: #2c2622; margin: 26px 0 8px; }
.game [hidden] { display: none !important; }
.game section { scroll-margin-top: 112px; }
.game button { font: inherit; color: var(--charcoal); background: transparent; border: 1px solid var(--brown); border-radius: 4px; padding: 9px 18px; min-height: 46px; cursor: pointer; }
.game button:hover { background: rgba(143, 107, 62, 0.12); }
.game button.main { background: var(--charcoal); border-color: var(--charcoal); color: var(--ivory); }
.game button:focus-visible { outline: 3px solid var(--slate); outline-offset: 2px; }
.game .row { display: flex; flex-wrap: wrap; gap: 10px; }
.game .play { max-width: 420px; margin: 0 auto; }
.game canvas { display: block; width: 100%; }
.game #g-eyes { background: var(--night); border-radius: 10px; }
.game .small { font-size: 16px; color: var(--warm-gray); margin: 10px 0 4px; }
.game .bar { height: 14px; border: 1px solid var(--brown); border-radius: 7px; overflow: hidden; margin-bottom: 12px; }
.game .bar i { display: block; height: 100%; width: 30%; background: var(--charcoal); }
.game .moves { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.game .moves button { padding: 9px 4px; }
.game #g-note { min-height: 26px; text-align: center; }
.game h2.word { font-family: var(--font-display); font-size: 34px; line-height: 1.2; letter-spacing: 0; text-transform: none; color: var(--charcoal); margin: 0 0 8px; }
.game table { border-collapse: collapse; width: 100%; margin: 10px 0 18px; }
.game td { padding: 9px 4px; border-top: 1px solid var(--bronze-soft); vertical-align: top; }
.game td:last-child { text-align: right; font-weight: 600; white-space: nowrap; padding-left: 14px; }
.game #g-map { max-width: 440px; margin: 0 auto 18px; }
</style>"""

SCRIPT = r"""<script>
(() => {
// The rules of portable/worlds/two_houses.py: a room of 7 x 7, two foods, two of each; good -0.35, bad +0.2, hunger +1/200 a step, 600 steps a life.
const STEPS = [[-1,0],[0,1],[1,0],[0,-1]], RAYS = [[-1,0],[-1,1],[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1]], N = 7;
const rnd = n => Math.floor(Math.random() * n);
const mix = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const world = {
  reset() { this.at = [3,3]; this.heading = rnd(4); this.food = {}; this.hunger = .3; this.t = 0; this.over = false; for (const k of [0,1]) for (let i = 0; i < 2; i++) this.lay(k); },
  lay(kind) { const f = []; for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) if (!((r + "," + c) in this.food) && !(r === this.at[0] && c === this.at[1])) f.push(r + "," + c); this.food[f[rnd(f.length)]] = kind; },
  step(a) {
    this.heading = (this.heading + a + 3) % 4;
    const r = this.at[0] + STEPS[this.heading][0], c = this.at[1] + STEPS[this.heading][1]; let ate = -1;
    this.t++; this.hunger += 1 / 200;
    if (r >= 0 && r < N && c >= 0 && c < N) { this.at = [r,c]; const k = r + "," + c;
      if (k in this.food) { ate = this.food[k]; delete this.food[k]; this.hunger = ate === this.good ? Math.max(0, this.hunger - .35) : this.hunger + .2; this.lay(ate); } }
    this.hunger = Math.min(1, this.hunger); this.over = this.hunger >= 1 - 1e-9 || this.t >= 600; return ate; },
  see() { return RAYS.map((_, k) => { const [dr, dc] = RAYS[(2 * this.heading + k) % 8]; let [r, c] = this.at, d = 0;
    for (;;) { r += dr; c += dc; d++; if (r < 0 || r >= N || c < 0 || c >= N) return [this.look, d]; if ((r + "," + c) in this.food) return [2 + this.food[r + "," + c], d]; } }); }
};
const $ = q => document.querySelector("#g-" + q), box = document.querySelector(".game"), css = v => getComputedStyle(box).getPropertyValue(v).trim();
const pads = [...box.querySelectorAll("[data-b]")];
let hard, shape, wires, btn, homeLook, homeGood, place, bites, log, busy = false, playing = false;

function show(part) { for (const p of ["start", "play", "end"]) $(p).hidden = p !== part; }
function begin(h) {
  hard = h; shape = mix([0,1,2,3]); wires = mix([...Array(32).keys()]); btn = h ? mix([0,1,2]) : [0,1,2];
  homeLook = rnd(2); homeGood = rnd(2); place = 0; log = [[],[],[]]; bites = log[0];
  pads.forEach((b, i) => b.textContent = h ? ["1","2","3"][i] : ["\u2190 left","\u2191 ahead","right \u2192"][i]);
  $("note").textContent = ""; show("play"); $("play").scrollIntoView({block: "start"}); playing = true; enter();
}
function enter() { world.look = place === 1 ? 1 - homeLook : homeLook; world.good = place === 1 ? 1 - homeGood : homeGood; world.reset(); draw(); }
function glyph(x, g, X, Y, r) {
  x.fillStyle = x.strokeStyle = css("--c" + g); x.lineWidth = Math.max(4, r * .22); x.beginPath();
  if (g === 0) { x.arc(X, Y, r, 0, 7); x.fill(); }
  else if (g === 1) { x.rect(X - r * .85, Y - r * .85, r * 1.7, r * 1.7); x.stroke(); }
  else if (g === 2) { x.moveTo(X, Y - r * 1.1); x.lineTo(X + r, Y + r * .8); x.lineTo(X - r, Y + r * .8); x.closePath(); x.fill(); }
  else { x.moveTo(X, Y - r * 1.15); x.lineTo(X + r * 1.15, Y); x.lineTo(X, Y + r * 1.15); x.lineTo(X - r * 1.15, Y); x.closePath(); x.stroke(); }
}
function draw() {
  const x = $("eyes").getContext("2d"), s = world.see(); x.clearRect(0, 0, 880, 880);
  if (hard) {
    const v = Array(32).fill(0); s.forEach(([k, d], i) => v[wires[i * 4 + k]] = 1 / d);
    v.forEach((u, i) => { const X = 60 + (i % 8) * 96, Y = 90 + Math.floor(i / 8) * 190; x.strokeStyle = "#75695c"; x.lineWidth = 3; x.strokeRect(X, Y, 70, 130);
      x.fillStyle = "#f2eadb"; x.fillRect(X, Y + 130 * (1 - u), 70, 130 * u); x.fillStyle = "#c9bca8"; x.font = "30px Georgia, serif"; x.textAlign = "center"; x.fillText(u.toFixed(2), X + 35, Y + 165); });
  } else {
    s.forEach(([k, d], i) => { const a = i * Math.PI / 4 - Math.PI / 2; glyph(x, shape[k], 440 + Math.cos(a) * 315, 440 + Math.sin(a) * 315, 14 + 66 / d); });
    x.fillStyle = "#f2eadb"; x.beginPath(); x.moveTo(440, 392); x.lineTo(474, 474); x.lineTo(440, 456); x.lineTo(406, 474); x.closePath(); x.fill();
  }
  $("h").style.width = 100 * world.hunger + "%";
}
function move(b) {
  if (!playing || busy) return;
  const ate = world.step(btn[b]); if (ate >= 0) bites.push(ate === world.good); draw(); $("note").textContent = "";
  // on to the next house when the last five bites were right (at least ten bites), or after 25; back home five bites are enough
  const known = bites.length >= 10 && bites.slice(-5).every(Boolean), leave = ate >= 0 && (place === 2 ? bites.length >= 5 : known || bites.length >= 25);
  if (leave || world.over) { busy = true; setTimeout(() => { busy = false; if (leave) { if (place === 2) return finish(); place++; bites = log[place]; } enter(); $("note").textContent = "A new life begins."; }, 450); }
}
function finish() {
  playing = false; show("end"); $("end").scrollIntoView({block: "start"});
  const [a, b, c] = log, ok = l => l.slice(-5).filter(Boolean).length, fine = ok(a) >= 4 && ok(b) >= 4, w = v => v ? "right" : "wrong";
  $("word").textContent = !fine ? "You never really learned both houses." : c[0] ? "You remembered home." : "You forgot home.";
  $("why").textContent = !fine ? "So nobody can say if you forgot. It is the same with Bob: first he has to learn both houses. Only then does the question make sense."
    : c[0] ? "The other house taught you the opposite, and still your first bite at home was right. Did the walls remind you?"
    : "Your first bite at home was the wrong food. The other house wrote over the first one. This is the problem I am trying to understand in Bob.";
  $("score").innerHTML = [["House A, your last five bites", ok(a) + " of 5 right"], ["First bite in house B (wrong means you still used your home rule)", w(b[0])], ["House B, your last five bites", ok(b) + " of 5 right"],
    ["<strong>First bite back home</strong> (the only one that shows memory; after it you can learn again)", w(c[0])]].map(([l, r]) => `<tr><td>${l}</td><td>${r}</td></tr>`).join("");
  const x = $("map").getContext("2d"), u = 48; x.clearRect(0, 0, 880, 440);
  [0, 1].forEach(h => {
    const look = h ? 1 - homeLook : homeLook, good = h ? 1 - homeGood : homeGood, ox = 52 + h * 440, oy = 62;
    x.fillStyle = css("--night"); x.fillRect(ox - 22, oy - 22, N * u + 44, N * u + 44); x.font = "600 30px Georgia, serif"; x.textAlign = "left"; x.fillText(h ? "House B" : "House A (home)", ox - 22, 30);
    for (let i = 0; i < N; i++) for (const [X, Y] of [[i, -.72], [i, N - .28], [-.72, i], [N - .28, i]]) glyph(x, shape[look], ox + (X + .5) * u, oy + (Y + .5) * u, 6);
    [[1,2,0],[5,1,0],[2,5,1],[4,4,1]].forEach(([r, c, k]) => { const X = ox + (c + .5) * u, Y = oy + (r + .5) * u; glyph(x, shape[2 + k], X, Y, 13);
      if (k === good) { x.strokeStyle = "#f2eadb"; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, 23, 0, 7); x.stroke(); } });
  });
}
$("easy").onclick = () => begin(false); $("hard").onclick = () => begin(true); $("again").onclick = () => show("start");
pads.forEach(b => b.onclick = () => move(+b.dataset.b));
addEventListener("keydown", e => { const b = hard ? ["1","2","3"].indexOf(e.key) : ["ArrowLeft","ArrowUp","ArrowRight"].indexOf(e.key); if (playing && b >= 0) { e.preventDefault(); move(b); } });
})();
</script>"""


def body():
    return f"""{STYLE}
<header>
<p class="kicker">Mind Lab &middot; a small game</p>
<h1>Be Bob</h1>
<p class="lede"><a href="bob.html">Bob</a> is a small brain I am building. Nobody tells him what anything means. For three minutes, you are Bob.</p>
</header>
<div class="game">
<section id="g-start">
<p>You wake up in a room. You don't know what you see. You feel only one thing: <strong>hunger</strong>.</p>
<p>Some shapes are walls. Some are food. A bigger shape is closer. One food helps you and the other one hurts you, and only your hunger can tell you which.</p>
<p>You will live in three places, one after the other. <strong>Nobody tells you when you move.</strong></p>
<div class="row"><button class="main" id="g-easy" type="button">Play</button><button id="g-hard" type="button">Closer to the real Bob (very hard)</button></div>
<p class="small">Arrow keys or the buttons. In the hard one you get only his bare numbers, mixed up, and buttons without names. Nothing you do here is saved or sent.</p>
</section>
<section id="g-play" class="play" hidden>
<canvas id="g-eyes" width="880" height="880" role="img" aria-label="What Bob sees"></canvas>
<p class="small">Hunger (a full bar ends this life)</p>
<div class="bar"><i id="g-h"></i></div>
<div class="moves"><button data-b="0" type="button"></button><button data-b="1" type="button"></button><button data-b="2" type="button"></button></div>
<p id="g-note" class="small" aria-live="polite"></p>
</section>
<section id="g-end" hidden>
<h2 class="word" id="g-word"></h2>
<p id="g-why"></p>
<table id="g-score"></table>
<p class="small">The two houses from above. A ring marks the good food.</p>
<canvas id="g-map" width="880" height="440" role="img" aria-label="The two houses from above; a ring marks the good food"></canvas>
<h2>And Bob?</h2>
{BOB}
<p>He has it harder than you. He gets 33 numbers without names, he was never in a room before, and he stays in each house for 15,000 steps.</p>
<div class="row"><button class="main" id="g-again" type="button">Play again</button></div>
</section>
</div>
<p class="links"><a href="bob.html">Bob's brain: what he can do, and what he can't do yet</a></p>
{SCRIPT}"""


def build_game(base, author, article):
    article(PATH, f"{TITLE}: a three-minute game | {author}", DESC, body(),
            {"@context": "https://schema.org", "@type": "Game", "name": TITLE, "description": DESC, "url": base + PATH, "image": base + "img/share.png", "inLanguage": "en",
             "author": {"@type": "Person", "name": author, "url": base}})
    return PATH

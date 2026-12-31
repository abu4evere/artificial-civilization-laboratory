// The small moving land on the home page (31 Dec 2026, the creator: "put that somewhere noticable"): 500 recorded steps of the people's land,
// atlas/window.json, written by Mind Lab's portable/view/build.py. A recording: nothing is computed here but the drawing.
(() => {
const box = document.querySelector(".watch"), cv = box.querySelector("canvas"), g = cv.getContext("2d"), stop = box.querySelector(".watch-stop");
const INK = {paper: "#0f1721", good: "#f0855c", bad: "#ab98e6", body: "#7fd3dc", leaf: "#55703f"}, DR = [-1, 0, 1, 0], DC = [0, 1, 0, -1], PACE = 5;
let D, land, at = 0, t = 0, last = 0, seen = false, go = !matchMedia("(prefers-reduced-motion: reduce)").matches, wide = 0;
const rewind = () => { land = new Map(); for (let i = 0; i < D.first.length; i += 2) land.set(D.first[i], D.first[i + 1]); at = 0; };
const mix = f => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), a = h(INK.body), b = h(INK.paper); return `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * f)).join()})`; };
function draw() {
  const dpr = devicePixelRatio || 1, w = cv.clientWidth, h = cv.clientHeight;
  if (cv.width !== Math.round(w * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
  const u = cv.height / D.rows, left = (D.cols - cv.width / u) / 2, s = Math.floor(t), part = t - s, X = c => (c - left + .5) * u, Y = r => (r + .5) * u;
  while (at < D.changes.length && D.changes[at] <= s) { land.set(D.changes[at + 1], D.changes[at + 2]); at += 3; }
  g.fillStyle = INK.paper; g.fillRect(0, 0, cv.width, cv.height);
  for (const [i, k] of land) {
    const x = X(i % D.cols), y = Y(Math.floor(i / D.cols));
    if (k === 2) { g.fillStyle = INK.good; g.beginPath(); g.arc(x, y, u * .3, 0, 7); g.fill(); }
    else if (k === 4) { g.fillStyle = INK.bad; g.beginPath(); g.moveTo(x, y - u * .36); g.lineTo(x + u * .36, y); g.lineTo(x, y + u * .36); g.lineTo(x - u * .36, y); g.fill(); }
    else if (k) { g.strokeStyle = INK.leaf; g.lineWidth = u * .09; g.beginPath(); g.moveTo(x, y + u * .22); g.lineTo(x, y); g.moveTo(x - u * .18, y - u * .16); g.lineTo(x, y); g.lineTo(x + u * .18, y - u * .16); g.stroke(); }
  }
  for (const b of D.bobs) {
    const i = s - b.b, j = i + 1; if (i < 0 || i >= b.R.length || (i === b.R.length - 1 && s < D.steps)) continue;
    const m = Math.min(j, b.R.length - 1), r = b.R[i] + (b.R[m] - b.R[i]) * part, c = b.C[i] + (b.C[m] - b.C[i]) * part;
    g.save(); g.translate(X(c), Y(r)); g.rotate(b.H[part > .5 ? m : i] * Math.PI / 2); g.beginPath(); g.moveTo(0, -u * .7);
    g.bezierCurveTo(u * .62, -u * .1, u * .5, u * .54, 0, u * .54); g.bezierCurveTo(-u * .5, u * .54, -u * .62, -u * .1, 0, -u * .7);
    g.fillStyle = mix(Math.min(.9, b.hunger[Math.min(b.hunger.length - 1, Math.floor(i / 10))] / 100)); g.fill(); g.lineWidth = u * .11; g.strokeStyle = INK.body; g.stroke(); g.restore();
  }
}
function tick(now) {
  const dt = Math.min(.1, (now - last) / 1000); last = now;
  if (!go || !seen) return;
  t += dt * PACE; if (t >= D.steps) { t = 0; rewind(); }
  draw(); requestAnimationFrame(tick);
}
const wake = () => { if (go && seen && D) { last = performance.now(); requestAnimationFrame(tick); } };
const say = () => { stop.textContent = go ? "Pause" : "Play"; };
stop.onclick = () => { go = !go; say(); wake(); };
fetch(box.dataset.land).then(a => { if (!a.ok) throw a.status; return a.json(); }).then(d => {
  for (const b of d.bobs) {
    let [r, c, h] = b.at; b.R = [r]; b.C = [c]; b.H = [h];
    for (const q of b.way) { const k = q.charCodeAt(0) - 97; h = k % 4; if (k < 4) { r += DR[h]; c += DC[h]; } b.R.push(r); b.C.push(c); b.H.push(h); }
  }
  D = d; rewind(); draw(); say(); stop.hidden = false;
  new IntersectionObserver(e => { const was = seen; seen = e[e.length - 1].isIntersecting; if (seen && !was) wake(); }).observe(cv);
  addEventListener("resize", draw);
}).catch(() => { cv.hidden = true; });                                      // without the recording the words and the link stay
})();

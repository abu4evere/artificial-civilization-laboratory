// One family's brain over 81 generations, moving (31 Dec 2026, the creator: "build and add some animations in web"). family.json holds the kept lives
// of one land, written by Mind Lab's portable/studies/growing/family_picture.py: how many cells and moments each brain has, and its size against the first
// parent's; of the other 13 lands one family each, size only. Nothing is computed here but the drawing. Without the numbers the words on the page stay.
(() => {
const box = document.querySelector(".family"); if (!box) return;
const $ = q => box.querySelector(q), brain = $(".fam-brain"), plot = $(".fam-plot canvas"), slide = $("input"), stop = $("button"), still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const CELL = [37, 99, 174], NEW = [224, 100, 31], INK = "#2c2622", SOFT = "#6a6057", RULE = "rgba(143,107,62,.28)", OTHER = "rgba(143,107,62,.34)";
const PACE = 2.7, MARK = 100, FULL = 150, TURN = Math.PI * (3 - Math.sqrt(5)), FONT = "\"Source Serif 4\", Georgia, serif";
let D, N, LONG, MOST, t = 0, last = 0, seen = false, go = !still, busy = false, moments, cells = [], pops = [];
const at = () => Math.min(N, Math.floor(t + 1e-6)), near = (a, b, dt, slow) => a + (b - a) * (1 - Math.exp(-dt / slow));
const mix = f => `rgb(${CELL.map((v, i) => Math.round(v + (NEW[i] - v) * f)).join()})`;
const spot = k => [Math.sqrt(k + .5) * Math.cos(k * TURN), Math.sqrt(k + .5) * Math.sin(k * TURN)];       // as many dots as cells, side by side, like seeds in a sunflower
function fit(cv) {
  const d = Math.min(3, devicePixelRatio || 1), w = cv.clientWidth, h = cv.clientHeight;
  if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); }
  const g = cv.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); return [g, w, h];
}
function big() {                                                            // the brain of this moment: cells inside, on the ring one mark for every 100 moments
  const [g, w] = fit(brain), c = w / 2, R = w * .46, u = w * .385 / Math.sqrt(MOST);
  g.strokeStyle = RULE; g.lineWidth = 1; g.beginPath(); g.arc(c, c, R, 0, 7); g.stroke();
  g.strokeStyle = SOFT; g.lineWidth = Math.max(1, w * .005); g.beginPath();
  for (let i = 0; i < moments / MARK; i++) { const a = i / FULL * 2 * Math.PI - Math.PI / 2, l = Math.min(1, moments / MARK - i) * w * .03; g.moveTo(c + (R - l) * Math.cos(a), c + (R - l) * Math.sin(a)); g.lineTo(c + R * Math.cos(a), c + R * Math.sin(a)); }
  g.stroke();
  cells.forEach((q, k) => {
    if (q.on < .01) return;
    const a = spot(k), b = spot(Math.floor(k * .55)), f = q.dies ? 1 + (1 - q.on) * .25 : q.on;            // a new one comes out of an older one; a lost one drifts off
    const x = q.dies ? a[0] * f : b[0] + (a[0] - b[0]) * f, y = q.dies ? a[1] * f : b[1] + (a[1] - b[1]) * f;
    g.globalAlpha = q.dies ? q.on : Math.min(1, q.on * 2); g.fillStyle = mix(q.fresh); g.beginPath(); g.arc(c + x * u, c + y * u, u * .74 * (.55 + .45 * q.on), 0, 7); g.fill();
  });
  g.globalAlpha = 1;
}
function small() {                                                          // below: every tenth brain at its place in time, and the size of this family's brains and the others'
  const [g, w, h] = fit(plot), tight = w < 480, L = tight ? 62 : 74, Rt = 14, X = q => L + q / LONG * (w - L - Rt), step = X(10) - X(0), r = Math.min(step * .44, 32), mid = r + 4;
  const top = mid + r + (tight ? 40 : 46), base = h - 42, lo = Math.log2(.62), hi = Math.log2(8.4), Y = q => base - (Math.log2(q) - lo) / (hi - lo) * (base - top);
  const f = tight ? 13 : 15, now = Math.min(t, N), reach = t >= N ? LONG : now;
  slide.style.left = L + "px"; slide.style.width = X(N) - L + "px";            // the hidden slider lies exactly over this family's generations
  g.font = `${f}px ${FONT}`; g.textBaseline = "middle"; g.lineJoin = "round";
  [1, 2, 4, 8].forEach(q => { g.strokeStyle = q === 1 ? SOFT : RULE; g.lineWidth = 1; g.beginPath(); g.moveTo(L, Y(q)); g.lineTo(w - Rt, Y(q)); g.stroke(); g.fillStyle = SOFT; g.textAlign = "right"; g.fillText(q === 1 ? "1" : `${q} times`, L - 9, Y(q)); });
  g.textAlign = "center"; for (let q = 0; q <= LONG; q += tight ? 20 : 10) g.fillText(q, X(q), base + 13);
  g.fillText("generation", X(LONG / 2), base + 33);
  const line = (y, to) => { g.beginPath(); y.forEach((q, i) => { if (i > to + 1) return; if (i <= to) i ? g.lineTo(X(i), Y(q)) : g.moveTo(X(0), Y(q)); else { const p = to - (i - 1); g.lineTo(X(to), Y(y[i - 1] * Math.pow(q / y[i - 1], p))); } }); g.stroke(); };
  g.strokeStyle = OTHER; g.lineWidth = 1.2; D.others.forEach(y => line(y, Math.min(reach, y.length - 1)));
  g.strokeStyle = mix(0); g.lineWidth = 2.6; line(D.size, now);
  const i = Math.floor(now), here = i < N ? D.size[i] * Math.pow(D.size[i + 1] / D.size[i], now - i) : D.size[N];
  g.strokeStyle = SOFT; g.lineWidth = 1; g.beginPath(); g.moveTo(X(now), top - 8); g.lineTo(X(now), base); g.stroke();
  g.fillStyle = mix(0); g.beginPath(); g.arc(X(now), Y(here), 6.5, 0, 7); g.fill(); g.strokeStyle = "#f5eee1"; g.lineWidth = 2; g.stroke();
  pops.forEach((p, j) => {
    if (p < .01) return; const x = X(j * 10), n = D.cells[j * 10], u = r / Math.sqrt(MOST) * (.6 + .4 * p);
    g.globalAlpha = p; g.fillStyle = mix(1 - p); for (let k = 0; k < n; k++) { const a = spot(k); g.beginPath(); g.arc(x + a[0] * u, mid + a[1] * u, Math.max(.8, u * .72), 0, 7); g.fill(); }
    g.fillStyle = INK; g.fillText(j || tight ? n : `${n} cells`, x, mid + r + (tight ? 11 : 14)); g.globalAlpha = 1;
  });
}
function say() {
  const i = at(), n = D.cells[i], m = D.moments[i].toLocaleString("en-US"), s = `${D.size[i].toFixed(1)} times`;
  $(".fam-gen").textContent = i ? `Generation ${i}` : "The first parent"; $(".fam-cells").textContent = n; $(".fam-moments").textContent = m; $(".fam-size").textContent = s;
  slide.value = Math.min(t, N); slide.setAttribute("aria-valuetext", `${i ? "Generation " + i : "The first parent"}: ${n} cells, keeps ${m} moments, ${s} the size of the first parent's brain`);
  stop.textContent = go ? "Pause" : t >= N ? "Play again" : "Play";
}
function ease(dt) {                                                         // true while something still moves
  const i = at(), n = D.cells[i]; let moving = Math.abs(moments - D.moments[i]) > 5; moments = near(moments, D.moments[i], dt, .2);
  cells.forEach((q, k) => { const to = k < n ? 1 : 0; if (to && q.dies && q.on < .05) q.fresh = 1; q.dies = !to; q.on = near(q.on, to, dt, .16); q.fresh = near(q.fresh, 0, dt, .55); if (Math.abs(q.on - to) > .01 || q.fresh > .02) moving = true; });
  pops.forEach((p, j) => { const to = t >= j * 10 ? 1 : 0; pops[j] = near(p, to, dt, .3); if (Math.abs(p - to) > .01) moving = true; });
  return moving;
}
function tick(now) {
  const dt = Math.max(0, Math.min(.1, (now - last) / 1000)); last = now;
  if (go && seen) { t = Math.min(N, t + dt * PACE); if (t >= N) go = false; }
  const moving = ease(dt); big(); small(); say();
  if ((go || moving) && seen) requestAnimationFrame(tick); else busy = false;
}
const wake = () => { if (!busy && seen && D) { busy = true; last = performance.now(); requestAnimationFrame(tick); } };
stop.onclick = () => { if (!go && t >= N) t = 0; go = !go; say(); wake(); };
slide.oninput = () => { go = false; t = +slide.value; say(); wake(); };
fetch(box.dataset.family).then(a => { if (!a.ok) throw a.status; return a.json(); }).then(d => {
  D = d; N = d.cells.length - 1; LONG = Math.max(N, ...d.others.map(y => y.length - 1)); MOST = Math.max(...d.cells); slide.max = N;
  if (still) t = N;
  moments = d.moments[at()]; cells = Array.from({length: MOST}, (_, k) => ({on: k < d.cells[at()] ? 1 : 0, fresh: 0, dies: k >= d.cells[at()]})); pops = Array.from({length: Math.floor(N / 10) + 1}, (_, j) => t >= j * 10 ? 1 : 0);
  box.hidden = false; const all = () => { big(); small(); say(); }; all(); if (document.fonts) document.fonts.ready.then(all);
  new IntersectionObserver(e => { seen = e[e.length - 1].isIntersecting; if (seen) wake(); }, {threshold: .35}).observe(box);
  addEventListener("resize", all);
}).catch(() => { box.hidden = true; });
})();

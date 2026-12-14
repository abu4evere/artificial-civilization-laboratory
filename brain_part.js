// ---------- a person: the brain scan ------------------------------------------------------------------
function openPerson(id){ selected = id; personInfo = null; firstQ = null; personAt = -1; $("world").hidden = true; $("person").hidden = false; loadPerson(); }
$("back").onclick = () => { selected = null; personInfo = null; $("person").hidden = true; $("world").hidden = false; groundKey = ""; };
$("delta").onclick = e => { showDelta = !showDelta; e.target.classList.toggle("on", showDelta); };
function loadPerson(){
  if (!selected) return; const id = selected;
  fetch("/person?id=" + encodeURIComponent(id)).then(r => r.json()).then(p => { if (id !== selected) return;
    personInfo = p; personAt = frame ? frame.t : 0; if (p.brain && !firstQ) firstQ = p.brain.q.slice(); story(); });
}
const bc = $("brain"), bg = bc.getContext("2d"), BW = bc.width, BH = bc.height, hits = [];
const X = [250, 880, 1560, 2010];
const inputs = [...SENSE.map(n => ({n, kind: "sense"})), ...BODY.map(n => ({n, kind: "body"})), ...GENES.map(n => ({n, kind: "gene"}))];
inputs.forEach((o, i) => { o.x = X[0]; o.y = 70 + i * (BH - 160) / (inputs.length - 1) + (o.kind === "body" ? 22 : o.kind === "gene" ? 44 : 0); });
function curve(x1, y1, x2, y2, col, a, w){ bg.globalAlpha = a; bg.strokeStyle = col; bg.lineWidth = w; bg.beginPath(); bg.moveTo(x1, y1); const m = (x1 + x2) / 2; bg.bezierCurveTo(m, y1, m, y2, x2, y2); bg.stroke(); }
function bez(x1, y1, x2, y2, t){ const m = (x1 + x2) / 2, u = 1 - t; return [u*u*u*x1 + 3*u*u*t*m + 3*u*t*t*m + t*t*t*x2, u*u*u*y1 + 3*u*u*t*y1 + 3*u*t*t*y2 + t*t*t*y2]; }
function nodeAt(x, y, r, col, glow, a = 1){ bg.globalAlpha = a; bg.shadowColor = col; bg.shadowBlur = glow; bg.fillStyle = col; bg.beginPath(); bg.arc(x, y, r, 0, 7); bg.fill(); bg.shadowBlur = 0; }
function label(s, x, y, col, size, align){ bg.globalAlpha = 1; bg.fillStyle = col; bg.font = `${size}px system-ui,Segoe UI,sans-serif`; bg.textAlign = align; bg.textBaseline = "middle"; bg.fillText(s, x, y); }
function drawBrain(now){
  requestAnimationFrame(drawBrain);
  if ($("person").hidden) return;
  bg.globalCompositeOperation = "source-over"; bg.clearRect(0, 0, BW, BH); hits.length = 0;
  const b = personInfo && personInfo.brain; if (!b){ label(personInfo && !personInfo.alive ? "They have died." : "Reading their mind…", BW / 2, BH / 2, "#7f97b3", 34, "center"); return; }
  const NA = b.actions.length, NC = b.n_contexts, ctxN = [...Array(NC)].map((_, k) => ({k, x: X[1] + (k % 2 ? 36 : -36), y: 50 + k * (BH - 100) / (NC - 1)}));
  const actN = b.actions.map((a, i) => ({a, x: X[2], y: 80 + i * (BH - 160) / (NA - 1)}));
  const vals = showDelta && firstQ ? b.q.map((v, i) => v - firstQ[i]) : b.q, vmax = Math.max(5, ...vals.map(Math.abs)), t = now / 1000;
  const level = {...b.body, ...b.genes}, chosen = b.chosen, opts = b.weighed, oy = i => BH / 2 - (opts.length - 1) * 75 + i * 150;
  bg.globalCompositeOperation = "lighter";
  for (let k = 0; k < NC; k++) for (let j = 0; j < NA; j++){ const v = vals[k * NA + j]; if (!v) continue; const on = k === b.ctx;
    curve(ctxN[k].x, ctxN[k].y, actN[j].x, actN[j].y, v > 0 ? "#38d6ff" : "#ff4fa3", (on ? .18 : .05) + (on ? .75 : .4) * Math.abs(v) / vmax, on ? 2 + 5 * Math.abs(v) / vmax : 1.2); }
  inputs.forEach(o => { if (o.kind === "sense") return; const lv = Math.abs(level[o.n] || 0);
    actN.forEach(n => { if ((WIRE[n.a] || []).includes(o.n)) curve(o.x, o.y, n.x, n.y, "#ffb547", .05 + .45 * lv * (n.a === chosen ? 1.6 : .7), 1 + 2.5 * lv); }); });
  inputs.filter(o => o.kind === "sense").forEach(o => curve(o.x, o.y, ctxN[b.ctx].x, ctxN[b.ctx].y, "#ffffff", .55, 2.5));
  opts.forEach(([a, sc, ch], i) => { const n = actN[b.actions.indexOf(a)]; if (n) curve(n.x, n.y, X[3], oy(i), ch ? "#ffffff" : "#38d6ff", ch ? .9 : .35, ch ? 5 : 2); });
  const cn = ctxN[b.ctx], chN = actN[b.actions.indexOf(chosen)];
  const pulse = (x1, y1, x2, y2, col, ph) => { const [px, py] = bez(x1, y1, x2, y2, (t * .45 + ph) % 1); nodeAt(px, py, 6, col, 24); };
  inputs.filter(o => o.kind === "sense").forEach((o, i) => pulse(o.x, o.y, cn.x, cn.y, "#ffffff", i / 3));
  if (chN){ pulse(cn.x, cn.y, chN.x, chN.y, "#38d6ff", 0); pulse(cn.x, cn.y, chN.x, chN.y, "#38d6ff", .5);
    inputs.forEach((o, i) => { if ((WIRE[chosen] || []).includes(o.n)) pulse(o.x, o.y, chN.x, chN.y, "#ffb547", i / 7); });
    const ci = opts.findIndex(o => o[2]); if (ci >= 0) pulse(chN.x, chN.y, X[3], oy(ci), "#ffffff", .25); }
  bg.globalCompositeOperation = "source-over";
  inputs.forEach(o => { const lv = o.kind === "sense" ? 1 : Math.abs(level[o.n] || 0), col = o.kind === "sense" ? "#ffffff" : "#ffb547";
    nodeAt(o.x, o.y, 9 + 9 * lv, col, 18 * lv + 4, .35 + .65 * lv);
    const val = o.kind === "sense" ? (o.n === "food held" ? FOOD[Math.floor(b.ctx / 8)].split(" of")[0] : o.n === "company" ? ((b.ctx % 8) >= 4 ? "yes" : "no") : SEASONS[b.ctx % 4]) : (level[o.n] ?? 0).toFixed(2);
    label(o.n, o.x - 26, o.y, "#a9bdd6", 25, "right"); label(val, o.x + 26, o.y, "#ffffff", 23, "left");
    hits.push({x: o.x, y: o.y, r: 26, tip: `${o.n}: ${val}${o.kind === "gene" ? " (inborn temperament)" : o.kind === "sense" ? " (one of three senses that pick the situation neuron)" : " (this week)"}`}); });
  ctxN.forEach(n => { const on = n.k === b.ctx; nodeAt(n.x, n.y, on ? 16 : 7, on ? "#ffffff" : "#2f6f9a", on ? 40 : 6, on ? 1 : .8);
    hits.push({x: n.x, y: n.y, r: 16, tip: `situation ${n.k + 1} of 32: ${ctxLabel(n.k)}${on ? " (lit this week)" : ""}`}); });
  label(ctxLabel(b.ctx), cn.x + (cn.x > X[1] ? 30 : -30), cn.y, "#ffffff", 23, cn.x > X[1] ? "left" : "right");
  actN.forEach((n, j) => { const v = vals[b.ctx * NA + j], isC = n.a === chosen, wd = opts.some(o => o[0] === n.a), col = isC ? "#ffffff" : wd ? "#38d6ff" : "#2f6f9a";
    nodeAt(n.x, n.y, isC ? 18 : wd ? 12 : 8, col, isC ? 46 : wd ? 18 : 4); label(n.a, n.x + 28, n.y, isC ? "#ffffff" : "#a9bdd6", 25, "left");
    hits.push({x: n.x, y: n.y, r: 20, tip: `${WORDS[n.a]}: learned habit in this situation ${(b.q[b.ctx * NA + j] / 100).toFixed(2)}${showDelta ? ` (changed ${(v >= 0 ? "+" : "") + (v / 100).toFixed(2)} while you watched)` : ""}`}); });
  opts.forEach(([a, sc, ch], i) => { const y = oy(i);
    bg.fillStyle = ch ? "rgba(255,255,255,.12)" : "rgba(56,214,255,.06)"; bg.strokeStyle = ch ? "#ffffff" : "#1d4a66"; bg.lineWidth = ch ? 3 : 1.5;
    bg.beginPath(); bg.roundRect(X[3] - 10, y - 46, 370, 92, 14); bg.fill(); bg.stroke();
    label(WORDS[a] || a, X[3] + 8, y - 14, ch ? "#ffffff" : "#bcd3ea", 25, "left"); label(`score ${sc.toFixed(2)}${ch ? "  ✓ chosen" : ""}`, X[3] + 8, y + 20, ch ? "#ffffff" : "#7f97b3", 21, "left"); });
}
requestAnimationFrame(drawBrain);
const btip = $("btip");
bc.addEventListener("mousemove", e => { const r = bc.getBoundingClientRect(), sx = BW / r.width, sy = BH / r.height, x = (e.clientX - r.left) * sx, y = (e.clientY - r.top) * sy;
  const h = hits.find(o => Math.hypot(o.x - x, o.y - y) < o.r + 8), box = bc.parentElement.getBoundingClientRect();
  if (h){ btip.style.display = "block"; btip.textContent = h.tip; btip.style.left = Math.min(e.clientX - box.left + 14, box.width - 310) + "px"; btip.style.top = (e.clientY - box.top + 14) + "px"; } else btip.style.display = "none"; });
bc.addEventListener("mouseleave", () => btip.style.display = "none");
function story(){
  const p = personInfo; if (!p) return; const m = p.mind || {}, b = p.brain;
  $("pTitle").textContent = p.name.toUpperCase();
  $("pDate").textContent = frame ? `year ${frame.year}, week ${frame.week + 1} · ${frame.season}` : "";
  const fam = [p.partner ? `partner <b>${esc(p.partner)}</b>` : "no partner", p.mother ? `mother ${esc(p.mother)}` : "", p.father ? `father ${esc(p.father)}` : "",
    p.children && p.children.length ? `children ${p.children.map(esc).join(", ")}` : ""].filter(Boolean).join(" · ");
  const mx = b ? Math.max(.01, ...b.weighed.map(o => Math.abs(o[1]))) : 1;
  $("story").innerHTML = `<div class="n">${esc(p.name)}</div>
    <div class="tags">${[`${p.sex === "F" ? "woman" : "man"}, ${Math.floor(p.age)}`, p.stage, `generation ${p.generation + 1}`, `health ${p.health}`].map(x => `<span class="tag">${x}</span>`).join("")}${p.alive ? "" : `<span class="tag" style="color:#ff4fa3">died: ${esc(p.death)}</span>`}</div>
    <p class="p">${fam}</p>
    ${b ? `<div class="k">Why they chose what they did</div>
      ${b.weighed.map(([a, sc, ch, lr]) => { const inst = sc - lr, w = v => Math.max(0, v) / mx * 100;
        return `<div class="opt"><span${ch ? ' style="color:#fff;font-weight:600"' : ""}>${esc(WORDS[a] || a)}${ch ? " ✓" : ""}</span><div class="st" title="instinct ${inst.toFixed(2)}, habit ${lr.toFixed(2)}"><i style="left:0;width:${w(inst)}%;background:#ffb547"></i><i style="left:${w(inst)}%;width:${w(lr)}%;background:#38d6ff"></i></div><span class="v">${sc.toFixed(2)}</span></div>`; }).join("")}
      <div class="key"><span><span class="sw" style="background:#ffb547"></span>instinct (drives and temperament, written by nature)</span><span><span class="sw" style="background:#38d6ff"></span>habit (learned from their own life)</span></div>
      <p class="p">They have learned <b>${b.learned} of 608</b> habits so far. The choice has some chance in it, so the top score does not always win.</p>` : ""}
    ${(m.thoughts || []).length ? `<div class="k">On their mind</div><ul>${m.thoughts.slice(0, 5).map(o => `<li>${esc(o.text)}</li>`).join("")}</ul>` : ""}
    ${(p.memories || []).length ? `<div class="k">They remember</div><ul>${p.memories.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
    ${(p.makes || []).length ? `<div class="k">They know how to make</div><ul>${p.makes.map(x => `<li>${esc(x.what)}</li>`).join("")}</ul>` : ""}
    ${(p.beliefs || []).length ? `<div class="k">They have come to believe</div><ul>${p.beliefs.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
    <div class="k">How to read the brain</div>
    <p class="p">Three senses (white) light <b>one of 32 situation neurons</b>: how much food they hold, whether anyone is near, and the season. That neuron's lines to the <b>19 action neurons</b> are their habits for this situation: cyan where an action went well before, magenta where it went badly. Amber lines are instinct: which drives and inborn traits push towards which action. Hover any point for details.</p>
    <p class="p">This is not a neural network. It is a body, a temperament, and a table of habits each person grew from their own life.</p>`;
}


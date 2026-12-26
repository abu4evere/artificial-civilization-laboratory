/* Bob's brain at one real moment, played slowly (26 Dec 2026). The still picture on the page is the last frame. Every line, colour and cell comes from
   img/bob_brain_play.json, written by the same script that drew the picture (Mind Lab, portable/studies/draw_brain/draw.py). The order is the real order
   of the calculation: senses and the picture of the moment before -> his 24 cells -> the fly's cells -> what he expects from each move. The speed is not real.
   Without JavaScript, and for people who ask for less motion, the page shows the still picture only. */
(function () {
  var fig = document.querySelector(".brain-play");
  if (!fig || !window.IntersectionObserver || !window.fetch || !window.Promise ||
      window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var W = 1560, H = 1352, PT = 130 / 72, UP = "37,99,174", DOWN = "224,100,31", UNLIT = "#e4e0d8", INK = "#191919";
  var LABELS = [[664, 608, 368, 103], [1334, 486, 126, 44], [1310, 720, 174, 44], [1320, 955, 154, 44]];  // the words inside the picture stay readable
  var STEPS = [["senses to picture", 0.45, 1.35], ["picture before to picture", 0.45, 1.35], ["picture to fly", 1.75, 2.45],
               ["picture to moves", 2.8, 3.6], ["fly to moves", 2.8, 3.6]];
  var CELLS = 1.3, FLY = 2.4, MOVE = 3.55, END = 4.0;
  var box = fig.querySelector(".brain-box"), row = fig.querySelector(".brain-row"), again = row.querySelector("button");
  var over, live, ctx, data, k, t0, frame, played = false, ready;

  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function ease(x) { x = clamp(x); return x < 0.5 ? 2 * x * x : 1 - 2 * (1 - x) * (1 - x); }

  function lines(group, p) {  // p = how far along the wire it has come, 0 to 1
    var i, l, s, cx, cy, bend = 1 - group.bend;
    if (p <= 0) return;
    for (i = 0; i < group.lines.length; i++) {
      l = group.lines[i]; s = Math.abs(l[4]) / 100;
      ctx.strokeStyle = "rgba(" + (l[4] > 0 ? UP : DOWN) + "," + (group.alpha * s).toFixed(3) + ")";
      ctx.lineWidth = (0.25 + group.width * s) * PT;
      ctx.beginPath(); ctx.moveTo(l[0], l[1]);
      if (group.bend) {
        cx = 848 + ((l[0] + l[2]) / 2 - 848) * bend; cy = 659 + ((l[1] + l[3]) / 2 - 659) * bend;
        ctx.quadraticCurveTo(l[0] + (cx - l[0]) * p, l[1] + (cy - l[1]) * p,
          (1 - p) * (1 - p) * l[0] + 2 * p * (1 - p) * cx + p * p * l[2], (1 - p) * (1 - p) * l[1] + 2 * p * (1 - p) * cy + p * p * l[3]);
      } else ctx.lineTo(l[0] + (l[2] - l[0]) * p, l[1] + (l[3] - l[1]) * p);
      ctx.stroke();
    }
  }

  function dots(list, edge, width, colour, alpha, grow) {
    ctx.globalAlpha = alpha; ctx.strokeStyle = edge; ctx.lineWidth = width * PT;
    list.forEach(function (d) {
      ctx.fillStyle = colour || d[3];
      ctx.beginPath(); ctx.arc(d[0], d[1], Math.sqrt(d[2]) / 2 * PT * (grow || 1), 0, 6.2832); ctx.fill(); ctx.stroke();
    });
    ctx.globalAlpha = 1;
  }

  function draw(t) {
    ctx.setTransform(k, 0, 0, k, 0, 0); ctx.clearRect(0, 0, W, H);
    lines(data["picture to fly"], ease((t - STEPS[2][1]) / (STEPS[2][2] - STEPS[2][1])));
    STEPS.forEach(function (s) { if (s[0] !== "picture to fly") lines(data[s[0]], ease((t - s[1]) / (s[2] - s[1]))); });
    LABELS.forEach(function (r) { ctx.clearRect(r[0], r[1], r[2], r[3]); });
    dots(data.senses, "#fff", 0.7, null, 1, 1 + 0.9 * Math.sin(Math.PI * clamp(t / 0.6)));
    dots(data.cells, "#fff", 1.6, UNLIT, 1); dots(data.cells, "#fff", 1.6, null, clamp((t - CELLS) / 0.3));
    if (t > FLY) dots(data["fly cells"], "#fff", 0.8, null, clamp((t - FLY) / 0.25));
    dots(data.moves, INK, 1.8, "#fff", 1); dots(data.moves, INK, 1.8, null, clamp((t - MOVE) / 0.3));
  }

  function step(now) {
    var t = (now - t0) / 1000;
    draw(Math.min(t, END));
    if (t < END) frame = requestAnimationFrame(step); else over.classList.remove("on");  // the still picture comes back
  }

  function play() {
    played = true; cancelAnimationFrame(frame); draw(0); over.classList.add("on");
    t0 = performance.now() + 450; frame = requestAnimationFrame(function wait(now) { if (now < t0) frame = requestAnimationFrame(wait); else step(now); });
  }

  function load() {
    return ready || (ready = new Promise(function (done, fail) {
      var first = new Image();
      over = document.createElement("div"); over.className = "brain-over"; over.setAttribute("aria-hidden", "true");
      live = document.createElement("canvas"); first.alt = "";
      first.onerror = fail;
      first.onload = function () {
        fetch("img/bob_brain_play.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
          data = j; k = Math.min(1, box.clientWidth * Math.min(window.devicePixelRatio || 1, 2) / W);
          live.width = Math.round(W * k); live.height = Math.round(H * k); ctx = live.getContext("2d");
          over.appendChild(first); over.appendChild(live); box.appendChild(over); draw(0); done();
        }).catch(fail);
      };
      first.src = box.clientWidth * (window.devicePixelRatio || 1) > 950 ? "img/bob_brain_start.webp" : "img/bob_brain_start_900.webp";
    }));
  }

  row.hidden = false;
  new IntersectionObserver(function (seen, me) {
    if (seen[0].isIntersecting) { me.disconnect(); load().catch(function () { row.hidden = true; }); }
  }, { rootMargin: "600px" }).observe(box);
  new IntersectionObserver(function (seen, me) {
    if (seen[0].isIntersecting && !played) { me.disconnect(); load().then(play, function () {}); }
  }, { threshold: 0.6 }).observe(box);
  again.addEventListener("click", function () { load().then(play, function () {}); });
})();

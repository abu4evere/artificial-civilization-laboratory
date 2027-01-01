"""Notes from the lab: the blog (22 Dec 2026, the creator: "I want to make same type of website where we talk ... we gotta
use general pictures ... any person can understand").

    python site/make_site.py        (builds the whole site; it calls build() below)

Short posts in the creator's own voice, plain words, two or three simple pictures each. The pictures are drawn here as
SVG in a hand-drawn style (a fixed random seed per picture, so a rebuild draws the same lines). Every number is from a
final, blind-recomputed study record; the source is named in a comment beside each post. The site's deploy workflow
leaves this file out, like make_site.py.
"""
from __future__ import annotations

import html
import json
import math
import random
from pathlib import Path

from make_signup import signup_box

HERE = Path(__file__).parent
OUT = HERE / "notes"

INK = "#2c2622"
LINE = {"sage": "#3e6b4b", "rust": "#9a4a26", "slate": "#3f5f80", "bronze": "#8f6b3e", "ink": INK, "gray": "#7c6f63"}
WASH = {"sage": "#d5e5d6", "rust": "#f3d6c6", "slate": "#d6e0ec", "sand": "#efe3c8", "sun": "#f8e6a0",
        "bob": "#f4b77c", "paper": "#fdfaf3", "pink": "#f2c6cc"}
HAND = "'Patrick Hand', 'Segoe Print', 'Comic Sans MS', cursive"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def smooth(pts) -> str:
    """A path through the points (Catmull-Rom as cubic Beziers)."""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


class Sketch:
    """A hand-drawn-looking SVG: every line drawn twice with a little wobble, washes for fills."""

    def __init__(self, w: int, h: int, seed: int, label: str):
        self.w, self.h, self.label = w, h, label
        self.r = random.Random(seed)
        self.out: list[str] = []

    def j(self, a: float) -> float:
        return self.r.uniform(-a, a)

    def path(self, d, color=INK, width=2.6, fill="none", dash=None, opacity=None):
        extra = (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{opacity}"' if opacity else "")
        self.out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width:.2f}" '
                        f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')

    def line(self, x1, y1, x2, y2, color=INK, width=2.6, rough=1.0, double=True, dash=None):
        L = math.hypot(x2 - x1, y2 - y1) or 1.0
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        for k in range(2 if double else 1):
            a = rough * (1.5 if k == 0 else 1.0)
            bow = self.j(min(4.0, 0.02 * L + 0.6)) * rough
            mx, my = (x1 + x2) / 2 + nx * bow, (y1 + y2) / 2 + ny * bow
            d = (f"M{x1 + self.j(a):.1f} {y1 + self.j(a):.1f} Q{mx:.1f} {my:.1f} "
                 f"{x2 + self.j(a):.1f} {y2 + self.j(a):.1f}")
            self.path(d, color, width if k == 0 else width * 0.55, dash=dash)

    def curve(self, pts, color=INK, width=2.6, rough=1.0, double=True, dash=None, fill="none"):
        for k in range(2 if double else 1):
            q = [(x + self.j(rough), y + self.j(rough)) for x, y in pts]
            self.path(smooth(q), color, width if k == 0 else width * 0.55, dash=dash, fill=fill if k == 0 else "none")

    def wash_poly(self, pts, fill, opacity=None):
        q = [(x + self.j(2.0), y + self.j(2.0)) for x, y in pts]
        op = f' opacity="{opacity}"' if opacity else ""
        self.out.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in q) + f' Z" fill="{fill}"{op}/>')

    def hachure(self, x, y, w, h, color, gap=9.0, width=1.3, opacity=0.55):
        """Diagonal pencil strokes inside a box (rough.js style): lines of slope -1 walked through the box."""
        k = 0.0
        while k < w + h:
            x1, y1 = x + max(0.0, k - h), y + min(k, h)
            x2, y2 = x + min(k, w), y + max(0.0, k - w)
            if math.hypot(x2 - x1, y2 - y1) > 4:
                self.out.append(f'<path d="M{x1 + self.j(1):.1f} {y1 + self.j(1):.1f} L{x2 + self.j(1):.1f} '
                                f'{y2 + self.j(1):.1f}" stroke="{color}" stroke-width="{width}" opacity="{opacity}" '
                                f'stroke-linecap="round"/>')
            k += gap

    def box(self, x, y, w, h, fill=None, color=INK, width=2.6, hatch=None, dash=None):
        if fill:
            self.wash_poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)
        if hatch:
            self.hachure(x + 3, y + 3, w - 6, h - 6, hatch)
        o = 4
        self.line(x - o * 0.4, y, x + w + o, y, color, width, dash=dash)
        self.line(x + w, y - o * 0.4, x + w, y + h + o, color, width, dash=dash)
        self.line(x + w + o * 0.4, y + h, x - o, y + h, color, width, dash=dash)
        self.line(x, y + h + o * 0.4, x, y - o, color, width, dash=dash)

    def ellipse(self, cx, cy, rx, ry, fill=None, color=INK, width=2.6, passes=2):
        if fill:
            n = 18
            self.wash_poly([(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n))
                            for i in range(n)], fill)
        for k in range(passes):
            start, over = self.r.uniform(0, 2 * math.pi), self.r.uniform(0.25, 0.5)
            n = 22
            pts = []
            for i in range(n + 1):
                t = start + (2 * math.pi + over) * i / n
                s = 1 + self.j(0.035)
                pts.append((cx + rx * s * math.cos(t), cy + ry * s * math.sin(t)))
            self.path(smooth(pts), color, width if k == 0 else width * 0.55)

    def arrow(self, x1, y1, x2, y2, color=INK, width=2.6, bend=0.0, head=15, dash=None):
        L = math.hypot(x2 - x1, y2 - y1) or 1.0
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        cx, cy = (x1 + x2) / 2 + nx * bend, (y1 + y2) / 2 + ny * bend
        for k in range(2):
            a = 1.2 if k == 0 else 0.8
            d = (f"M{x1 + self.j(a):.1f} {y1 + self.j(a):.1f} Q{cx + self.j(2):.1f} {cy + self.j(2):.1f} "
                 f"{x2:.1f} {y2:.1f}")
            self.path(d, color, width if k == 0 else width * 0.55, dash=dash if k == 0 else None)
        ang = math.atan2(y2 - cy, x2 - cx)
        for s in (1, -1):
            a = ang + math.pi - s * 0.45
            self.line(x2, y2, x2 + head * math.cos(a), y2 + head * math.sin(a), color, width, rough=0.4)

    def text(self, x, y, s, size=26, color=INK, anchor="middle", weight=None, italic=False, lh=1.18):
        lines = s.split("\n")
        y0 = y - (len(lines) - 1) * size * lh / 2
        style = (f' font-weight="{weight}"' if weight else "") + (' font-style="italic"' if italic else "")
        spans = "".join(f'<tspan x="{x:.1f}" y="{y0 + i * size * lh:.1f}">{esc(t)}</tspan>' for i, t in enumerate(lines))
        self.out.append(f'<text font-size="{size}" fill="{color}" text-anchor="{anchor}" '
                        f'dominant-baseline="middle"{style}>{spans}</text>')

    def marker(self, x, y, w, h, color=WASH["sun"]):
        """A highlighter stroke behind a word."""
        self.wash_poly([(x, y + 3), (x + w, y), (x + w, y + h - 2), (x, y + h)], color, opacity=0.9)

    def bob(self, cx, cy, r=36, mood="happy", eyes=True, look=0.0):
        """Bob: a round, warm blob with dot eyes (no meaning: just a friendly mark for him)."""
        self.ellipse(cx, cy, r, r * 0.94, fill=WASH["bob"], width=2.6)
        ey, ex = cy - r * 0.16, r * 0.34
        if eyes:
            for s in (-1, 1):
                self.out.append(f'<circle cx="{cx + s * ex + look:.1f}" cy="{ey:.1f}" r="{max(2.6, r * 0.09):.1f}" '
                                f'fill="{INK}"/>')
        if mood == "happy":
            self.curve([(cx - r * 0.32, cy + r * 0.22), (cx, cy + r * 0.42), (cx + r * 0.32, cy + r * 0.22)],
                       width=2.4, rough=0.5)
        elif mood == "worried":
            self.curve([(cx - r * 0.3, cy + r * 0.38), (cx - r * 0.1, cy + r * 0.3), (cx + r * 0.1, cy + r * 0.38),
                        (cx + r * 0.3, cy + r * 0.3)], width=2.4, rough=0.4)
        elif mood == "flat":
            self.line(cx - r * 0.28, cy + r * 0.32, cx + r * 0.28, cy + r * 0.32, width=2.4, rough=0.4)

    def apple(self, cx, cy, r=12):
        self.ellipse(cx, cy, r, r * 0.95, fill="#e0574a", color="#8f2f25", width=2.0, passes=1)
        self.line(cx, cy - r, cx + 2, cy - r - 7, color="#5b4636", width=2.2, double=False)

    def svg(self) -> str:
        return (f'<svg class="sk" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{esc(self.label)}" '
                f'font-family="{HAND}" xmlns="http://www.w3.org/2000/svg">' + "".join(self.out) + "</svg>")


def bars(sk: Sketch, x0, y0, w, h, items, vmax, fmt, bar_w=86, size=26):
    """Bars from zero with the exact value on each. items: [(label, value, line colour, wash)]."""
    base = y0 + h
    sk.line(x0 - 10, base, x0 + w, base, width=2.6)
    n = len(items)
    step = w / n
    for i, (lab, v, col, wash) in enumerate(items):
        bh = h * v / vmax
        bx = x0 + i * step + (step - bar_w) / 2
        sk.box(bx, base - bh, bar_w, bh, fill=wash, color=col, hatch=col, width=2.4)
        sk.text(bx + bar_w / 2, base - bh - 22, fmt(v), size=size + 4, color=col)
        sk.text(bx + bar_w / 2, base + 34, lab, size=size, color=INK)


# --------------------------------------------------------------------------------------------------------------------
# The pictures
def fig_rule() -> str:
    sk = Sketch(720, 440, 11, "Two lists. What I write: a body, feelings like hunger, senses, the physics of the "
                              "world, ways to learn. What Bob must find out: what anything means, what is food, what to "
                              "do, when to do it.")
    sk.box(18, 70, 324, 340, fill=WASH["sage"], color=LINE["sage"])
    sk.box(378, 70, 324, 340, fill=WASH["slate"], color=LINE["slate"])
    sk.text(180, 38, "What I write", size=34, color=LINE["sage"])
    sk.text(540, 38, "What Bob finds out", size=34, color=LINE["slate"])
    for i, t in enumerate(["a body", "feelings, like hunger", "senses", "the physics of the world", "ways to learn"]):
        sk.text(44, 122 + i * 56, "+  " + t, size=27, anchor="start")
    for i, t in enumerate(["what anything means", "what is food", "what to do", "when to do it"]):
        sk.text(404, 122 + i * 56, "?  " + t, size=27, anchor="start")
    sk.bob(640, 350, r=34, mood="happy")
    return sk.svg()


def fig_loop() -> str:
    sk = Sketch(720, 470, 23, "The main studies go around the same loop: write the plan, AI reviewers attack it, freeze "
                              "it, run it, check the numbers again blind, write what happened, even when the answer is "
                              "no. Then the next study.")
    cells = {1: (120, 80), 2: (360, 80), 3: (600, 80), 4: (600, 330), 5: (360, 330), 6: (120, 330)}
    steps = {1: "1. Write the plan", 2: "2. AI reviewers\nattack it", 3: "3. Freeze it", 4: "4. Run it",
             5: "5. Check again,\nblind", 6: "6. Write what\nhappened"}
    washes = {1: WASH["sand"], 2: WASH["rust"], 3: WASH["slate"], 4: WASH["sand"], 5: WASH["sage"], 6: WASH["sun"]}
    for k, (x, y) in cells.items():
        sk.box(x - 96, y - 42, 192, 84, fill=washes[k])
        sk.text(x, y, steps[k], size=26)
    col = LINE["bronze"]
    sk.arrow(222, 80, 258, 80, color=col)
    sk.arrow(462, 80, 498, 80, color=col)
    sk.arrow(600, 130, 600, 280, color=col)
    sk.arrow(498, 330, 462, 330, color=col)
    sk.arrow(258, 330, 222, 330, color=col)
    sk.arrow(120, 280, 120, 130, color=col, dash="7 7")
    sk.text(112, 205, "next\nstudy", size=23, anchor="end", color=LINE["gray"])
    sk.text(360, 205, "Most answers are \u201cno\u201d.\nThey stay in the record.", size=26, color=LINE["gray"])
    return sk.svg()


def fig_path() -> str:
    sk = Sketch(640, 430, 37, "The path: small worlds now (buttons, Snake, smell), then one brain in many bodies, then "
                              "back to ACL, and one day maybe a real robot.")
    boxes = [(30, 40, "Small worlds\n(buttons, Snake, smell)", WASH["sage"]),
             (350, 40, "One brain,\nmany bodies", WASH["slate"]),
             (30, 260, "A real robot?\n(one day)", WASH["sand"]),
             (350, 260, "Back to ACL", WASH["sun"])]
    for x, y, t, wsh in boxes:
        sk.box(x, y, 260, 110, fill=wsh)
        sk.text(x + 130, y + 55, t, size=27)
    sk.arrow(296, 95, 344, 95, color=LINE["bronze"])
    sk.arrow(480, 156, 480, 252, color=LINE["bronze"])
    sk.arrow(344, 315, 296, 315, color=LINE["bronze"], dash="7 7")
    sk.bob(78, 196, r=26)
    sk.text(118, 198, "\u2190 Bob is here", size=24, anchor="start", color=LINE["gray"])
    return sk.svg()


def fig_two_voices() -> str:
    sk = Sketch(720, 470, 51, "Two parts of Bob disagree next to a wall. The predictor says: if I hit the wall, my body "
                              "fails. The scorer says: wall minus 120, turn minus 137, wall wins.")
    # the wall
    sk.box(600, 250, 90, 200, fill="#d9b48f", color=LINE["rust"])
    for yy in range(290, 450, 40):
        sk.line(600, yy, 690, yy, color=LINE["rust"], width=1.6)
    for yy in range(250, 450, 40):
        off = 30 if (yy // 40) % 2 else 60
        sk.line(600 + off, yy, 600 + off, yy + 40, color=LINE["rust"], width=1.6)
    sk.bob(470, 380, r=48, mood="worried", look=6)
    # bubbles
    sk.box(20, 30, 300, 170, fill=WASH["sage"], color=LINE["sage"])
    sk.line(250, 200, 420, 340, color=LINE["sage"], width=2.2)
    sk.text(170, 62, "The predictor:", size=27, color=LINE["sage"])
    sk.text(170, 135, "\u201cIf I hit the wall,\nmy body fails.\u201d", size=29)
    sk.box(370, 20, 320, 190, fill=WASH["rust"], color=LINE["rust"])
    sk.line(520, 210, 480, 328, color=LINE["rust"], width=2.2)
    sk.text(530, 52, "The scorer:", size=27, color=LINE["rust"])
    sk.text(530, 132, "\u201cWall: \u2212120.\nTurn: \u2212137.\nWall wins.\u201d", size=29)
    return sk.svg()


def fig_looking_past() -> str:
    sk = Sketch(720, 400, 67, "Before the fix, the scorer kept adding a guess about what comes after the crash, as if "
                              "life went on. After the fix, death is the end.")
    for row, (y, title, fixed) in enumerate([(120, "Before the fix", False), (310, "After the fix", True)]):
        sk.text(30, y - 72, title, size=29, anchor="start", color=LINE["rust"] if not fixed else LINE["sage"])
        sk.line(40, y, 380, y, width=3)
        sk.text(170, y + 34, "life 1, getting hungry", size=24, color=LINE["gray"])
        # the crash
        sk.line(392, y - 18, 428, y + 18, color=LINE["rust"], width=4)
        sk.line(428, y - 18, 392, y + 18, color=LINE["rust"], width=4)
        sk.text(410, y + 40, "crash", size=24, color=LINE["rust"])
        if not fixed:
            sk.line(470, y, 690, y, width=3, dash="4 12", color=LINE["gray"])
            sk.text(580, y + 34, "a guess, not real life", size=24, color=LINE["gray"])
            sk.arrow(300, y - 14, 600, y - 14, bend=-70, color=LINE["rust"], dash="8 7")
            sk.text(450, y - 76, "\u201cand after that...?\u201d", size=25, color=LINE["rust"])
        else:
            sk.line(450, y - 46, 450, y + 46, color=LINE["sage"], width=6)
            sk.arrow(300, y - 14, 436, y - 14, bend=-40, color=LINE["sage"])
            sk.text(570, y, "the end.\nnothing after.", size=26, color=LINE["sage"])
    return sk.svg()


def fig_apples_fix() -> str:
    # source: Mind Lab portable/studies/candidate_b_validation/findings_val_candidate_b.md (16 seeds 200..215)
    sk = Sketch(600, 420, 79, "Apples per life in Snake, lives 51 to 80: random moves about 0.3, Bob 0.85 before the fix, "
                             "7.83 after.")
    sk.text(300, 30, "Apples per life (lives 51 to 80)", size=28)
    # random moves on the same boards: Mind Lab portable/studies/random_floor/findings.md
    bars(sk, 60, 80, 480, 250, [("random moves", 0.33, LINE["bronze"], WASH["sand"]),
                                ("before the fix", 0.85, LINE["rust"], WASH["rust"]),
                                ("after the fix", 7.83, LINE["sage"], WASH["sage"])], 8.6, lambda v: f"{v:.2f}",
         bar_w=100, size=23)
    return sk.svg()


def fig_why_random() -> str:
    # source: Mind Lab portable/studies/button_random/findings.md (seeds 400..415, 5 lives each)
    sk = Sketch(720, 440, 197, "Lives survived in Button World: Bob 83 percent; when the buttons keep their jobs 95 percent; "
                               "with one random press in ten 99 percent; only random presses 100 percent.")
    sk.text(360, 30, "Lives he survives", size=28)
    bars(sk, 30, 80, 660, 250, [("Bob", 82.5, LINE["rust"], WASH["rust"]),
                                ("same jobs", 95.0, LINE["sage"], WASH["sage"]),
                                ("1 in 10 random", 98.75, LINE["slate"], WASH["slate"]),
                                ("only random", 100.0, LINE["bronze"], WASH["sand"])], 108.0,
         lambda v: f"{int(v + 0.5)}%", bar_w=104, size=23)
    return sk.svg()


def fig_transfer_setup() -> str:
    sk = Sketch(720, 425, 83, "Three brains go into 3D Snake. One lived in 2D Snake first, one lived in Button World "
                              "first, one never lived. Only the shared core moves; the body part is new.")
    rows = [("lived in\n2D Snake", WASH["slate"], LINE["slate"]), ("lived in\nButton World", WASH["sage"], LINE["sage"]),
            ("never lived\n(fresh)", WASH["sand"], LINE["bronze"])]
    for i, (t, wsh, col) in enumerate(rows):
        y = 75 + i * 135
        sk.box(20, y - 50, 200, 100, fill=wsh, color=col)
        sk.text(120, y, t, size=27)
        sk.arrow(232, y, 400, 225 + (i - 1) * 40, color=col, bend=0)
    # three stacked boards (parallelograms)
    for k in range(3):
        y = 120 + k * 82
        pts = [(440, y + 50), (560, y), (700, y), (580, y + 50)]
        sk.wash_poly(pts, ["#e3f1e4", "#d5ecd8", "#c7e5cb"][k])
        for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
            sk.line(a, b, c, d, color=LINE["rust"], width=2.4)
    sk.curve([(520, 228), (545, 222), (560, 232), (585, 226)], color=LINE["sage"], width=7, rough=0.3)
    sk.apple(612, 145, r=9)
    sk.apple(560, 312, r=9)
    sk.text(570, 400, "3D Snake: three floors", size=27)
    return sk.svg()


def fig_transfer_bars() -> str:
    # source: Mind Lab (branch pilot/snake-3d-transfer) portable/studies/snake3d_transfer/findings_snake3d_main.md
    sk = Sketch(720, 470, 97, "Share of lives that reached an apple. Apple on the same floor: 2D Snake 54 percent, "
                              "Button World 55, fresh 52. Apple on another floor: 2D Snake 44, Button World 49, fresh 42.")
    sk.text(360, 28, "Lives that reached an apple", size=29)
    groups = [("apple on the same floor", (54.0, 55.4, 51.8)), ("apple on another floor", (44.4, 49.4, 42.0))]
    cols = [(LINE["slate"], WASH["slate"]), (LINE["sage"], WASH["sage"]), (LINE["bronze"], WASH["sand"])]
    base, hgt, vmax = 360, 270, 62.0
    sk.line(30, base, 700, base, width=2.6)
    for g, (gl, vals) in enumerate(groups):
        gx = 60 + g * 340
        for i, v in enumerate(vals):
            bx, bh = gx + i * 96, hgt * v / vmax
            sk.box(bx, base - bh, 78, bh, fill=cols[i][1], color=cols[i][0], hatch=cols[i][0], width=2.3)
            sk.text(bx + 39, base - bh - 20, f"{v:.0f}%", size=26, color=cols[i][0])
        sk.text(gx + 135, base + 30, gl, size=25)
    for i, lab in enumerate(["2D Snake first", "Button World first", "fresh"]):
        x = 60 + i * 220
        sk.box(x, 425, 26, 22, fill=cols[i][1], color=cols[i][0], width=2)
        sk.text(x + 38, 437, lab, size=24, anchor="start")
    return sk.svg()


def fig_puppet() -> str:
    sk = Sketch(720, 470, 113, "Bob hangs on strings from my code: a parent I scripted, reflexes that knew where food "
                               "was, the meaning of a cry, a map seen from above, walls marked for him, others' bites "
                               "counted as his own.")
    # the control bar
    sk.line(190, 58, 530, 58, color="#6b4e2e", width=7)
    sk.line(360, 22, 360, 98, color="#6b4e2e", width=7)
    sk.text(360, 125, "my code", size=27, color=LINE["bronze"])
    bob_x, bob_y = 360, 400
    sk.bob(bob_x, bob_y, r=50, mood="flat")
    labels = [("a parent\nI scripted", 200), ("reflexes that knew\nwhere food was", 270), ("the meaning\nof a cry", 340)]
    for i, (t, y) in enumerate(labels):
        ax = 200 + i * 45
        sk.line(ax, 60, bob_x - 36 + i * 12, bob_y - 46, color=LINE["gray"], width=1.6, dash="5 6", double=False)
        sk.text(ax - 26 - (2 - i) * 6, y - 8, t, size=24, anchor="end", color=LINE["rust"])
    labels_r = [("a map seen\nfrom above", 200), ("walls marked\nfor him", 270), ("others' bites counted\nas his own", 340)]
    for i, (t, y) in enumerate(labels_r):
        ax = 520 - i * 45
        sk.line(ax, 60, bob_x + 36 - i * 12, bob_y - 46, color=LINE["gray"], width=1.6, dash="5 6", double=False)
        sk.text(ax + 26 + (2 - i) * 6, y - 8, t, size=24, anchor="start", color=LINE["rust"])
    return sk.svg()


def fig_gate() -> str:
    sk = Sketch(720, 420, 131, "A gate. Allowed through to Bob: a body, senses, feelings, physics, ways to learn. "
                               "Stopped at the gate: what things mean, what to do, knowledge he did not earn.")
    # the gate: a wall with an opening
    sk.box(360, 20, 26, 150, fill="#cdb89a", color=INK)
    sk.box(360, 250, 26, 150, fill="#cdb89a", color=INK)
    allowed = ["a body", "senses", "feelings", "physics", "ways to learn"]
    sk.text(170, 28, "allowed", size=28, color=LINE["sage"])
    for i, t in enumerate(allowed):
        sk.text(170, 66 + i * 30, t, size=25)
    sk.arrow(270, 210, 560, 210, color=LINE["sage"], width=3)
    blocked = ["what things mean", "what to do", "knowledge he\ndidn't earn"]
    sk.text(170, 262, "not allowed", size=28, color=LINE["rust"])
    for i, (t, dy) in enumerate(zip(blocked, (0, 32, 76))):
        sk.text(170, 300 + dy, t, size=25)
    sk.arrow(282, 330, 350, 330, color=LINE["rust"], width=3)
    sk.line(318, 300, 346, 328, color=LINE["rust"], width=4)
    sk.line(346, 300, 318, 328, color=LINE["rust"], width=4)
    sk.bob(625, 210, r=48)
    return sk.svg()


def _worm(sk, x, y):
    pts = [(x - 34 + i * 9, y + 7 * math.sin(i * 1.1)) for i in range(9)]
    sk.curve(pts, color="#c4707a", width=10, rough=0.2, double=False)
    sk.out.append(f'<circle cx="{pts[-1][0] - 1:.1f}" cy="{pts[-1][1] - 2:.1f}" r="2.4" fill="{INK}"/>')


def _ant(sk, x, y):
    for dx, r in ((-24, 11), (-3, 8), (16, 10)):
        sk.ellipse(x + dx, y, r * 1.15, r, fill="#4a3a30", color=INK, width=1.8, passes=1)
    for lx in (-6, -1, 4):
        sk.line(x + lx, y, x + lx - 9, y + 16, width=1.8, double=False)
        sk.line(x + lx, y, x + lx + 9, y - 14, width=1.8, double=False)
    sk.line(x + 19, y - 4, x + 28, y - 16, width=1.6, double=False)
    sk.line(x + 17, y - 5, x + 22, y - 19, width=1.6, double=False)


def _mouse(sk, x, y):
    sk.ellipse(x, y, 26, 15, fill="#b9aca0", color=INK, width=2.2, passes=1)
    sk.ellipse(x + 15, y - 14, 8, 8, fill="#e6c8c8", color=INK, width=2.0, passes=1)
    sk.curve([(x - 26, y + 2), (x - 40, y - 6), (x - 50, y + 4)], width=2.0, rough=0.3, double=False)
    sk.out.append(f'<circle cx="{x + 18:.1f}" cy="{y - 3:.1f}" r="2.4" fill="{INK}"/>')


def _person(sk, x, y, s):
    sk.ellipse(x, y - 34 * s, 9 * s, 9 * s, fill=WASH["paper"], color=INK, width=2.2, passes=1)
    sk.line(x, y - 25 * s, x, y + 2 * s, width=2.4, double=False)
    sk.line(x, y - 18 * s, x - 12 * s, y - 6 * s, width=2.2, double=False)
    sk.line(x, y - 18 * s, x + 12 * s, y - 6 * s, width=2.2, double=False)
    sk.line(x, y + 2 * s, x - 9 * s, y + 20 * s, width=2.2, double=False)
    sk.line(x, y + 2 * s, x + 9 * s, y + 20 * s, width=2.2, double=False)


def fig_ladder() -> str:
    sk = Sketch(720, 500, 149, "A staircase: worm, insect, mouse, child, adult. Bob is about on the worm step.")
    names = ["worm", "insect", "mouse", "child", "adult"]
    washes = [WASH["pink"], WASH["sand"], WASH["slate"], WASH["sage"], WASH["sun"]]
    for i, n in enumerate(names):
        x, top = 20 + i * 138, 440 - (i + 1) * 70
        sk.box(x, top, 138, 480 - top, fill=washes[i])
        sk.text(x + 69, top + 30, n, size=27)
        ix, iy = x + 69, top - 26
        if i == 0:
            _worm(sk, ix, iy + 8)
        elif i == 1:
            _ant(sk, ix, iy + 6)
        elif i == 2:
            _mouse(sk, ix, iy + 6)
        elif i == 3:
            _person(sk, ix, iy + 4, 0.75)
        else:
            _person(sk, ix, iy - 6, 1.05)
    sk.bob(90, 175, r=30)
    sk.arrow(90, 212, 90, 318, color=LINE["bronze"])
    sk.text(140, 178, "Bob is about here", size=26, anchor="start", color=LINE["bronze"])
    return sk.svg()


def fig_smell_test() -> str:
    sk = Sketch(720, 400, 191, "Two boards. On the left the smell comes from the real apples. On the right it comes from "
                               "ghost apples: a smell with no food, while the real apples have no smell.")
    for bx, title, ghost in ((20, "real smell", False), (390, "ghost smell", True)):
        col = LINE["rust"] if ghost else LINE["sage"]
        sk.text(bx + 155, 28, title, size=30, color=col)
        sk.box(bx, 55, 310, 250, fill=WASH["sage"], color=LINE["sage"])
        sk.apple(bx + 245, 115, r=13)
        sx, sy = (bx + 235, 250) if ghost else (bx + 245, 115)
        for r in (30, 48, 66):
            sk.ellipse(sx, sy, r, r * 0.8, color=col, width=1.5, passes=1)
        if ghost:
            sk.ellipse(sx, sy, 13, 12, color=LINE["gray"], width=2.0, passes=1)
            sk.text(sx, sy, "?", size=20, color=LINE["gray"])
        _worm(sk, bx + 80, 200)
    sk.text(175, 345, "the smell leads to food", size=25)
    sk.text(545, 345, "the smell leads to nothing", size=25)
    return sk.svg()


def fig_worm_exam() -> str:
    sk = Sketch(720, 400, 211, "A dark room seen from above. Bob is in the middle with no eyes. A good smell comes from an "
                               "apple on the right, a bad smell from a gray fruit on the left.")
    sk.box(60, 30, 600, 300, fill="#e6e0d6", color=INK)
    for x, y, bad in ((560, 110, False), (180, 240, True)):
        col = LINE["gray"] if bad else LINE["sage"]
        for r in (32, 54, 76):
            sk.ellipse(x, y, r, r * 0.8, color=col, width=1.5, passes=1)
        if bad:
            sk.ellipse(x, y, 13, 12, fill="#b9b2a6", color=LINE["gray"], width=2.0, passes=1)
        else:
            sk.apple(x, y, r=13)
    sk.bob(370, 190, r=40, eyes=False)
    sk.text(370, 262, "no eyes, only a nose", size=25)
    sk.arrow(420, 172, 478, 144, color=LINE["sage"], width=3)
    sk.text(560, 212, "smells good", size=25, color=LINE["sage"])
    sk.text(180, 142, "smells bad", size=25, color=LINE["rust"])
    sk.text(360, 368, "which is which? he has to find out", size=27)
    return sk.svg()


def fig_worm_bars() -> str:
    # source: Mind Lab portable/studies/quiet_wires/exam_rules_out.txt (96 new Bobs)
    sk = Sketch(720, 430, 223, "Knowing the good smell, 0 is guessing and 100 is always right: newborn 2, before he leaves 83, "
                               "after living somewhere else 74, a twin who never left 80.")
    sk.text(360, 30, "Does he know which smell is good?", size=28)
    bars(sk, 40, 80, 640, 260, [("newborn", 2.1, LINE["gray"], WASH["paper"]),
                                ("before\nhe leaves", 82.5, LINE["sage"], WASH["sage"]),
                                ("after living\nsomewhere else", 74.1, LINE["slate"], WASH["slate"]),
                                ("a twin who\nnever left", 79.5, LINE["bronze"], WASH["sand"])], 100.0,
         lambda v: f"{math.floor(v + 0.5)}", bar_w=100, size=22)
    return sk.svg()


def fig_smell_bars() -> str:
    # source: Mind Lab (branch smell-snake) portable/studies/smell_snake/findings.md (32 seeds 700..731, lives 41-120)
    sk = Sketch(720, 430, 193, "Apples per life: random moves 0.33, no smell 0.82, ghost smell 0.83, real smell 0.90.")
    sk.text(360, 30, "Apples per life, with no eyes", size=28)
    bars(sk, 40, 80, 640, 260, [("random moves", 0.33, LINE["bronze"], WASH["sand"]),
                                ("no smell", 0.82, LINE["gray"], WASH["paper"]),
                                ("ghost smell", 0.83, LINE["rust"], WASH["rust"]),
                                ("real smell", 0.90, LINE["sage"], WASH["sage"])], 1.0, lambda v: f"{v:.2f}",
         bar_w=100, size=23)
    return sk.svg()


def fig_two_choices() -> str:
    sk = Sketch(720, 390, 211, "Bob stands one step from a brick wall. He can go straight into it or turn away. The "
                               "question is which one looks worse to him.")
    sk.box(20, 60, 560, 300, fill=WASH["sage"], color=LINE["sage"])
    sk.box(580, 60, 110, 300, fill="#d9b48f", color=LINE["rust"])
    for k, yy in enumerate(range(100, 360, 40)):
        sk.line(580, yy, 690, yy, color=LINE["rust"], width=1.6)
    for k, yy in enumerate(range(60, 360, 40)):
        off = 36 if k % 2 else 74
        sk.line(580 + off, yy, 580 + off, min(yy + 40, 360), color=LINE["rust"], width=1.6)
    # his body behind him: a short snake
    sk.curve([(200, 262), (255, 256), (310, 264), (370, 260)], color=LINE["sage"], width=24, rough=0.3, double=False)
    sk.bob(412, 260, r=42, mood="flat", look=7)
    sk.arrow(464, 260, 566, 260, color=LINE["rust"], width=3.4)
    sk.arrow(412, 210, 412, 112, color=LINE["slate"], width=3.4)
    sk.text(510, 300, "straight on", size=26, color=LINE["rust"])
    sk.text(392, 140, "turn away", size=26, color=LINE["slate"], anchor="end")
    sk.text(360, 28, "Which one looks worse to him?", size=30)
    return sk.svg()


def fig_wall_meaning() -> str:
    # source: Mind Lab (branch smell-snake) portable/studies/look_inside/findings.md, control.py (the wall part: the gap at
    # the wall minus the same gap with the wall far; 16 seeds per line, means)
    eyes = [(0, 0.17), (1, -0.28), (2, 1.89), (3, 3.12), (5, 3.79), (7, 5.70), (10, 6.04), (15, 7.64), (20, 7.74),
            (30, 7.60), (40, 8.18)]
    dark = [(0, -0.15), (1, 0.35), (2, 1.85), (3, 2.22), (5, 2.50), (7, 2.75), (10, 3.09), (15, 2.84), (20, 3.12),
            (30, 3.30), (40, 3.97), (50, 4.23), (60, 3.77)]
    sk = Sketch(720, 470, 223, "How bad the wall itself looks, by lives lived. With eyes: about 0 at birth, 3.1 after 3 "
                               "lives, 8.2 after 40. Without eyes: about 0 at birth, 2.2 after 3 lives, 3.8 after 60.")
    x = lambda n: 70 + n * 9.6
    y = lambda v: 372 - v * 31
    sk.text(24, 28, "How bad the wall itself looks to him", size=28, anchor="start")
    for v in (0, 5, 10):
        sk.line(70, y(v), 660, y(v), color=INK if v == 0 else "#cbbfae", width=2.4 if v == 0 else 1.2, double=v == 0)
        sk.text(54, y(v), str(v), size=23, anchor="end", color=LINE["gray"])
    for n in (0, 10, 20, 30, 40, 50, 60):
        sk.text(x(n), 406, "birth" if n == 0 else str(n), size=23, color=LINE["gray"])
    sk.text(365, 446, "lives lived", size=25)
    for pts, col in ((dark, LINE["rust"]), (eyes, LINE["slate"])):
        for (a, b), (c, d) in zip(pts, pts[1:]):
            sk.line(x(a), y(b), x(c), y(d), color=col, width=3.2, rough=0.3, double=False)
        for a, b in pts:
            sk.out.append(f'<circle cx="{x(a):.1f}" cy="{y(b):.1f}" r="5" fill="{col}" stroke="#f9f2e8" stroke-width="2"/>')
    sk.text(x(40) + 14, y(8.18), "with eyes: 8.2", size=26, anchor="start")
    sk.text(x(60) + 8, y(3.77) + 34, "without eyes: 3.8", size=26, anchor="end")
    return sk.svg()


def fig_two_ways() -> str:
    sk = Sketch(720, 350, 167, "Two ways to learn. Chatbots learn from what people wrote. Bob learns only from his own "
                               "life.")
    # a pile of books
    for i, (w, col) in enumerate([(200, "#b88a5a"), (180, "#7f9bb5"), (210, "#9bb08a"), (170, "#c98f7a"),
                                  (190, "#b9a36d")]):
        y = 205 - i * 36
        x = 70 + (210 - w) / 2 + sk.j(8)
        sk.box(x, y, w, 30, fill=col, color=INK, width=2.0)
    sk.text(175, 290, "Chatbots learn from\nwhat people wrote", size=27)
    sk.text(360, 150, "vs", size=34, color=LINE["gray"])
    # Bob in a small world
    sk.box(440, 20, 250, 220, fill=WASH["sage"], color=LINE["sage"])
    sk.box(610, 50, 22, 120, fill="#d9b48f", color=LINE["rust"], width=2)
    sk.apple(660, 200, r=11)
    sk.apple(480, 60, r=11)
    sk.bob(530, 160, r=34, look=4)
    sk.text(565, 290, "Bob learns only from\nhis own life", size=27)
    return sk.svg()


def fig_hello() -> str:
    sk = Sketch(420, 190, 181, "Bob saying hi.")
    sk.bob(120, 115, r=56)
    sk.box(220, 28, 150, 74, fill=WASH["paper"], color=LINE["bronze"], width=2.2)
    sk.line(232, 102, 178, 82, color=LINE["bronze"], width=2.2)
    sk.text(295, 65, "hi!", size=38, color=LINE["bronze"])
    return sk.svg()


def fig(svg: str, caption: str = "") -> str:
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="fig">{svg}{cap}</figure>'


def photo(src: str, alt: str, caption: str, w: int, h: int) -> str:
    return (f'<figure class="fig photo"><img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy">'
            f"<figcaption>{caption}</figcaption></figure>")


# --------------------------------------------------------------------------------------------------------------------
# The posts, in reading order (the list shows them newest first)
def posts(github: str, mindlab: str) -> list[dict]:
    return [
        {"slug": "what-im-building", "date": "2026-12-22",
         "title": "What I\u2019m building, and why",
         "summary": "I tried to grow a civilization from nature alone. The people survived, but they never built on "
                    "what they learned. So now I\u2019m building a mind.",
         "body": f"""
<p>I started this in September 2026 with one question: if you program only nature, can a civilization grow by
itself? No list of inventions. No reward for inventing. No language model telling anyone what to do.</p>
<p>So I built ACL, a world of early people. They get hungry, tired and cold. They find partners, have children and grow
old. I write the physics and the bodies. Everything else is up to them.</p>
{photo("../img/scene_fire.jpg", "Early people around a fire in ACL", "A scene from ACL.", 1280, 720)}
<p>They survived. Some groups lived for centuries. But something was missing. About nine in ten useful inventions
died with the person who made them. Nobody built on anybody else\u2019s work. The world was fine. The minds were too
simple.</p>
<p>So in November I froze the world and started building a mind from scratch. I call him Bob.</p>

<h2>The one rule</h2>
{fig(fig_rule(), "I program the body, not the decisions.")}
<p>Bob gets hungry, but nobody tells him what food is. He has senses, but nobody tells him what they mean. He has to
find out by living. When I break this rule by accident, I stop and fix it. (I wrote about one of those times:
<a href="secret-help.html">when I was secretly helping my AI</a>.)</p>

<h2>How I test him</h2>
{fig(fig_loop())}
<p>My main studies go around the same loop. I write the plan, and what counts as a yes, before there is any data. AI
models (such as ChatGPT, Gemini and DeepSeek) attack the plan, I fix it, and then it is frozen. After the runs, the key
numbers are worked out a second time by code that never saw the first answer. Small early tests skip some of these
steps, and their records say so. Most answers are \u201cno\u201d. They stay in the record.</p>

<h2>Where it\u2019s going</h2>
{fig(fig_path())}
<p>Bob now has what I call a portable brain: one shared core (6,777 numbers) that can move from body to body, with a
small extra part for each new body. So far he has lived as a button presser, as a snake, and as a snake in 3D. I
also tried him as a <a href="without-eyes.html">snake with no eyes</a>. The goal is a brain that keeps learning in any world, with any body.
Then he goes back to ACL, and one day, I hope, into a real robot.</p>
<p>This is where I write down what happens, in plain words. The full records are on <a href="{github}">GitHub</a>.</p>
<aside class="callout next">
<h2>Corrected on January 1, 2027</h2>
<p>The first picture said that I write hunger, pain and tiredness. Bob has only hunger. I never gave him pain.</p>
</aside>
"""},
        {"slug": "death-loophole", "date": "2026-12-22",
         "title": "Bob found a loophole: dying looked cheaper than being hungry",
         "summary": "Bob kept crashing into walls on purpose. One part of his brain knew it was bad. Another part had "
                    "found a gap in how I built him.",
         # source: D:/acl/docs/HANDOFF_2026-12-22.md section 2C-2D; Mind Lab roundtable_death_loophole_2026-12-21.md,
         # candidate_b_validation/findings_val_candidate_b.md, candidate_b_bw_ni/recompute_bw_ni.md
         "body": f"""
<p>I put Bob in a game of Snake. He sees in eight directions, he gets hungry, and apples fix the hunger. Nobody tells
him what an apple is.</p>
{photo("../img/notes/snake2d.jpg", "Bob as a green snake on a grass board with two red apples", "Bob in Snake, after "
       "the fix (the viewer I use to watch him).", 480, 480)}
<p>In my first long run he started fine: 1.4 apples per life over the first 25 lives. Then he got worse. From life 51
to life 150, every single life ended the same way: six to eight steps in, he drove straight into a wall. One hundred
lives out of one hundred.</p>
<p>That was one run. When I later ran 16 fresh ones without the fix, most were not that extreme: about 1 in 10 of the
later lives ended in a quick crash, and about half ended in hunger. But nearly all of them stayed bad at the game.</p>

<h2>Two parts of Bob disagreed</h2>
{fig(fig_two_voices())}
<p>Bob\u2019s brain has a part that predicts what will happen next, and a part that scores how good the future looks.
The predictor was right: it knew the crash would wreck his body. But the scorer liked the wall better than turning,
and the scorer won.</p>

<h2>What the scorer got wrong</h2>
{fig(fig_looking_past())}
<p>I had never told the scorer that death is the end. After a crash it still added a guess about what comes next, as
if life went on. Those guesses drifted far away from anything real: minus 120 and minus 137, when an honest score there
can only be between about minus 10 and plus 10. In that mess, crashing now could look a little better than staying alive
and getting hungrier. He did not want to die. It was a gap in how I built his learning.</p>
<p>There was a second problem. The scorer learned mostly from memories of crashes. Crashes were about 1 in 100 of his
steps, but about half of what the scorer studied, because Bob replays surprising moments more often.</p>

<h2>The fix</h2>
<p>Two small changes. For the scorer, death is now the end: it does not look past it. And the scorer now learns from
an even mix of memories, not mostly crashes. The other parts still replay surprising moments more.</p>
{fig(fig_apples_fix(), "16 new test runs that were not used to find the fix, and random moves on the same boards.")}
<p>Apples per life went from 0.85 to 7.83. Random moves get about 0.3. (I did not freeze a plan for this test, but the
numbers were checked blind.)</p>
<p>Then I checked that the fix does not hurt him somewhere else, this time with a frozen plan: in Button World, with 160
new test runs, he survived more often with the fix (79.9% of lives against 74.4%). So the fix is now part of every
Bob.</p>
<p>But that world has a problem of its own. On December 22 I checked how random button presses do there, and
<strong>they survive every life</strong>. Random beats Bob in Button World (<a
href="{mindlab}/blob/master/portable/studies/random_floor/findings.md">the numbers</a>).</p>

<h2>Why random beats him</h2>
<p>In Button World the buttons get new jobs every life, and nobody tells Bob. So I tried a few small changes, 16 runs for
each:</p>
{fig(fig_why_random(), "Share of lives he survives in Button World. 16 runs of 5 lives each.")}
<p><strong>When the buttons keep their jobs, he learns them.</strong> He gets better every life, and in his last two lives
he eats clearly more than random presses do. <strong>When the jobs change, he gets stuck.</strong> Nothing makes him check
whether what he believes is still true. One random press in ten is enough to save him, most likely because it makes him
try things again.</p>
<p>I won\u2019t build random presses into him. That would be me acting for him. The next step is a curiosity that wakes up
when his own predictions stop working. (<a
href="{mindlab}/blob/master/portable/studies/button_random/findings.md">The full test</a>. It was a quick look for the cause, not a frozen study.)</p>
<p><strong>Added January 1, 2027:</strong> I tested that the same night. Waking up when he is surprised did not beat waking up at random
moments. What helped was simpler: the longer ago he tried a button, the more it pulls him again. With that he survives 97% of his lives
there. Random presses still survive all of them (<a
href="{mindlab}/blob/master/portable/studies/curiosity_wake/findings.md">the test</a>).</p>
<p>I like this story anyway. My job is to close the holes in how he learns, without telling him what to do.</p>
<aside class="callout next">
<h2>Corrected on December 22, 2026</h2>
<p>The first version of this post said Bob crashed because a new life starts with a full stomach. The code shows that is
wrong: he never learned from that moment. It also said he got better for 40 lives (he got worse after about 25), and it
did not say that the hundred crashes were one run, or that random moves beat him in Button World. The part on why random
beats him was added the same evening.</p>
</aside>
"""},
        {"slug": "practice-transfer", "date": "2026-12-22",
         "title": "Does practice in one world help in another?",
         "summary": "I moved Bob\u2019s brain from flat Snake into a 3D Snake. The small test looked like a yes. The big "
                    "test said something more interesting.",
         # source: Mind Lab (branch pilot/snake-3d-transfer) portable/studies/snake3d_transfer/findings_snake3d_main.md
         # and recompute_snake3d_main_blind.md; the pilot: D:/acl/docs/HANDOFF_2026-12-22.md section 2E
         "body": f"""
<p>People learn to ride a bike and then find a scooter easier. Does that happen to Bob? I wanted to know if his brain
carries real skill from one world to the next, or if it starts from zero every time.</p>
<p>So I built a 3D Snake: three boards stacked on top of each other, and Bob can now go up and down too. Then I moved
his shared core (the 6,777 numbers that every body uses) into it, and gave him a brand new body part for 3D.</p>
{photo("../img/notes/snake3d.jpg", "Three stacked boards with a green snake and red apples", "3D Snake: Bob on the "
       "middle floor, with his lines of sight.", 600, 445)}

<h2>Three brains, one test</h2>
{fig(fig_transfer_setup(), "Only the shared core moves. All three get the same new body part.")}
<p>One brain lived in flat Snake first. One lived in Button World first, a world with nothing to do with Snake (some
buttons feed him, some turn lamps on and off, some do nothing, and their jobs change every life). One brain never lived at all. All three had the
same new body part. If flat-Snake practice is real skill, the first brain should win.</p>

<h2>The small test looked like a yes</h2>
<p>My first small test (16 runs) showed the flat-Snake brain about 8 points ahead. That looked great, but the test was
too small to be sure, and a small test can fool you. So I ran a big one: 48 runs, 120 lives each.</p>

<h2>The big test said no, and something else</h2>
{fig(fig_transfer_bars(), "48 runs, 120 lives each.")}
<p>The flat-Snake brain was only about 2 points ahead of the fresh brain, and that is within the noise. The surprise
was Button World. On the boards where the apple is on another floor, the brain that had practised in Button World was
7 points ahead of the fresh one, and that difference was clear.</p>
<p>So what carried over was not Snake skill. It was more like a warm start: a brain that has lived somewhere before
gets going faster in a new body. My guess, which I have not tested yet: Button World has five buttons, and 3D Snake has
five moves, so that brain may have learned to use more of its choices.</p>
<p>The lesson I keep learning: a small test that looks like a yes is a reason to run a bigger test, not a reason to celebrate.</p>
"""},
        {"slug": "secret-help", "date": "2026-12-22",
         "title": "When I was secretly helping my AI",
         "summary": "I found my code quietly doing Bob\u2019s thinking for him. Then I found much more. This is what I "
                    "changed.",
         # source: Mind Lab AUDIT_meanings_2026-12-18.md, council_audit_2026-12-18.md; D:/acl/WORKLOG.md 18-19 Dec 2026
         "body": f"""
<p>On 18 December I caught something in a study where two Bobs live together. When one Bob got sick, he cried
out. And my code wrote \u201cthe other one is sick\u201d straight into the second Bob\u2019s memory. He never had
to learn what the cry meant. It was handed to him.</p>
<p>That breaks the one rule of this project: I program the body, never the meaning. So I stopped every study and
checked the whole thing, line by line. A panel of AI models checked my list, and a second AI coding tool went through
the code on its own. They found more.</p>

<h2>The strings I found</h2>
{fig(fig_puppet())}
<ul class="cannot">
<li><strong>A parent I scripted.</strong> As a child, every Bob copied a parent whose moves I had written by hand:
eat when energy is low, rest when tired. His first habits were mine.</li>
<li><strong>Reflexes that knew where food was.</strong> When hungry, a reflex walked him to the nearest food, using
the world\u2019s own labels, not what he had learned.</li>
<li><strong>A map seen from above.</strong> He saw the squares around him from the sky, straight into a perfect map,
and always knew exactly where he was.</li>
<li><strong>Walls marked for him.</strong> A small detail in his map told him which cells were walls before he ever
bumped one.</li>
<li><strong>Others counted as himself.</strong> What another Bob tasted counted in his memory as if he had tasted it,
by an amount I picked.</li>
</ul>
<p>The root of all of it: his memory kept the world\u2019s true labels (wall, food, poison) instead of only what he
saw.</p>
<p>I build Bob with AI coding assistants. Somewhere along the way, help slipped in that nobody asked for, and some of it
sat there for weeks before anyone noticed. It made Bob look smarter than he was.</p>

<h2>What I changed</h2>
{fig(fig_gate())}
<p>First, I wrote down every one of these mistakes, each with a rule, so they don\u2019t happen again. Then I started a
new brain from scratch, built so this kind of help is hard to sneak in. Everything built into it is on one short list:
his body\u2019s feelings, and a pull toward learning things he can still get better at. Nothing about what any button,
sense or thing means. Nothing about what to try or when.</p>
<p>Some of my older results came from a Bob with these strings attached. They don\u2019t count until I run them again,
clean.</p>
<p>It hurt to find this. But a result is only worth something if the help is gone.</p>
<p><strong>Added January 1, 2027:</strong> since December 23 one more thing is built in. The longer ago he tried something, the more it
pulls him again. It is the same pull for everything, and it does not say what any of it is good for. But it does push him to try, so
\u201cnothing about when\u201d is not quite true anymore.</p>
"""},
        {"slug": "worm-to-child", "date": "2026-12-22",
         "title": "Worm, insect, mouse, child: where Bob really is",
         "summary": "People ask if Bob could become AGI one day. Here is the ladder I think he is really on, and "
                    "which step he is standing on.",
         "body": f"""
<p>Charts of AI usually put today\u2019s chatbots high up on a line toward human level. Bob is not on that line at all, and that is on purpose.</p>
{fig(fig_two_ways())}
<p>Chatbots learn from a huge pile of what people wrote. That is why they can talk about anything. Bob learns only
from his own life: what he senses, what he does, and how his body feels after. That is much slower. But it is the way
every animal and every baby learns, and it is the part I want to understand.</p>

<h2>The ladder</h2>
{fig(fig_ladder())}
<p>This is my rough plan, not a scientific scale. Each step means learning more on his own, in more kinds of worlds,
with nobody writing the answers in.</p>
<ul class="honest">
<li><strong>Worm.</strong> Follow a smell, keep away from heat, feel your own body, learn from your own mistakes. This
is the step Bob is on, and he has not finished it. I let him play Snake with no eyes, only smell, heat and a feeling of
how his own body is bent. <a href="without-eyes.html">The answer was too close to call</a>. <strong>Added 27 December:</strong> he has now <a
href="worm-exam.html">passed an exam on smell</a>. Heat and the feeling of his own body were not in it.</li>
<li><strong>Insect.</strong> Put several senses together. Find the way. Remember places. Keep going for a long time
with no help.</li>
<li><strong>Mouse.</strong> Plan around things in the way. Explore because you are curious. Learn by watching others.
Stay alive when the world changes.</li>
<li><strong>Child.</strong> Play. Choose your own goals. Understand that others have minds. Pick up words that mean
something to you.</li>
<li><strong>Adult.</strong> Build on what others found out. This is what ACL\u2019s people never managed, and the reason
Bob exists.</li>
</ul>
<p>Worms solved staying alive long before brains got big, so the worm step is not nothing. And every step up has to be
earned in a test, with the plan written down first. I will tell you here when he climbs one.</p>
"""},
        {"slug": "without-eyes", "date": "2026-12-22",
         "title": "Bob without eyes: can he find food by smell?",
         "summary": "I took away Bob\u2019s eyes and gave him a nose, like a worm. Did he learn to follow the smell? "
                    "Honest answer: I can\u2019t say yet.",
         # source: Mind Lab (branch smell-snake) portable/studies/smell_snake/findings.md, recompute_smell_blind.md
         "body": f"""
<p>Some tiny worms have no eyes at all, and they still find food. They follow smells and move away from heat. So I
wondered: could Bob live like that?</p>
<p>I put him back in Snake and took away his eyes. He got three other senses:</p>
<ul>
<li><strong>Smell.</strong> One number: how strong the apples smell where his head is. It does not say where they are.</li>
<li><strong>Heat.</strong> One number that grows when he gets close to a wall.</li>
<li><strong>His own body.</strong> How each part of him is bent.</li>
</ul>
<p>Nobody told him what any of these numbers mean.</p>

<h2>The trick: ghost apples</h2>
{fig(fig_smell_test())}
<p>If Bob eats apples with a nose, that does not prove he uses it. He could just bump into food. So some Bobs smelled
<strong>ghost apples</strong>: a smell with no food behind it. If smell helps, Bobs with the real smell should eat more
than Bobs who smell ghosts. Other Bobs had no smell at all.</p>

<h2>What happened</h2>
{fig(fig_smell_bars(), "32 runs for each kind of Bob, 120 lives each. The bars show lives 41 to 120.")}
<p>Bobs with the real smell ate a bit more: 0.90 apples per life, against 0.83 with ghosts. But the runs differ so much
from each other that this gap could be luck. My rule, written down before the test, says that is not a yes. It is not a
no either. It is <strong>too close to call</strong>.</p>
<p>The feeling of his own body was too close to call as well. Bobs who had it ran into themselves a little less, but not
clearly.</p>

<h2>What he did learn</h2>
<p>Even without eyes, all the Bobs ate two and a half times what random moves get, or more, and lived about five times
as long. That includes the Bobs with no smell. So he learned something about staying alive in the dark. I just can\u2019t
say it was his nose.</p>
<p>With eyes, the same brain got almost 8 apples per life in an earlier test. So losing his eyes cost him a lot.</p>

<h2>Why it is hard</h2>
<p>One smell number tells you how close food is, not where it is. To use it, you have to remember how it smelled a moment
ago, notice whether it got stronger, and connect that to the turn you just made. Maybe Bob needs more practice. Maybe
this brain can\u2019t do it yet. This test can\u2019t tell those two apart.</p>
<p>Next I want to give him his eyes back and keep the nose, to see if he can use two senses together.</p>
<p><strong>Added 27 December:</strong> with a changed brain and a harder exam, new Bobs do find food by smell. <a
href="worm-exam.html">Bob passed his worm exam</a>.</p>
"""},
        {"slug": "walls-are-bad", "date": "2026-12-22",
         "title": "Nobody told Bob that walls are bad",
         "summary": "I never gave Bob pain. I looked inside his brain anyway, to see what a wall means to him. After a "
                    "few crashes, it looked bad.",
         # source: Mind Lab (branch smell-snake) portable/studies/look_inside/findings.md, recompute_blind_out.txt
         "body": f"""
<p>Pain is a strong and fast teacher. So I keep asking myself: does Bob need it?</p>
<p>In his Snake worlds he has one feeling, and that is hunger. When he hits a wall, his life ends with his hunger at the
maximum. That part I built. But nothing in him says \u201cwall\u201d or \u201cdanger\u201d. If a wall means something to
him, he had to find it out himself.</p>

<h2>Looking inside</h2>
{fig(fig_two_choices(), "The same made-up wall, shown to every Bob.")}
<p>I took 32 Bobs, 16 with eyes and 16 without. Between their lives I stopped the game and showed each one the same
made-up wall. Then I read one thing from his brain: how much worse does going straight look than turning away?</p>
<p>I asked it twice: once with the wall right in front of him, and once with the wall far away. If he just doesn\u2019t
like going straight, both answers come out the same. The difference between them is about the wall. He learned nothing
from my test. I only looked.</p>

<h2>He learned it, and fast</h2>
{fig(fig_wall_meaning(), "Zero means the wall changes nothing for him. The average of 16 Bobs for each line.")}
<p>At birth the wall meant nothing to them. Going only by what looked good or bad, they went straight about as often with a
wall in front of them as without one.</p>
<p>Then they started living. <strong>By the time the wall first clearly looked bad, a typical Bob with eyes had crashed
into one only twice.</strong> At the last look, none of the 32 would have walked into the wall. With the wall far away,
they still went straight 41% of the time with eyes, and 25% without.</p>
<p>Without eyes it took longer, and it was shaky. In 10 of those 16 Bobs the wall looked only a little bad again at some
later look.</p>
<p>Even standing next to a wall had started to look a little bad, before anything happened. That was strongest right beside
the wall and faded further away.</p>

<h2>What heat came to mean</h2>
<p>The Bobs without eyes are the interesting part. All they get near a wall is one number that goes up. I call it heat, but to
Bob it is just a number. Nobody explained it. Now, when it goes up, things look worse to him. It got its meaning from his
own life.</p>
<p>They also came to dislike going straight a little even when the wall was still far ahead. The Bobs with eyes did not
clearly do that.</p>

<h2>Knowing is not the same as doing</h2>
<p>With eyes, he seems to use what he learned. His wall crashes fell from 6.6 to 1.9 in every 1,000 steps. Without eyes they only
fell from 7.8 to 5.9. Heat tells him a wall is close. It never tells him which side it is on.</p>

<h2>Same wall, different Bobs</h2>
<p>Two people can have the same injury and feel very different pain. Something a little like that shows up here. The
wall looked bad to all 32, but not equally bad. With eyes, it looked twice as bad to some Bobs as to others. Without eyes,
the gap was even bigger. You might expect the ones who crashed more to mind it more, but I could not see that. I don\u2019t know yet what makes the difference.</p>

<h2>So does he need pain?</h2>
<p>Not for walls. Hunger and a few crashes were enough. That does not settle it for every danger. A wall is an easy one,
because the bad thing happens right away. A slow poison would be harder.</p>
<p>And I have to be careful with words. \u201cLooks bad\u201d means a lower number in his brain. It does not show that he
feels anything.</p>
<p>Next I want to know if he still remembers the danger after a long good time, and if it goes with him into a new
body.</p>
<p>This was a quick look inside, not a frozen study. I wrote down how I would read it before I ran it, and a second program,
written without seeing my answers, got the same numbers. It also caught a hole: my first version never asked about the wall
being far away. So I ran all 32 Bobs again with that question added, and corrected the numbers. (<a
href="{mindlab}/blob/smell-snake/portable/studies/look_inside/findings.md">The full record</a>.)</p>
"""},
        {"slug": "worm-exam", "date": "2026-12-27",
         "title": "Bob passed his worm exam",
         "summary": "No eyes, only a nose. Can he find food, learn which smell is bad, and still know it after living "
                    "somewhere else? This time the answer is yes, with a price.",
         # source: Mind Lab portable/studies/quiet_wires/exam_rules_out.txt and exam_harm_out.txt (96 new Bobs, 5056..5151),
         # design/portable_brain/worm_exam_secret_worlds.md (72 new Bobs, 5152..5223); blind second counts for all six rules
         "body": f"""
<p>A few days ago I took away Bob\u2019s eyes and gave him a nose. <a href="without-eyes.html">The answer was too close to
call</a>. So I changed his brain, wrote a harder exam, and tried again with new Bobs.</p>

<h2>The exam</h2>
<p>Bob lives in a small dark room. There is good food and bad food, and each has its own smell. The smells are mixed, so
good and bad feel almost alike. He has no eyes, only a nose with a left and a right side, a feeling when something stops
him, and his hunger. Nobody tells him what any of it means.</p>
{fig(fig_worm_exam())}
<p>To pass, he had to do four things:</p>
<ul class="honest">
<li>Find food by its smell.</li>
<li>Learn which smell is bad.</li>
<li>Still know it after living somewhere else, with other smells.</li>
<li>Do all of it as one Bob, in one life, with nothing changed by me on the way.</li>
</ul>
<p>I wrote down what counts as passing before the first new Bob was born. I also made up three worlds myself and kept
them secret until his brain was locked.</p>

<h2>What happened</h2>
{fig(fig_worm_bars(), "96 new Bobs. 0 means guessing, 100 means he always goes to the good food first.")}
<p>He passed all of it, my three secret worlds too. A second count from the raw files, by a separate AI that had not
seen the first count, gave the same answer.</p>
<p>And it was not a gift from me. Newborn Bobs only guess. Bobs whose hunger lied to them learned nothing.</p>

<h2>What it does not mean</h2>
<ul class="honest">
<li><strong>He is not a worm.</strong> He can do what a worm does in these four things. A real worm does much more.</li>
<li><strong>Not every Bob can do it.</strong> 75 of 96 managed everything alone. In my secret worlds it was 42 of 72.</li>
<li><strong>It has a price.</strong> This Bob finds 36% fewer apples in Snake than my main Bob. So he is a second Bob for
now, and the main one stays.</li>
</ul>

<h2>What comes next</h2>
<p>I want one Bob who is good at both. I have a candidate, and he is being tested now.</p>
<p>Then comes the question I care about most. Can a small brain like this grow into something bigger over many
generations, inside one world, the way life on Earth did? I don\u2019t know. I am starting to build that world.</p>
"""},
    ]


# --------------------------------------------------------------------------------------------------------------------
NICE_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
               "November", "December"]


def nice(d: str) -> str:
    y, m, dd = d.split("-")
    return f"{NICE_MONTHS[int(m) - 1]} {int(dd)}, {y}"


def page(path: str, title: str, desc: str, body: str, ld, base: str, header, footer, active: str = "notes",
         body_class: str = "reading notes", extra_head: str = "") -> None:
    (HERE / path).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{base}{path.removesuffix('index.html')}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{base}{path}">
<meta property="og:image" content="{base}img/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../img/favicon.ico" sizes="any">
<meta name="theme-color" content="#eae0cd">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..600&family=Patrick+Hand&family=Alegreya+Sans+SC:wght@500;700&display=swap" rel="stylesheet">
{extra_head}<link rel="stylesheet" href="../style.css?v=59">
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body class="{body_class}">
{header("../", active)}
<article class="sheet">
{body}
{signup_box("../")}
</article>
{footer("../")}
</body>
</html>
""", encoding="utf-8")


def build(base: str, author: str, author_alt: list[str], github: str, mindlab: str, today: str, header,
          footer) -> list[str]:
    """Write notes/index.html and one page per post; return their paths (for the sitemap). `header(prefix, active)` and
    `footer(prefix)` are the site's menu bar and footer (make_site.py)."""
    OUT.mkdir(exist_ok=True)
    P = posts(github, mindlab)
    person = {"@type": "Person", "name": author, "alternateName": author_alt, "url": base + "about.html"}
    paths = ["notes/"]
    for i, p in enumerate(P):
        path = f"notes/{p['slug']}.html"
        paths.append(path)
        prev_p, next_p = (P[i - 1] if i > 0 else None), (P[i + 1] if i + 1 < len(P) else None)
        nav = '<nav class="postnav">'
        nav += (f'<a class="prev" href="{prev_p["slug"]}.html"><span>Before</span>{prev_p["title"]}</a>'
                if prev_p else "<span></span>")
        nav += (f'<a class="next" href="{next_p["slug"]}.html"><span>Next</span>{next_p["title"]}</a>'
                if next_p else "<span></span>")
        nav += "</nav>"
        body = f"""<header>
<p class="kicker"><a href="./">Notes from the lab</a> · <time datetime="{p['date']}">{nice(p['date'])}</time></p>
<h1>{p['title']}</h1>
<p class="lede">{p['summary']}</p>
</header>
{p['body']}
<p class="signoff">\u2014 Abdurashid</p>
{nav}"""
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
              "description": p["summary"], "url": base + path, "datePublished": p["date"], "dateModified": today,
              "author": person, "image": base + "img/share.png",
              "isPartOf": {"@type": "Blog", "name": "Notes from the lab", "url": base + "notes/"}}
        page(path, f"{p['title']} | Notes from the lab", p["summary"], body, ld, base, header, footer)

    items = "".join(f"""<li><a href="{p['slug']}.html"><span class="t">{p['title']}</span>
<span class="s">{p['summary']}</span></a><time datetime="{p['date']}">{nice(p['date'])}</time></li>
""" for p in reversed(P))
    first = P[0]
    body = f"""<header class="notes-head">
{fig_hello()}
<h1>Notes from the lab</h1>
<p class="lede">Short notes about building Bob, a small brain that learns only from its own life. What worked, what
didn\u2019t, and what I learned, in plain words.</p>
<p class="start">New here? Start with <a href="{first['slug']}.html">{first['title']}</a>.</p>
</header>
<ul class="notes-list">
{items}</ul>"""
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Notes from the lab", "url": base + "notes/",
          "author": person, "description": "Short notes about building Bob, in plain words."}
    page("notes/index.html", "Notes from the lab | ACL", "Short notes about building Bob, a small brain that learns "
         "only from its own life: what worked, what didn't, in plain words.", body, ld, base, header, footer)
    return paths

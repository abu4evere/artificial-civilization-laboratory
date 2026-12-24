"""The two pictures of the second Bob story. Numbers: D:/mindlab/portable/studies/fly_cells/results.txt (96 new Bobs)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Georgia"
PAPER, INK, SOFT, TEAL, GREY, RUST = "#f5f1e6", "#26251f", "#7a7266", "#2f6d72", "#b9b2a3", "#b4532c"


def page(h):
    f = plt.figure(figsize=(16, h), dpi=100, facecolor=PAPER)
    return f


# 1: right in both houses, life A after 10,000 steps
rows = [("Moves by dice", 22.1, 20.7, 23.5), ("Bob as he was", 18.5, 16.1, 21.1), ("A bigger Bob", 18.3, 16.1, 20.5), ("Bob with the fly's cells", 46.4, 43.8, 48.9)]
f = page(7.6)
f.text(.065, .915, "Rooms where the first bite was right in both houses, out of 100", fontsize=27, color=INK)
f.text(.065, .855, "Bob lived in both houses from birth. The average of 96 new Bobs. Thin lines: 95% range.", fontsize=18, color=SOFT)
a = f.add_axes([.30, .10, .64, .69], facecolor=PAPER)
for i, (n, m, lo, hi) in enumerate(rows):
    y = len(rows) - 1 - i
    a.barh(y, m, height=.56, color=TEAL if "fly" in n else GREY)
    a.plot([lo, hi], [y, y], color=INK, lw=2)
    a.text(-1.2, y, n, ha="right", va="center", fontsize=21, color=INK)
    a.text(hi + 1, y, f"{m:.1f}", va="center", fontsize=26, color=INK)
a.axvline(71, color=SOFT, lw=2, ls=(0, (6, 5)))
a.text(70, 2.5, "a Bob with only\none rule to learn: 71", ha="right", va="center", fontsize=18, color=SOFT)
a.set_xlim(0, 80), a.set_ylim(-.5, 3.5), a.axis("off")
f.savefig("chart_both_houses.png", facecolor=PAPER), plt.close(f)

# 2: what is left of home, life B
steps = [0, 300, 1000, 2000, 3000]
today, fly = [78.2, 59.0, 26.0, -2.4, -15.5], [77.1, 51.5, 38.5, 23.8, 18.9]
tl, th = [75.1, 54.8, 20.9, -8.1, -20.5], [81.1, 63.2, 31.1, 3.4, -10.3]
fl, fh = [74.2, 47.8, 34.9, 19.6, 14.4], [79.8, 55.4, 42.0, 27.8, 23.2]
f = page(8.6)
f.text(.065, .925, "What is left of home while he lives somewhere else", fontsize=27, color=INK)
f.text(.065, .872, "100 = always right at home, 0 = knows nothing, below 0 = follows the wrong rule. 96 new Bobs, 95% range.", fontsize=18, color=SOFT)
a = f.add_axes([.09, .12, .68, .69], facecolor=PAPER)
a.axhline(0, color=SOFT, lw=2, ls=(0, (6, 5)))
for m, lo, hi, c in ((today, tl, th, RUST), (fly, fl, fh, TEAL)):
    a.fill_between(steps, lo, hi, color=c, alpha=.16, lw=0)
    a.plot(steps, m, color=c, lw=3.5, marker="o", ms=10, mec=PAPER, mew=2)
a.text(3080, 18.9, "with the fly's cells: 18.9", va="center", fontsize=20, color=INK)
a.text(3080, -15.5, "Bob as he was: \u221215.5", va="center", fontsize=20, color=INK)
a.set_xlim(-60, 3060), a.set_ylim(-35, 100)
a.set_xticks(steps, ["he moves", "300", "1,000", "2,000", "3,000 steps\nin the other house"], fontsize=16, color=INK)
a.set_yticks([0, 50, 100], ["0", "50", "100"], fontsize=16, color=INK)
a.tick_params(length=0, pad=8)
for s in a.spines.values():
    s.set_visible(False)
f.savefig("chart_left_of_home.png", facecolor=PAPER), plt.close(f)

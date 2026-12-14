"""Extract a year of ACL minds from one control world, read-only, for the mind map page.

Uses the control code (code_e13r) and its own read-only mindview module. Writes mindmap_data.json next to this file.
  python mindmap_data.py [seed] [start_year]
"""
import json
import sys
from pathlib import Path

CODE = Path(r"D:\acl\experiments\E13R_replication\code_e13r")
sys.path.insert(0, str(CODE))
import acl  # noqa: E402
assert Path(acl.__file__).resolve().parent == (CODE / "acl").resolve()
from acl.config import Config  # noqa: E402
from acl.world import World  # noqa: E402
from acl import mindview  # noqa: E402

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 501
START = int(sys.argv[2]) if len(sys.argv) > 2 else 10     # year, or a negative number of weeks before extinction
OUTNAME = sys.argv[3] if len(sys.argv) > 3 else "mindmap_data.json"
STRIDE = int(sys.argv[4]) if len(sys.argv) > 4 else 1      # keep every STRIDE-th week (the world still steps every week)
WPY = 52

w = World(Config(seed=SEED, anticipation_weight=1.0))
if START >= 0:
    first, n_weeks = START * WPY, WPY
else:
    # find the extinction week with a first, read-only pass
    probe = World(Config(seed=SEED, anticipation_weight=1.0))
    while probe.living():
        probe.step()
    first, n_weeks = max(0, probe.tick + START), -START
for _ in range(first):
    w.step()
c = w.cfg

terrain = [[1 if t.water else 0 for t in row] for row in w.tiles]
names = {}
frames = []
for week in range(n_weeks):
    if not w.living():
        break
    w.step()
    tick = w.tick
    if week % STRIDE != STRIDE - 1 and w.living():
        continue
    food = [[0 if t.water else round(min(1.5, t.plants / (c.plant_cap * t.fertility)) if t.fertility > 0 else 0, 2)
             for t in row] for row in w.tiles]
    people = []
    for p in w.living():
        st = p.stage(tick)
        names[p.id] = p.name
        d = {"id": p.id, "sex": p.sex, "stage": st, "x": p.loc[0], "y": p.loc[1], "partner": p.partner,
             "age": round(p.years(tick), 1)}
        if st in ("adult", "elder", "teen"):
            m = mindview.mind(w, p)
            rel = sorted(((q, r) for q, r in p.rel.items() if q in w.people and w.people[q].alive),
                         key=lambda kv: -(abs(kv[1].affection) + kv[1].familiarity))[:8]
            home = p.home()
            d.update({
                "seeker": st == "adult" and p.partner is None and p.years(tick) < 45,
                "health": round(p.health), "starving": bool(p.starving),
                "food": round(p.edible() / max(1e-9, p.need(c, tick)), 2),
                "action": p.last_action, "doing": p.doing,
                "state": m["state"], "feel": m["feelings"],
                "weighed": [[o["text"], round(o["score"], 2), o["chosen"]] for o in m["weighed"]],
                "thoughts": [[t["text"], round(t["pull"], 2)] for t in m["thoughts"][:5]],
                "heard": m["heard"][:4],
                "puzzles": [x["text"] for x in m["puzzles"][:3]],
                "rel": [[q, round(r.affection, 2), round(r.trust, 2), round(r.familiarity, 2), round(r.grudge, 2)]
                        for q, r in rel],
                "places": [[int(k.split(",")[0]), int(k.split(",")[1]), round(v, 2)] for k, v in p.places.items()],
                "home": list(home) if home else None,
            })
            if week == 0 or p.id not in {q["id"] for f in frames for q in f["people"] if "genes" in q}:
                d["genes"] = {g: round(v, 2) for g, v in p.genes.items()}
        people.append(d)
    frames.append({"week": tick, "season": w.season, "people": people, "food": food})

out = {"stride": STRIDE, "seed": SEED, "year": first // WPY, "first_tick": first, "extinct": not w.living(), "w": c.width, "h": c.height, "perception": c.perception, "reach": c.reach,
       "terrain": terrain, "names": names, "frames": frames}
p = Path(__file__).with_name(OUTNAME)
p.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
print(f"wrote {p.name}: {p.stat().st_size // 1024} KB, {len(frames)} weeks, "
      f"{len(frames[0]['people'])} people in week one")

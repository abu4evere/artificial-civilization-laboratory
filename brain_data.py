"""Extract the decision machinery of every grown person in one control world, read-only, for the brain view.

Per person and week: the active situation (context), the 32 x 19 learned habit table (p.q), body and feelings, genes,
and the options weighed with their scores and their learned share. Control code (code_e13r); nothing is written to it.
  python brain_data.py [seed] [start_year] [out.json]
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
from acl.person import ACTIONS, A, N_ACTIONS, N_CONTEXTS  # noqa: E402
from acl.mind import hunger_of  # noqa: E402

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 501
START = int(sys.argv[2]) if len(sys.argv) > 2 else 10
OUT = sys.argv[3] if len(sys.argv) > 3 else "brain_data.json"
WPY = 52

w = World(Config(seed=SEED, anticipation_weight=1.0))
for _ in range(START * WPY):
    w.step()
c = w.cfg
names, frames = {}, []
for week in range(WPY):
    w.step()
    tick = w.tick
    people = []
    for p in w.living():
        if p.stage(tick) not in ("teen", "adult", "elder"):
            continue
        names[p.id] = p.name
        deps = w.dependents(p.id)
        hunger = hunger_of(w, p, sum(d.need(c, tick) for d in deps))
        people.append({
            "id": p.id, "sex": p.sex, "age": round(p.years(tick), 1), "partner": p.partner,
            "ctx": p.last_ctx, "action": p.last_action,
            "q": [round(v * 100) for v in p.q],
            "body": {"hunger": round(hunger, 2), "thirst": round(p.thirst, 2), "fatigue": round(1 - p.energy / 100, 2),
                     "health": round(p.health / 100, 2), "mood": round(p.mood, 2), "fear": round(p.fear, 2),
                     "anger": round(p.anger, 2), "grief": round(p.grief, 2), "loneliness": round(p.loneliness, 2)},
            "genes": {g: round(v, 2) for g, v in p.genes.items()},
            # options weighed: action, score, chosen; learned share = learned_weight x q[context, action]
            "weighed": [[a, round(sc, 2), int(ch), round(c.learned_weight * p.q[p.last_ctx * N_ACTIONS + A[a]], 2)]
                        for a, _aim, sc, ch in p.considered],
        })
    frames.append({"week": tick, "season": w.season, "people": people})

out = {"seed": SEED, "year": START, "actions": list(ACTIONS), "n_contexts": N_CONTEXTS,
       "learned_weight": c.learned_weight, "learning_rate": c.learning_rate, "discount": c.discount,
       "names": names, "frames": frames}
Path(__file__).with_name(OUT).write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
print(f"wrote {OUT}: {Path(__file__).with_name(OUT).stat().st_size // 1024} KB, "
      f"{len(frames)} weeks, {len(frames[0]['people'])} grown people in week one")

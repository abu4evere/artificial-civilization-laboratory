# Part B Report — Curiosity v1.1 (20 December 2026)

## Big picture
Part B (`REAL` vs `REAL-ZEROED`, 16 paired seeds `100..115`, 5 lives each, curiosity unchanged) is finished and blind-recomputed.
**Overall verdict:** **Exploration: Improves | Safety: Safety not established (crosses margin)**.

## Results (`REAL` vs `REAL-ZEROED`)
- **Primary exploration (`buttons_tried == 5` per life) — Improves:** `0.9625` vs `0.8500` (diff **`+0.1125`**, 95% CI `[+0.0250, +0.2000]`).
- **Survival (`>= -0.05`) — Within tolerance:** `0.7750` vs `0.7250` (diff `+0.0500`, 95% CI `[-0.0375, +0.1375]`; no directional harm).
- **Mean felt badness (`<= +0.02`) — Within tolerance:** `0.0909` vs `0.1211` (diff `-0.0303`, 95% CI `[-0.0660, +0.0023]`; no directional harm).
- **Mean meals (`>= -10%` relative) — Crosses margin (safety not established):** `149.68` vs `171.33` (`-12.64%`, 95% CI `[-29.54%, +9.71%]`; raw `-21.65`, `[-56.68, +14.68]`). Because the CI includes `0`, harm is not established, but safety within `-10%` is not established either.

## Verified build
- **Protocol / Tag:** `curiosity-v1-1-partB-frozen` -> `curiosity-v1-1-partB-done` (code `bdb883f7`, brain unchanged from `e48ba2ca`; `6,777` shared + `3,756` body-specific = `10,533` total).
- **Blind recompute:** Exact match on every number and verdict.

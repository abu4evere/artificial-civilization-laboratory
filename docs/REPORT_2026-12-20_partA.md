# Part A Report — Curiosity v1.1 (20 December 2026)

## Big picture
We verified read-only probes bit-for-bit, froze Part A (`curiosity-v1-1-partA-frozen`, code `e48ba2ca`), and ran all 16 paired REAL vs SHAM seeds (`100..115`, 5 lives each).
**4 of 6 rules passed (A1, A2, A3, A6), and 2 failed (A4, A5).** All numbers were confirmed by an independent blind recompute.

## Verified build
- **Commit / Tag:** `e48ba2ca` / `curiosity-v1-1-partA-frozen` (`127` tests passing, including bit-for-bit probe invariance on actions, metrics, RNG state, weights, optimizer states, and `LearningProgress` values).
- **Config:** Default `Config()` (`lp_window=20`, `reward_scale=10.0`).
- **Parameter counts:** `6,777` shared + `3,756` body-specific = `10,533` total.

## Part A Results (16 paired seeds `100..115`)
- **A1 (REAL > 0) — PASS:** `lp_sum_REAL = 2508.78` (95% CI `[2056.88, 2985.32]`), `16/16` seeds positive.
- **A2 (REAL > SHAM) — PASS:** `lp_mean_REAL = 0.1989` vs `SHAM = 0.0233` (diff `+0.1757`, 95% CI `[+0.1446, +0.2104]`), `16/16` pairs.
- **A3 (SHAM near 0) — PASS:** `SHAM / REAL = 0.1169` (`<= 0.15`), raw SHAM `lp_mean = 0.0233`, `lp_pos_frac = 0.0119`, `max_felt = 3.852`.
- **A4 (Within-life switch mastery then fade) — FAIL:** `N_vis = 16/16`, `N_mast = 13/16` (excluded `106, 109, 112`). On mastered switches, curiosity **rose** instead of fading: `lp_early = 0.3051` -> `lp_late = 0.8056` (diff `+0.5005`, 95% CI `[+0.0889, +1.0367]`).
- **A5 (Predictor learns lamp-switch control) — FAIL:** `N_qual = 16/16`. Late `e_action_lamps(switch) = 0.0794` (95% CI `[0.0752, 0.0838]`), missing `< 0.05`. All other A5 checks passed `16/16` (`switch` improved `-0.1728` from `step=1`, beat blind `+0.0447`, `explained = 0.2762`; `noise` flipped 1 lamp on `100%` of probes with MSE `0.1915 >= 0.10`; `switch` beat `noise` on error `-0.1121` and explained `+0.2850`).
- **A6 (Decision flips in REAL, capped in SHAM) — PASS:** `16/16` REAL seeds `> 0`; `REAL = 3.22%` vs `SHAM = 0.60%` (`0.1876x` REAL, under both `5%` and `25%` caps; diff `+2.61%`, 95% CI `[+2.06%, +3.20%]`).

## Next
- Thresholds were not changed. Part B (REAL vs REAL-ZEROED) remains separate and unfrozen.
- Decide whether to investigate why mastered switches (and `nothing` naturally) still earn late `lp_sig` (A4) and why `switch` lamp MSE plateaus around `0.079` (A5), or run Part B next as-is.

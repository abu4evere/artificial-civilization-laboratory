# Report: Logged Curiosity v1.1 Part B Baseline (2026-12-21)

**Build:** Curiosity v1.1 unchanged (`6,777` shared + `3,756` body-specific = `10,533` params), 16 paired seeds (`100..115`, `5` lives/seed = `80` lives/arm).
**Verification:** `test_checks.py` (`22 passed`), `160/160` lives bit-exact with frozen `partB_all.json`, and independent blind recompute (`recompute_logged.md`) matched identically.

## Big Picture
1. **Exploration advantage is genuine early speed, not just longer survival:** With all `80` lives in the denominator, `REAL` already leads by `+15.0 pp` at step `50` (`40/80` vs `28/80`, 95% CI `[+1.25, +30.00] pp`) and `+22.5 pp` by step `210` (`68/80` vs `50/80`, `[+8.75, +36.25] pp`).
2. **Meal reduction comes from fewer visits when available, not worse conversion:** Both arms had the feeder enabled ~`40%` of steps (`0.3965` vs `0.3975`), and `100%` of available feeder visits converted into meals (`11,974/11,974` in REAL; `13,706/13,706` in ZEROED). `REAL` simply visited the enabled feeder less often per available step (`0.1487` vs `0.1851`, diff `-0.0364` `[-0.0731, +0.0023]`).

Full details: `D:\mindlab\portable\studies\curiosity_partB\baseline_logged_findings.md`.

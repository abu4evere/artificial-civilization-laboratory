# Report: Candidate B Validation (`candidate/death-value-v1-2`, 2026-12-21)

**Branch:** `candidate/death-value-v1-2` at `D:\mindlab-candidate` (`master` at `D:\mindlab` remains untouched as the frozen Curiosity v1.1 baseline).  
**Tests:** `137 passed` (`portable/tests`), including 3 new tests for terminal masking (`test_value.py`, `test_agent.py`) and uniform Value replay (`test_replay.py`).  
**Validation:** `16` fresh paired seeds (`200..215`), independently blind-recomputed (`recompute_val_candidate_b.md`, exact agreement).

## Big Picture
1. **SnakeWorld (`16` seeds × `80` lives = `1,280` lives/arm):**
   - **L51–80 apples/life jumped 9.2×:** `0.85` (`Baseline`, max `10`) → **`7.83`** (`Candidate B`, max `35`; `41` in L21–50), diff **`+6.98`** `[+4.59, +9.66]`.
   - **L51–80 steps/life nearly doubled:** `114.35` → **`222.54`**, diff **`+108.19`** `[+55.46, +165.73]`.
   - **Early `<15`-step wall deaths (L51–80):** `10.0%` → **`3.1%`** (diff `-6.9 pp` `[-15.8, +0.2] pp`).
   - **`Value` runaway eliminated:** `v_min` went from **`-482.37`** (`Baseline`) to **`-12.28`** (`Candidate B`). (Still slightly below `-10` due to nonlinear `MLP` overshoot + online `lp_sig`.)
2. **ButtonWorld (`16` seeds × `5` lives = `80` lives/arm):**
   - **Coverage:** `90.0%` (`Baseline`) → **`95.0%`** (`Candidate B`), diff `+5.00 pp` `[-2.50, +15.00] pp`.
   - **Survival:** `78.75%` → **`77.50%`**, diff `-1.25 pp` `[-13.75, +13.75] pp`.
   - **Meals:** `137.76` → **`165.03`**, diff **`+27.26`** `[+7.17, +49.29]`.
   - **Mean felt badness:** `0.1067` → **`0.0965`**, diff `-0.0102` `[-0.0575, +0.0266]`.
   - **`Value` min:** `-20.39` → **`-11.94`** (seed mean `-10.79` → **`-4.76`**).

Full findings: `D:\mindlab-candidate\portable\studies\candidate_b_validation\findings_val_candidate_b.md`.

# Report: Candidate B ButtonWorld Non-Inferiority Check (2026-12-21)

**Protocol:** `study_candidate_b_buttonworld_frozen.md` (`candidate-b-bw-ni-frozen`)  
**Arms:** Candidate B (`candidate/death-value-v1-2`, brain at `6f071145`) vs. untouched Baseline (`master` at `65b051e3`)  
**Seeds:** `160` fresh seeds `300..459` × `5` lives/seed = **`800` lives/arm** (`24` pilot seeds excluded; blind-recomputed in `recompute_bw_ni.md`).

## Verdict: PASS
- **Baseline survival:** `595 / 800` (`74.38%`)
- **Candidate B survival:** `639 / 800` (`79.88%`)
- **Paired survival difference (`CAND_B - BASE`):** **`+5.50 pp`** (`+0.0550`, SD `0.2774`, SE `0.0219`)
- **One-sided 95% lower bound:** **`+1.88 pp`** (`+0.0188` ≥ `-0.0500` margin) → **PASS**
- **Two-sided 95% CI (context only):** `[+1.25, +9.75] pp` (`[+0.0125, +0.0975]`)

## Secondary Context Metrics
- **Full button coverage:** `92.00%` → **`96.00%`** (`+4.00 pp`, `[+1.63, +6.38] pp`)
- **Mean felt badness:** `0.1128` → **`0.0937`** (`-0.0192`, `[-0.0349, -0.0034]`)
- **Mean meals:** `151.12` → **`170.90`** (`+19.77`, `[+8.80, +31.26]`)
- **Extreme `Value` min (seed-mean / overall):** `-12.94 / -60.99` → **`-5.03 / -21.00`**

`D:\mindlab` `master` (`65b051e3`) remains unchanged pending the creator's sign-off to merge `candidate/death-value-v1-2`.

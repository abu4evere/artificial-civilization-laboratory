# Report: 3D Snake Transfer Pilot (`2D -> 3D`, 2026-12-21)

**Branch:** `pilot/snake-3d-transfer` (`snake3d-transfer-pilot-done`) built from `master` `4d0ae5b7` (`master` untouched).  
**Sample:** `16` paired seeds (`500..515`), `80` 2D pretraining lives/seed (`5.59` L51–80 avg apples), `40` 3D lives/board/arm (`640` lives/arm), `0` shortest-legal-move board mismatches, blind-recomputed (`recompute_snake3d_pilot.md`).

## Primary Metric (`initial_apple_reached`)
- **`cross_layer` (requires layer change):** `2D-trained` `27.97%` (`179/640`) vs `fresh` `26.88%` (`172/640`) → gain **`+1.09 pp`** `[-4.22, +6.25] pp` → **INCONCLUSIVE**
- **`same_layer` (distance-matched control):** `2D-trained` `36.41%` (`233/640`) vs `fresh` `28.44%` (`182/640`) → gain **`+7.97 pp`** `[-2.34, +18.75] pp` → **INCONCLUSIVE**
- **Interaction (`cross_gain - same_gain`):** **`-6.87 pp`** `[-17.19, +2.66] pp` → **INCONCLUSIVE**

## Secondary Metrics
- **`cross_layer`:** censored time `445.8` vs `450.8`, apples `0.37` vs `0.35`, steps `78.6` vs `80.7`.
- **`same_layer`:** censored time `392.0` vs `438.2` (gain `-46.2`, `[-107.1, +11.1]`), apples `0.77` vs `0.49` (gain `+0.28`, `[-0.05, +0.71]`), steps `74.8` vs `76.9`.

Full findings: `D:\mindlab-snake3d\portable\studies\snake3d_transfer\findings_snake3d_pilot.md`.

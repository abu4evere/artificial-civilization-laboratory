# SP1 results (written by analyse_sp1.py; numbers from the raw output files)

**SMOKE: a code test of the analysis, not data.**

Worlds: 1 (expected 32); extinct: 0; fingerprints: ['3d46cd2c1cd2c514d37ec73072c5097854d26270e6ab6fd3da6ab7606b4eb89f']
Run checks pooled: {'taken': 366, 'taken_mismatch': 0, 'top_lessons': 4554, 'offer_miss': 0}

## The funnel (invented kinds, born in years 100-190; each kind counted once per stage)

- A (born): 611
- B (offered at least once): 199
- C (shown at least once): 190
- Dt (learned by a non-inventor through a lesson): 57
- Dany (learned by a non-inventor by any social route): 57
- Dcopied (learned by watching): 0
- E (a learner had the parts in hand in some week): 38
- F (made by a non-inventor who learned it): 22
- Fany (made by any non-inventor (any route, incl. own)): 47
- copy-error kinds (reported apart): 31

## Primary: conditional pass rate at each step (pooled; world bootstrap 95%, 10,000 draws)

- B|A: 0.3257 [0.3257, 0.3257] (199 of 611)
- C|B: 0.9548 [0.9548, 0.9548] (190 of 199)
- D-taught|C: 0.3000 [0.3000, 0.3000] (57 of 190)
- E|D-any: 0.6667 [0.6667, 0.6667] (38 of 57)
- F|E: 0.5789 [0.5789, 0.5789] (22 of 38)

**Lowest step (frozen rule): D-taught|C** = 0.3000 [0.3000, 0.3000]; no other step's interval overlaps it

## Secondary

- Lesson outcomes (top-level lessons of invented kinds, n = 4552): known 1313 (0.288); distrust 0 (0.000); declined 2356 (0.518); missing_part 564 (0.124); taken 218 (0.048); taken_wrong 101 (0.022)
- D-copied | A: 0.0000 [0.0000, 0.0000] (0 of 611)
- D-any | A: 0.0933 [0.0933, 0.0933] (57 of 611)
- F-any | A: 0.0769 [0.0769, 0.0769] (47 of 611)
- inventor ever teaches while knowing K | A: 0.7316 [0.7316, 0.7316] (447 of 611)
- inventor's value for K ever > 0.15 | A: 0.3306 [0.3306, 0.3306] (202 of 611)
- inventor made K again | A: 0.1015 [0.1015, 0.1015] (62 of 611)
- a non-inventor got K on their own (own or heated) | A: 0.2062 [0.2062, 0.2062] (126 of 611)
- lost by year 200 | A: 0.3453 [0.3453, 0.3453] (211 of 611)
- learner-weeks with the parts in hand: 0.2565 [0.2565, 0.2565] (21814 of 85033)
- non-inventor knower-weeks with value > 0.05: 0.5267 [0.5267, 0.5267] (185469 of 352162)
- non-inventor knower-weeks with the parts in hand: 0.2980 [0.2980, 0.2980] (104953 of 352162)
- non-inventor knower-weeks with make K in the top 4 options: 0.0333 [0.0333, 0.0333] (11731 of 352162)
- non-inventor knower-weeks choosing to make K: 0.0034 [0.0034, 0.0034] (1207 of 352162)
- inventor knower-weeks with value > 0.05: 0.7542 [0.7542, 0.7542] (103771 of 137582)
- inventor knower-weeks with the parts in hand: 0.0526 [0.0526, 0.0526] (7232 of 137582)

## Per world (kinds per stage)

seed | A | B | C | Dt | Dany | Dcopied | E | F | Fany
---|---|---|---|---|---|---|---|---|---
9901 | 611 | 199 | 190 | 57 | 57 | 0 | 38 | 22 | 47

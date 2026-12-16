# KS-94 results, 2026-12-16

Protocol: `../ks94-protocol-2026-12-16.md` (committed before the code, 1b67fdb; the paper it rests on was read first). Code: `code/tohum94_monoid.py`. One run. Elementary arithmetic; no instrument.

**Outcome: all six gates passed and all eight predictions held. On integer progressions closed under multiplication the gap definition of KS-79 is the irreducibility of arithmetical congruence monoids, and the run reproduces the theorems and examples of Hartzer and O'Neill (2016). KS-80's robustness law carries over with the rectangle taken inside the sequence: a number's robustness depends on which sequence it is read in. Most of the predictions follow from first-order pencil work and came out nearly exact; they are checks of an argument more than discoveries.**

## Arm A: calibration (exact, elements up to 20000)

| Monoid | Elements | Gaps | Gaps that are composite integers | Elements with two or more splits | Theorem 3.3 applies and holds |
|---|---|---|---|---|---|
| M(1,2) | 9999 | 2261 | 0 | 3878 | – |
| M(1,3) | 6666 | 2597 | 1473 | 1665 | – |
| M(1,4) | 4999 | 2331 | 1206 | 799 | – |
| M(4,6) | 3333 | 2177 | 2177 | 619 | – |
| M(9,12) | 1666 | 1369 | 1369 | 109 | – |
| M(6,10) | 2000 | 1482 | 1482 | 164 | – |
| M(10,15) | 1333 | 1158 | 1158 | 74 | – |
| M(7,42) | 477 | 409 | 408 | 14 | yes |
| M(2,2) | 10000 | 5000 | 4999 | 4330 | yes |
| M(3,6) | 3333 | 2222 | 2221 | 780 | yes |
| M(5,20) | 1000 | 800 | 799 | 74 | yes |

| Gate | Expected | Result |
|---|---|---|
| GA1 | gaps of the table = irreducibles from divisors, eleven monoids | passed |
| GA2 | a > 1, a \| b: non-gap if and only if ≡ a² mod ab | passed (four monoids) |
| GA3 | every non-gap ≡ a² mod b·gcd(a, b) | passed (eleven) |
| GA4 | the paper's examples (first reducibles of M(7,42); 9, 21, 49 and 441 in M(1,4); four products in M(9,12)) | passed |
| GB | tolerance arms at zero deformation give exactly the irreducibles; all reducibles covered at δ = 10⁻⁶ | passed |

## Arm B: random deformation (ε = 0.01, 200 deformations, 16 sizes)

| Sequence | Reducibles (all in range) | robustness·w_M/ε in [1, 4] | 5 % / median / 95 % | Spearman with 1/w_M | with the integers' 1/w | ratio against number of splits |
|---|---|---|---|---|---|---|
| M(1,4) to 8000 | 997 | 99.3 % | 1.88 / 2.10 / 3.08 | 0.986 | 0.803 | 0.63 |
| M(4,6) to 12000 | 686 | 99.1 % | 1.89 / 2.15 / 3.29 | 0.988 | 0.882 | 0.82 |

- Where the two rectangles differ (w_M ≥ 1.5·w) in M(1,4): 255 elements. With w_M, 98.8 % in [1, 4], median 2.09. With the integers' w, 19.6 %, median 0.70.
- Irreducibles of M(1,4): 499 primes and 503 composite integers. Covered in fewer than 15 % of deformations at every size: all. Mean covered share: 0.00061 for the primes, 0.00056 for the composite integers.
- Median of robustness·w_M/ε by number of splits: M(1,4) 1: 2.08, 2: 2.28, 3: 2.67, 4: 3.35; M(4,6) 1: 2.05, 2: 2.38, 3: 2.57, 4: 3.13.

## Arm C: stretch (ε = 0.01)

M(7,42) to 60000, 204 reducibles; η* = ε/42 = 2.38e-04.

| η / η* | reducible partners covered | irreducible partners covered |
|---|---|---|
| +0.25 | 100 % | 0.0 % |
| +0.50 | 100 % | 0.0 % |
| +0.80 | 100 % | 0.0 % |
| +1.50 | 0 % | 0.0 % |
| +3.00 | 0 % | 0.0 % |
| +10.00 | 0 % | 0.0 % |

M(1,4) to 8000, 997 reducibles.

| η | reducible partners covered | irreducible partners covered | rule right |
|---|---|---|---|
| 1e-06 | 100.0 % | 0.0 % | 100.0 % |
| 3e-06 | 44.4 % | 0.0 % | 100.0 % |
| 1e-05 | 11.6 % | 0.0 % | 100.0 % |
| 3e-05 | 3.3 % | 0.0 % | 100.0 % |
| 1e-04 | 0.8 % | 0.0 % | 100.0 % |
| 3e-04 | 0.2 % | 0.0 % | 100.0 % |
| 1e-03 | 0.2 % | 0.2 % | 99.8 % |

Negative η gives the same covered shares in both tables (identical).

M(4,6) to 12000 at η = ±3·10⁻⁴: reducibles with a split 4·N covered 100 %; the 162 reducibles above 2000 without one, 0 %; all reducibles 73.0 %.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | ≥ 75 % of ratios in [1, 4], both sequences | 99.3 %, 99.1 % | held |
| P2 | Spearman with 1/w_M ≥ 0.93 | 0.986, 0.988 | held |
| P3 | where they differ: w_M ≥ 70 % in range, and ≥ 20 points above the integers' w | 98.8 % against 19.6 % | held |
| P4 | irreducibles stay gaps; composite ones as the primes | all; difference 0.00006 | held |
| P5 | more splits, larger ratio (Spearman ≥ 0.2) | 0.63 | held |
| P6 | M(7,42): all covered below η*, at most 15 % above | 100 % and 0 % | held |
| P7 | M(1,4): the smallest-miss rule right for ≥ 90 % at every η | at least 99.8 % | held |
| P8 | M(4,6): splits 4·N protected, others not | 100 % and 0 % | held |

## Reading

- **The gap definition is a known notion where the sequence is closed under multiplication.** Eleven monoids, every gap an irreducible and conversely; the paper's two modular statements and its worked examples come out. This arm is a reproduction, and its first gate compares two computations of one definition.
- **For the table, compositeness in the integers does not exist.** In M(1,4) half of the gaps are composite integers (9, 21, 49, …); in M(4,6), M(9,12), M(6,10), M(10,15) all of them are. Under deformation they are indistinguishable from the primes of M(1,4).
- **Robustness belongs to the pair (number, sequence).** 165 in M(1,4) is 5·33 and nothing else, because 11·15 has both sides outside the sequence; its robustness follows 33, not 15. Over the 255 such elements the integers' rectangle is wrong by a factor of three (0.70 against 2.09).
- **The constant is 2.** The median of robustness·w_M/ε is 2.10 and 2.15; the pencil estimate in KS-80's protocol was that coverage falls to one half near δ = 2ε/W. In KS-80 on the integers only 80.5 % of ratios fell in [1, 4]; here 99 %, because accidents are rarer in a thinner sequence, as the protocol expected.
- **A periodic monoid falls at once; an aperiodic one peels.** In M(7,42) every reducible is 7 times an element, the miss of that split is 42·|η| whatever the element's size, and all 204 reducibles are covered up to 0.8·η* and none from 1.5·η*. In M(1,4) there is no such split; the reducibles go one by one, by the smallest (M − 1)(N − 1). M(4,6) has both kinds at once.

## Post-hoc observations

- **M(1,4) is far more fragile under stretch than M(7,42)**: more than half of its reducibles are gone at η = 3·10⁻⁶, while M(7,42) holds everything until 1.9·10⁻⁴. The pencil formula says why (a miss of about η·n against a miss of 42·η), but I had not put the two side by side before the run.
- **The ratio rises steadily with the number of splits**: about 2.1, 2.3, 2.6 to 2.7, 3.1 to 3.3 for one to four splits, in both sequences; the correlation is 0.63 and 0.82, far above the 0.2 asked. Each further rectangle is a further chance. No formula was fitted.
- **The stretch rule was right for every element** except two accidental coverings at η = 10⁻³. P6, P7 and P8 are therefore not evidence of anything beyond the first-order formula being correct; I set their thresholds as if accidents would matter and they did not.
- **Eight of eight.** The predictions were not risky: each was a consequence of one linear formula for the miss. The informative results are P3 and P4, which could have failed if the integers' structure leaked into the table, and the calibration.

## What this does not show

- Nothing about the zeros, the form, or a formula for primes.
- No novelty is claimed. The survey of this subject was not read; that deformation with a tolerance has not been studied for these monoids rests on one day's search.
- Three sequences in the deformation arms, one tolerance, uniform noise, first-order sizes only.
- The sequences here are integer progressions deformed by real amounts. A sequence of real numbers closed under multiplication from the start (Beurling's systems) was not run.

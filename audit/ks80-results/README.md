# KS-80 results, 2026-12-15

Protocol: `../ks80-protocol-2026-12-15.md` (committed before the code, 5e594be). Code: `code/tohum80_dayaniklilik.py`. One run. Elementary arithmetic; no instrument.

**Outcome: both gates passed and all five predictions held, two of them by a hair (P1: 80.5 % against a threshold of 80 %; P2: 0.951 against 0.95). Under structureless deformation the order in which composites turn into gaps belongs to the number: it follows w(c), the larger side of its most nearly square rectangle. Numbers with many factorizations last longer than w(c) alone says.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | at δ = 0 the gaps are the 303 primes up to 2000 | 303, the primes | passed |
| G2 | at δ = 10⁻⁶ every composite covered in all 200 deformations | all 1696 | passed |

## Measurements

Each element c + e_c, e_c uniform in [−δ, δ]; tolerance 0.01; 200 deformations at each of 16 values of δ.

| δ | composites covered (average) | primes covered (average) |
|---|---|---|
| 1.0e-06 | 100.0 % | 0.0 % |
| 2.2e-06 | 100.0 % | 0.0 % |
| 4.6e-06 | 100.0 % | 0.0 % |
| 1.0e-05 | 100.0 % | 0.0 % |
| 2.2e-05 | 98.0 % | 0.0 % |
| 4.6e-05 | 92.5 % | 0.0 % |
| 1.0e-04 | 83.4 % | 0.0 % |
| 2.2e-04 | 69.3 % | 0.0 % |
| 4.6e-04 | 50.5 % | 0.0 % |
| 1.0e-03 | 31.7 % | 0.0 % |
| 2.2e-03 | 18.0 % | 0.9 % |
| 4.6e-03 | 10.3 % | 2.1 % |
| 1.0e-02 | 6.8 % | 3.4 % |
| 2.2e-02 | 5.9 % | 4.8 % |
| 4.6e-02 | 5.7 % | 5.4 % |
| 1.0e-01 | 5.7 % | 5.5 % |

All 1696 composites have a robustness inside the range (the δ at which they are covered in half of the deformations).

| | value |
|---|---|
| robustness × w / ε, 5 % / 25 % / median / 75 % / 95 % | 1.91 / 2.10 / 2.73 / 3.61 / 6.30 |
| share with that number between 1 and 4 | 80.5 % |
| rank correlation of robustness with 1/w | 0.9507 |
| rank correlation of robustness with F1's threshold (KS-79) | 0.290 |
| primes covered in fewer than 15 % of deformations at every δ | 100 % |

Examples:

| c | w(c) | divisors | robustness | robustness × w / ε |
|---|---|---|---|---|
| 4 | 4 | 3 | 4.51e-03 | 1.80 |
| 6 | 3 | 4 | 6.14e-03 | 1.84 |
| 9 | 6 | 3 | 3.63e-03 | 2.18 |
| 12 | 4 | 6 | 7.49e-03 | 2.99 |
| 100 | 20 | 9 | 2.69e-03 | 5.38 |
| 1001 | 77 | 8 | 4.59e-04 | 3.54 |
| 1024 | 64 | 11 | 6.98e-04 | 4.47 |
| 1147 | 37 | 4 | 4.91e-04 | 1.82 |

Between 1000 and 2000, the ten least robust composites, least first: 1994, 1982, 1966, 1954, 1942, 1934, 1882, 1906, 1894, 1874. The ten most robust, most first: 1680, 1008, 1080, 1260, 1440, 1092, 1512, 1050, 1980, 1800.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | robustness × w / ε between 1 and 4 for at least 80 % | 80.5 % | held (by 0.5 of a point) |
| P2 | rank correlation with 1/w at least 0.95 | 0.9507 | held (by 0.0007) |
| P3 | at least 95 % of primes covered in fewer than 15 % of deformations | 100 % | held |
| P4 | rank correlation with F1's threshold below 0.5 | 0.29 | held |
| P5 | ten least robust in 1000 to 2000 are 2p or 3p; ten most robust have w ≤ 50 | all ten are twice a prime; w of the most robust is at most 45 | held |

## Reading

- **There is an order that does not depend on a chosen family.** When every element is disturbed independently, a composite survives up to a disturbance of about 2ε/w(c) to 4ε/w(c), where w(c) is the larger factor of its most balanced factorization. The median of robustness × w / ε is 2.7; the pencil estimate was 2.
- **The least robust composites are twice a prime:** 1994 = 2·997, 1982 = 2·991, and so on. Their only rectangle is 2 by c/2, the most elongated one. They are the composites nearest to the primes in this sense. In KS-79's family F1 the same numbers were the *most* robust; that order was a property of the family (rank correlation 0.29 with this one).
- **The most robust are the numbers with many divisors:** 1680, 1008, 1080, 1260, 1440. They have a nearly square rectangle and many others besides.
- **Primes are the end of the scale, not a separate kind.** The scale runs from numbers with a square-like rectangle (w ≈ √c), through elongated ones (w up to c/2), to no rectangle at all.

## Post-hoc observations

- **w(c) is not the whole of it.** The upper tail of robustness × w / ε reaches 6.3 at the 95th percentile, and the ten most robust numbers are chosen by their number of divisors rather than by the smallest w. Several factorizations each give a chance of covering, and the chances add. The protocol said this could happen and did not put it in the formula. A quantity that sums 1/W over all factorizations would be the next thing to try; not tested.
- **Two thresholds were met by very little.** With P1 at 80.5 % and P2 at 0.951, a different set of seeds could have gone either way. The honest reading is "w(c) explains the order to about 0.95 and the scale for about four numbers in five", not "confirmed".
- **Accidents settle at 5.7 %** for composites and 5.5 % for primes at large δ, close to the 7 % estimated.

## What this does not show

- One kind of deformation (independent, uniform), one tolerance, numbers up to 2000.
- w(c) is an old arithmetic quantity; what is measured here is that it governs robustness under deformation. Whether this use of it is known was not searched.
- The scale orders composites. It gives the primes as its far end, which is again "what is left". No formula for the primes; nothing about the zeros or the form.

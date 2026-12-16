# KS-95 results, 2026-12-16

Protocol: `../ks95-protocol-2026-12-16.md` (committed before the code, c9d31a3; prior art read first). Code: `code/tohum95_beurling.py`. One run. Elementary arithmetic; no instrument.

**Outcome: the three gates passed; four of six predictions held and two failed. Both failures are mine and are kept: for P1 I chose a value of α (√5) that breaks an assumption the protocol itself states, and for P4 I set a bound exactly at the edge of my own estimate. What stands: in a real multiplicative system the generators cannot be read back exactly with a tolerance; the share misread is the tolerance times twice the density of composites, to within 3 % in the system with every generator real. Where the gaps are bounded below (the integers, the powers n^1.5) nothing is misread. Near the integers the reading is exact up to a size that grows like the inverse of the distance.**

## Gates

| | Expected | Result |
|---|---|---|
| G1 | α = 2: generators are the primes, nothing misread at ε = 0.1 | passed |
| G2 | the table of products gives the same covered set as "composites, and generators with a composite within ε" (up to 2000, two systems) | passed |
| G3 | generators p^1.5: every gap at least 1 (smallest 1.83), nothing misread at ε = 0.1 | passed |

## Arm R: 2 replaced by a real α, elements up to 4·10⁶

Share of generators read as composite, and in brackets its ratio to ε/(α − 1).

| α | density of non-integer elements | ε = 0.003 | ε = 0.01 | ε = 0.03 | smallest gap |
|---|---|---|---|---|---|
| sqrt5 = 2.2361 | 0.4045 | 0.141 % (0.58) | 0.456 % (0.56) | 1.344 % (0.55) | 0.0e+00 |
| e-0.6 = 2.1183 | 0.4471 | 0.269 % (1.00) | 0.887 % (0.99) | 2.632 % (0.98) | 5.2e-07 |
| 3^0.7 = 2.1577 | 0.4319 | 0.263 % (1.02) | 0.865 % (1.00) | 2.538 % (0.98) | 0.0e+00 |
| 2+pi/30 = 2.1047 | 0.4526 | 0.268 % (0.99) | 0.910 % (1.01) | 2.714 % (1.00) | 5.2e-07 |

Smallest gap for α = 2 + π/30 up to 10³, 10⁴, 10⁵, 10⁶, 4·10⁶: 4.2e-03, 5.2e-04, 3.7e-05, 3.8e-06, 5.2e-07.

## Arm N: α = 2 + h, ε = 0.01

| h | generators below 0.03/h | of them misread | smallest misread generator | × h | share misread in the upper half |
|---|---|---|---|---|---|
| 1.05e-02 | 1 | 0 | 191 | 2.000 | 1.00 % |
| 1.05e-03 | 9 | 0 | 1907 | 1.997 | 0.97 % |
| 1.05e-04 | 61 | 0 | 4817 | 0.504 | 1.00 % |
| 1.05e-05 | 416 | 0 | 38113 | 0.399 | 0.97 % |
| 1.05e-06 | 3119 | 0 | 211457 | 0.221 | 0.41 % |

Plateau expected: 0.99 % to 1.00 %.

## Arm G: every generator real (p + u, |u| ≤ 0.3), five seeds, generators between 1.5·10⁵ and 3·10⁵

| ε | misread | share | 1 − exp(−2ε·ρ_c) | ratio |
|---|---|---|---|---|
| 0.003 | 351 of 60745 | 0.58 % | 0.57 % | 1.02 |
| 0.01 | 1170 of 60745 | 1.93 % | 1.88 % | 1.03 |
| 0.03 | 3338 of 60745 | 5.50 % | 5.53 % | 0.99 |
| 0.1 | 10594 of 60745 | 17.44 % | 17.26 % | 1.01 |

Density of composites ρ_c in the five systems: 0.92, 0.88, 1.02, 1.11, 0.81.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | ratio to ε/(α − 1) in [0.8, 1.2], four α, three ε | nine of twelve between 0.98 and 1.02; the three for √5 are 0.58, 0.56, 0.55 | **failed** |
| P2 | ratio to 1 − exp(−2ε·ρ_c) in [0.8, 1.2], four ε | 1.02, 1.03, 0.99, 1.01 | held |
| P3 | nothing misread below 0.03/h | none, at every h | held |
| P4 | smallest misread generator × h in [0.05, 2] | 2.0001, 1.997, 0.50, 0.40, 0.22 | **failed** (first value) |
| P5 | plateau reached at h = 0.0105 | 1.00 % against 0.99 % | held |
| P6 | smallest gap below 10⁻⁴, four α | 5·10⁻⁷ twice; exactly 0 twice | held as written, see below |

## The two failures

- **P1.** The protocol says exact coincidences cannot occur for the irrational α used. That is false for √5: its square is 5. Every element √5^k·m with k even is an odd integer already in the system, so only odd k adds new points, and those are √5·n for odd n, of density 1/(2α) = 0.224 instead of 0.405. The ratio that follows is 0.553; measured 0.55 to 0.58. This is an explanation after the fact. I also chose 3^0.7, whose tenth power is 3⁷ = 2187, a second exact coincidence; it affects too few elements to move the rate.
- **P4.** My estimate for the first error through k = 1 was a size of 2(1 ± ε)/h, and I put the upper bound at 2. The first value is 2.0001. The onset is where the estimate said; the bound was badly placed.

## Reading

- **In a real system the generators are not exactly readable, and the error has a simple size.** With every generator real, the share of generators that lie within ε of a composite is 1 − exp(−2ε·ρ_c): 0.58 % at ε = 0.003, 17.4 % at ε = 0.1, the formula within 3 % at each. The composites fall, as far as this can see, at random relative to the generators.
- **The integers are a case where the error is zero, and not the only one.** The powers n^1.5 are a real system with nothing misread at ε = 0.1. What the two share is gaps bounded below, the property studied by Lagarias and Ruzsa. For the gap definition with a tolerance, that property, and not anything about primes, is what makes a system exactly readable.
- **Replacing a single prime is enough to lose it.** With 2 replaced by 2.105 the smallest gap falls from 4·10⁻³ (up to 10³) to 5·10⁻⁷ (up to 4·10⁶), as Ruzsa's Theorem 1 says it must, and 0.9 % of the primes are misread at ε = 0.01.
- **The approach to the integers is smooth in one sense only.** For α = 2 + h nothing is misread below 0.03/h, at any of five values of h over four decades; the first error comes at a size between 0.2/h and 2/h; far above, the plateau ε/(α − 1) is reached. So up to any fixed size the reading becomes exact once h is small enough, but for any fixed h, however small, the error at large sizes is the full plateau, about 1 %, and does not shrink with h.

## Post-hoc observations

- **The table found a redundant generator.** With α = √5 the list of generators contains both √5 and 5, and 5 = √5·√5. The table reads 5 as covered, at zero tolerance, and it is right: in that system 5 is not irreducible. The gap definition returns the irreducibles of the system, not the list it was built from. I had not planned this case; it came from my error in choosing α.
- **The first error moves from 2/h down to 0.2/h as h shrinks** (2.0, 2.0, 0.50, 0.40, 0.22). The protocol's argument allows this (higher powers of α drift faster, and more of them fit below a larger size); no formula was fitted.
- **The density of composites differs between the random systems by up to 38 %** (0.81 to 1.11), mostly from where the smallest generators fell; the formula holds in each through its own density. I pooled as preregistered.
- **P6 is weaker than it looks.** For two of the four α the smallest gap is exactly zero because of the coincidences above, which is not the phenomenon of Ruzsa's theorem. Only e − 0.6 and 2 + π/30 show it.

## What this does not show

- Nothing about the zeros, the form, or a formula for primes.
- No novelty is claimed. That the misreading rate has not been written down rests on three searches. It is a short consequence of the spacing questions that are in the literature.
- One replaced prime, one law for the random generators, sizes up to 4·10⁶ and 3·10⁵. The even spreading modulo 1 was assumed, not proved, and failed where α had an integer power.

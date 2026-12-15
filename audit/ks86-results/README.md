# KS-86 results, 2026-12-15

Protocol: `../ks86-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum86_polinom.py`. One run. **A demonstration of known theorems; nothing here was in doubt except my code.**

**Outcome: all three held. Over a finite field the owner's table has an exact closed form for its gaps, and the analogue of the hypothesis holds for every curve tried.**

## Arm A: gaps in the table of monic polynomials

Over F₂ (the tables for F₃ to degree 8 and F₅ to degree 5 are in `results.json`; all 25 rows agree):

| degree n | monic polynomials | gaps (counted from the table) | Gauss's formula | main term 2ⁿ/n | (n·gaps − 2ⁿ)/2^(n/2) |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | 2.0 | +0.000 |
| 2 | 4 | 1 | 1 | 2.0 | -1.000 |
| 3 | 8 | 2 | 2 | 2.7 | -0.707 |
| 4 | 16 | 3 | 3 | 4.0 | -1.000 |
| 5 | 32 | 6 | 6 | 6.4 | -0.354 |
| 6 | 64 | 9 | 9 | 10.7 | -1.250 |
| 7 | 128 | 18 | 18 | 18.3 | -0.177 |
| 8 | 256 | 30 | 30 | 32.0 | -1.000 |
| 9 | 512 | 56 | 56 | 56.9 | -0.354 |
| 10 | 1024 | 99 | 99 | 102.4 | -1.062 |
| 11 | 2048 | 186 | 186 | 186.2 | -0.044 |
| 12 | 4096 | 335 | 335 | 341.3 | -1.188 |

## Arm B: elliptic curves

- 64728 non-singular curves y² = x³ + ax + b over F_p, 5 ≤ p ≤ 97, points counted by brute force. The largest |a_p|/(2√p) found is 0.9948; it never exceeds 1.
- For the 328 curves with p ≤ 13 the number of points over the field with p² elements, counted by brute force in that field, equals p² + 1 − (a_p² − 2p) in every case.

## Predictions (theorems)

| | Expected | Result | |
|---|---|---|---|
| P1 | gaps equal Gauss's formula, every p and degree | 25 of 25 | held |
| P2 | \|a_p\| ≤ 2√p for every curve | 64728 of 64728 | held |
| P3 | count over p² elements as predicted by the two zeros | 328 of 328 | held |

## Reading

- **Here the closed form exists.** The number of gaps of degree n is (1/n)·Σ μ(d)·p^(n/d) over the divisors d of n. For degree 12 over F₂: (4096 − 64 − 16 + 4)/12 = 335, and the table has 335 gaps. No error term, no approximation.
- **The formula is the sieve's bookkeeping again.** The Möbius function appears a third time (KS-84: best coefficients; KS-85: the Farey sum; here: the exact count).
- **The correction is of square-root size and does not oscillate freely.** The last column stays between −1.4 and 0; it takes only the few values that the divisors of n allow. For the integers the corresponding term is a sum over infinitely many zeros and wanders; here there are no zeros, only the divisors of n.
- **With zeros, still exact.** An elliptic curve has two zeros. Hasse's bound says both lie at distance exactly √p, and then the number of points over every larger field is a closed formula in them; the check over p² elements is that formula at work.
- **What the owner asked for (a closed form from which primality could be read by a difference) is available in this setting for the count, and for the same reason it is not available for the integers:** here the zeros are finitely many and known; there they are infinitely many.

## Post-hoc observations

- **The formula counts; it does not point.** Even here the closed form gives how many gaps there are of each degree, not which polynomials they are. To decide one polynomial one still divides (or uses the polynomial analogue of the binomial test, which is how fast irreducibility tests work). The difference trick of the owner's original plan (count up to N minus count up to N − 1) has no analogue, because polynomials of one degree are not ordered one by one in a way the formula sees.
- **Size is what is missing (interpretation, as the protocol said).** A polynomial has a degree, a whole number. There is no continuous grid to stretch or disturb, so KS-79, KS-80 and KS-82 cannot be posed. In the integers the multiplicative structure has to live with a continuous size; KS-84 measured that coexistence directly. Here it is absent, and the problem is solved.

## What this does not show

- Known theorems at small size. That the solved case differs from the integers by the absence of a continuous size is a common way of describing the difficulty, not an explanation of how to overcome it.
- Nothing about the integers' zeros or why their form is positive.

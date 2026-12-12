# KS-43 results, 2026-12-13

The protocol `../ks43-protocol-2026-12-13.md` was committed before the run. It took one run of 63 s.

## Verdict: H1 supported

| | Required | Result | |
|---|---|---|---|
| G1 | exact ranks 4, 4, 6 | 4, 4, 6 | passed |
| G2 | synthetic d(10⁵) < every Cramér seed | 0.0009 against a Cramér minimum of 0.222 | passed |
| P1 | real d(10⁵) < every Cramér seed | **0.058** against Cramér 0.222 / 0.289 / 0.367 (min / median / max) | held |
| P2 | real d(10⁶) < every Cramér seed | **0.042** against 0.075 / 0.151 / 0.245 | held |

d is the mean sin² of the principal angles between the 26-dimensional subspace at X and at 10⁸.

## Reading

- **Real primes.** The top 26 directions move very little from 10⁵ to 10⁸. The distance shrinks steadily: 0.058, 0.042, 0.035.
- **Cramér primes.** Their subspace moves 4–6 times more at 10⁵.
- **The synthetic arm** (13 zeros alone) moves almost not at all, 0.001.
- **The gap between real and synthetic** (0.058 against 0.001) is the part that is not the 13 zeros. Its likely sources are leakage from zeros above the band and the step terms of ψ. This attribution is post-hoc.

## What it does and does not show

- **It shows:** the measurable signature of a fixed layer is present in the real data and absent from random primes of the same density. The amended instrument separates the two arms with p < 0.05 by rank at both X. KS-42's rank count could not do this.
- **It does not show** anything beyond the explicit formula. A fixed set of zeros is exactly what the formula predicts. This is a check that "a fixed layer behind the counts" has a measurable face on our data, not evidence for what that layer is.

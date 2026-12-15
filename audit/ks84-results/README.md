# KS-84 results, 2026-12-15

Protocol: `../ks84-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum84_nyman.py`. One run. Integral over |t| ≤ 1000, step 0.05.

**Outcome: three gates passed and all four predictions held. The best coefficients are the sieve's: they follow the Möbius function (correlation 0.89 at N = 100). The distance falls as a constant over log N, and the constant measured, 0.045, is the one I quoted from memory (2 + γ − log 4π = 0.0462) to within 3 %.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | zero coefficients give (2/π)·arctan(2000) = 0.99968 | 0.99968 | passed |
| G2 | the distance does not increase with N | monotone | passed |
| G3 | numerator equal to 1 at the first zero | 1 to 10⁻¹⁵ | passed |

## Measurements

| N | d_N² | d_N²·log N | share of the error at \|t\| < 50 |
|---|---|---|---|
| 10 | 0.02293 | 0.0528 | 66 % |
| 20 | 0.01589 | 0.0476 | 64 % |
| 50 | 0.01140 | 0.0446 | 61 % |
| 100 | 0.00979 | 0.0451 | 62 % |
| 200 | 0.00856 | 0.0454 | 63 % |

Best coefficients at N = 20 beside the Möbius function:

| k | μ(k) | best c_k |
|---|---|---|
| 1 | +1 | +0.954 |
| 2 | -1 | -0.927 |
| 3 | -1 | -0.911 |
| 4 | +0 | -0.130 |
| 5 | -1 | -0.767 |
| 6 | +1 | +0.554 |
| 7 | -1 | -0.629 |
| 8 | +0 | -0.019 |
| 9 | +0 | -0.025 |
| 10 | +1 | +0.380 |
| 11 | -1 | -0.415 |
| 12 | +0 | +0.041 |
| 13 | -1 | -0.410 |
| 14 | +1 | +0.351 |
| 15 | +1 | +0.299 |
| 16 | +0 | -0.013 |
| 17 | -1 | -0.297 |
| 18 | +0 | +0.040 |
| 19 | -1 | -0.331 |
| 20 | +0 | +0.252 |

At N = 100: correlation of the coefficients with μ(k) 0.886; mean |c_k| 0.409 over squarefree k and 0.072 where a prime repeats.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | d_N²·log N at N = 100 between 0.03 and 0.15 | 0.0451 | held |
| P2 | correlation with μ(k) at least 0.8 | 0.886 | held |
| P3 | repeated-prime coefficients below 0.3 of squarefree ones | ratio 0.18 | held |
| P4 | d_200² more than half of d_20² | 0.54 of it | held |

## Reading

- **The criterion that names the relation is answered by the sieve.** To cancel "distance from the grid" by stretched copies of itself, the best weights are +1 for a product of an even number of distinct primes, −1 for an odd number, and almost nothing where a prime repeats, damped as k approaches N. That is inclusion and exclusion over the multiplication table. Nothing in the least-squares problem was told about primes.
- **The approach is logarithmically slow.** Going from 20 stretches to 200 removes less than half of the remaining error. The product d_N²·log N is flat from N = 50 on (0.0446, 0.0451, 0.0454).
- **The zeros are where the family cannot reach.** At a zero the error's numerator is exactly 1 for any coefficients. About 62 % of the whole error sits below |t| = 50, where the first ten zeros are.
- **In the owner's terms:** the hypothesis is the statement that stretching (multiplication) and distance-from-the-grid (addition) can undo each other completely. What is measured here is that they undo each other at the rate 1/log N and no faster at these sizes, and that the way they do it is the sieve.

## Post-hoc observations

- **The constant.** I wrote 2 + γ − log 4π ≈ 0.046 in the protocol as something remembered, and predicted only the order of magnitude. The measured 0.0454 at N = 200 is 2 % below 0.0462. The cut at |t| = 1000 makes the measured value slightly too small, so the agreement may be closer still. I did not expect to see the constant at N = 200.
- **The coefficients are not exactly Möbius.** At N = 20, c₆ = 0.55 and c₁₀ = 0.38 where μ = 1, and the squarefree coefficients shrink steadily with k. The damping is part of the answer, not noise.

## What this does not show

- N ≤ 200 and |t| ≤ 1000. That d_N² continues as 0.046/log N is the known conjecture, not something this run establishes.
- The criterion, the transform and the constant are from memory; prior art was not searched. The agreement with the remembered constant is some evidence the setup is right, not a proof.
- A distance that falls like 1/log N at small N says nothing about whether it reaches zero. This cannot support or weaken the hypothesis.

# KS-62 results, 2026-12-13

The protocol `../ks62-protocol-2026-12-13.md` was committed before the run (b81dd4f). One run of a few minutes. ζ(s, a) = Σ_{n ≥ 0} (n + a)^{−s}; box −1.5 ≤ Re s ≤ 2.5, 1 ≤ Im s ≤ 60; fourteen values of a.

| | Required | Result | |
|---|---|---|---|
| G1 | a = 1: 13 zeros, all on the line | 13 of 13 | passed |
| G2 | a = ½: the same 13, plus six on Re s = 0 at heights 2πk/log 2 | 13 and 6, nothing else | passed |
| G3 | located zeros = argument-principle count, every a | equal for all fourteen, without refinement | passed |
| P1 | for a ≠ ½, 1 no zero within 10⁻⁸ of the line | none, in twelve values | held |
| P2 | first zero at a = 0.999 within 20% of first order; ratio of displacements at 0.99 and 0.999 in [8, 12] | −0.00098365 against −0.00098358 (0.006%); ratio 10.006 | held |
| P3 | D falls along 0.9, 0.95, 0.99, 0.999, and D(0.999) < 0.05 | 0.285, 0.181, 0.0356, 0.0036 | held |
| P4 | D at 1/3, 2/3, 0.75 at least half the smaller neighbour | 0.239, 0.285, 0.320 against 0.127, 0.146, 0.146 | held |

D(a) is the mean of |Re s − ½| over the zeros in the box.

| a | zeros in the box | on the line | D(a) | largest Re s |
|---|---|---|---|---|
| 0.3 | 24 | 0 | 0.265 | 0.638 |
| 1/3 | 23 | 0 | 0.239 | 0.612 |
| 0.4 | 21 | 0 | 0.255 | 0.674 |
| **0.5** | 19 | 13 | 0.158 | 0.500 |
| 0.6 | 17 | 0 | 0.305 | 0.892 |
| 2/3 | 16 | 0 | 0.285 | 0.851 |
| 1/√2 | 16 | 0 | 0.293 | 0.901 |
| 0.75 | 15 | 0 | 0.320 | 0.939 |
| 0.8 | 15 | 0 | 0.325 | 1.114 |
| 0.9 | 14 | 0 | 0.285 | 1.089 |
| 0.95 | 14 | 0 | 0.181 | 0.878 |
| 0.99 | 13 | 0 | 0.0356 | 0.584 |
| 0.999 | 13 | 0 | 0.0036 | 0.508 |
| **1** | 13 | 13 | 0 | 0.500 |

## Reading

- **In this family the integers are an isolated point, and the approach is smooth.** At a = 1 every zero is on the line. At a = 0.999 none is, and the first zero has moved by 0.00098, which the first-order formula gives to five figures. Ten times further from 1 it has moved ten times as far.
- **Nothing in the approach announces the line.** D(a) falls to zero linearly in 1 − a over the last two decades. The zeros of ζ are the limit of the zeros of ζ(s, a), each of them reached with non-zero speed; the line is where they happen to be at a = 1, not a place they settle towards.
- **a = ½ is the only other value with zeros on the line, and it is the odd numbers.** Its 13 zeros on the line are those of ζ; the other six are on Re s = 0, from the factor 2^s − 1.
- **Rational starts are not special.** 1/3, 2/3 and 3/4 have no zero on the line and no smaller D than their neighbours.

## Post-hoc (not preregistered)

- **Zeros right of Re s = 1 at low height.** At a = 0.8 and a = 0.9 the box holds a zero with real part 1.11 and 1.09. Davenport and Heilbronn's zeros in Re s > 1 are thus visible below height 60 here, whereas KS-60 found none below 200 in its family.
- **The number of zeros in the box changes with a**, from 24 at a = 0.3 to 13 at a = 1. The box does not hold the same zeros throughout; D is a mean over what is in the box at each a.
- **P4 had no derivation and tested little.** Its threshold was loose; the three rational values sit within the range of their neighbours.

## Limits

- One box, heights up to 60. Zeros with Re s < −1.5 are not counted.
- "On the line" means within 10⁻⁸.
- The first-order formula was checked on one zero.

## KS-61 and KS-62 side by side

Both move one real parameter through an arithmetic value. In KS-61 the series keeps a functional equation for every real c, and the zeros leave the line in pairs and return at c = 1, 2, 3, 4, 7. In KS-62 the functional equation is lost as soon as a ≠ 1, and every zero leaves at once. In both, the values where all zeros are on the line are the values where the series is an Euler product (up to a scale, and up to a finite factor at one prime).

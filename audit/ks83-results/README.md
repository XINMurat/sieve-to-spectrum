# KS-83 results, 2026-12-15

Protocol: `../ks83-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum83_robin.py`. One run.

**Outcome: both gates passed and all five predictions held (P1 at 0.598 against an upper limit of 0.6). The three scales agree at the composite end and part in the middle: seven of the ten most abundant numbers between 1000 and 2000 are among KS-80's ten most robust, one is among KS-81's ten lowest.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | σ equals a direct divisor sum up to 2000 | equal | passed |
| G2 | Robin's ratio below 1 from 5041 to 10⁵ | largest 0.9858 | passed |

## Measurements

| | value |
|---|---|
| rank correlation, abundancy with KS-80's robustness | 0.598 |
| rank correlation, abundancy with KS-81's b(n) | -0.651 |
| median abundancy, all composites up to 2000 | 1.664 |
| median abundancy, twice a prime | 1.503 |

The ten most abundant numbers between 1000 and 2000:

| n | σ(n)/n | among KS-80's ten most robust | among KS-81's ten lowest b |
|---|---|---|---|
| 1680 | 3.543 | yes | no |
| 1260 | 3.467 | yes | no |
| 1440 | 3.413 | yes | no |
| 1800 | 3.358 | yes | no |
| 1080 | 3.333 | yes | no |
| 1980 | 3.309 | yes | no |
| 1320 | 3.273 | no | no |
| 1560 | 3.231 | no | no |
| 1200 | 3.203 | no | no |
| 1008 | 3.198 | yes | yes |

Robin's ratio R(n) = σ(n)/(e^γ·n·log log n), the ten largest from 5041 to 10⁵ (at n = 5040 itself R = 1.0056, the last value above 1):

| n | R(n) | divisible by 2520 |
|---|---|---|
| 10080 | 0.9858 | yes |
| 55440 | 0.9833 | yes |
| 27720 | 0.9784 | yes |
| 7560 | 0.9769 | yes |
| 15120 | 0.9761 | yes |
| 65520 | 0.9645 | yes |
| 30240 | 0.9623 | yes |
| 20160 | 0.9622 | yes |
| 25200 | 0.9615 | yes |
| 83160 | 0.9613 | yes |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | correlation with robustness between 0.1 and 0.6 | 0.598 | held (at the upper limit) |
| P2 | correlation with b(n) between −0.9 and −0.5 | -0.651 | held |
| P3 | at least five of the ten most abundant among KS-80's ten most robust | 7 | held |
| P4 | at most three among KS-81's ten lowest b | 1 | held |
| P5 | the five largest R above 5040 all divisible by 2520 | all five | held |

## Reading

- **The numbers that press hardest against Robin's bound are the ones whose rectangles sit most firmly.** Seven of ten coincide between 1000 and 2000. KS-80's scale, found by disturbing a grid, ends at the same numbers as a classical quantity whose bound is equivalent to the hypothesis.
- **In the middle the scales part.** Twice a prime has abundancy 1.50, close to the median of all composites (1.66), yet is the least robust composite in KS-80. Abundancy counts how much divisor there is; robustness asks how square the best rectangle is.
- **The binomial scale has a different extreme.** Only one of its ten lowest (1008) is among the ten most abundant. Its extremes are set by digits (KS-81), which abundancy does not see.
- **Robin's bound is approached, not crossed, by multiples of 2520** in this range, with the ratio falling slowly below 1.

## Post-hoc observations

- **P1 held by 0.002.** The honest summary is a correlation of 0.6, not "between 0.1 and 0.6".
- **Three correlations of about 0.6 to 0.7 in absolute value** now link the three scales pairwise (0.60 here, −0.65 here, −0.69 in KS-81). That pattern is what a single common cause plus three separate mechanisms would give; whether the common cause is simply "the number of small prime factors" was not tested.

## What this does not show

- The scales were compared below 2000; Robin's criterion speaks above 5040. That robustness extended beyond 5040 still follows abundancy at the extreme is likely but not measured.
- Robin's criterion is quoted from memory.
- Agreement of orderings at one end. Nothing about why the bound holds.

# KS-63 results, 2026-12-13

The protocol `../ks63-protocol-2026-12-13.md` and the code were committed before the run (509b1a2). One run, well over the 40 min estimated. F_c(s) = Σ′ (x² + c·y²)^{−s}, window 1 ≤ Im s ≤ 40, fifty values of c: the five quiet values of KS-61 and offsets 0.001, 0.003, 0.01, 0.03, 0.1 on each side.

| | Required | Result | |
|---|---|---|---|
| G1 | c = 1, 2, 3, 4, 7: the counts of KS-61, none off the line | 20, 25, 28, 29, 33; none | passed |
| G2 | integer counts for all fifty | largest deviation below 0.001 | passed |
| P1 | quiet at 0.001 on all nine sides | seven quiet; 3.001 and 4.001 loud | **refuted** |
| P2 | loud at c = 4.01 | one pair off the line, located | held |
| P3 | quiet at 1.01, 1.99, 2.01 | 1.01 and 2.01 quiet; 1.99 loud (two pairs) | **refuted** |
| P4 | first loud offset at 3 and 4 no larger than at 1 and 2 | 0.001 to 0.01 against 0.01 to 0.03 | held, with a tie at 0.01 |
| P5 | at 0.1, off-line zeros on at least six of nine sides | on all nine | held |

Zeros off the line at each offset (0 = quiet). Every loud row has at least one off-line zero located by a root search; no row is unresolved, and no close pair on the line was missed by the grid.

| side | 0.001 | 0.003 | 0.01 | 0.03 | 0.1 | first loud offset |
|---|---|---|---|---|---|---|
| above 1 | 0 | 0 | 0 | 2 | 8 | 0.03 |
| below 2 | 0 | 0 | 4 | 4 | 6 | 0.01 |
| above 2 | 0 | 0 | 0 | 2 | 6 | 0.03 |
| below 3 | 0 | 2 | 6 | 8 | 10 | 0.003 |
| above 3 | 4 | 6 | 6 | 6 | 6 | 0.001 |
| below 4 | 0 | 0 | 2 | 4 | 6 | 0.01 |
| above 4 | 2 | 2 | 2 | 4 | 8 | 0.001 |
| below 7 | 0 | 0 | 0 | 2 | 2 | 0.03 |
| above 7 | 0 | 0 | 0 | 2 | 6 | 0.03 |

## Reading

- **On seven of nine sides the quiet set is an interval in this window.** Its half-width lies between 0.001 and 0.03: at least 0.01 above 1, above 2 and on both sides of 7; between 0.003 and 0.01 below 2 and below 4; between 0.001 and 0.003 below 3.
- **Above 3 and above 4 the run did not find an interval.** At c = 3.001 two pairs are already off the line, and at c = 4.001 one. P1 is refuted. Whether there is an interval narrower than 0.001 on those sides is not resolved by the offsets fixed in advance.
- **The pair at c = 4 is the one expected.** The zero located at 4.001 is at height 16.36, next to the close pair of c = 4 noted after KS-61. The estimate of 0.003 for the edge was too large.
- **The closest pair on the line orders the widths only roughly.** 3 and 4, with close pairs (gaps 0.035 and 0.05), are the narrow ones, and P4 held. But below 2 a pair has left by 0.01 although the smallest gap at c = 2 is 0.35, and P3 failed there: a pair of zeros 0.35 apart at c = 2 meets within 0.01 of c. The gap at the arithmetic value is not enough; how fast the zeros move with c matters as much.

## Post-hoc (not preregistered)

- **Where the pairs leave, by extrapolation.** For a pair that has just left, (Re s − ½)² is close to linear in c. From the two smallest offsets: above 4 the pair at height 16.36 leaves at about c = 4.0007; above 3 the pair at 20.42 at about 3.0003 and the pair at 37.56 at about 3.0001; below 3 the pair at 33.95 at about 2.9975. Two points each, so these are estimates with no error bar.
- **Above 3 the estimate is within 0.0001 of the integer.** The run cannot tell a very short interval from a pair that leaves exactly at c = 3, that is from a double zero of F₃ on the line. The stored zeros of c = 3 have a pair 0.035 apart near 37.55, so they are distinct at c = 3 in this run; the extrapolation and that gap are in mild tension, and a finer run near 3 would settle it.
- **The count off the line is not monotone in the offset** above 3 (4, 6, 6, 6, 6) but never falls in this run; KS-61 showed pairs returning at larger distances.

## Limits

- One window, heights up to 40. "Interval" means in this window. With more height closer pairs are expected, and the intervals can only shrink.
- Offsets are a fixed list; each edge is known only between two neighbours of the list.
- The lower side of 1 was not run; it mirrors the upper side by F_c = c^{−s}·F_{1/c}.

## Added on 2026-12-13 (later): prior art for the quiet intervals

A literature search was made after KS-61 and KS-63 were written. Two sources, read as HTML text extracted by a tool (the second truncated; about two thirds of it known only in summary):

- **R. C. McPhedran, arXiv:1601.01724 (2016).** Same sum, parameter λ² in place of c. Zeros leave the line in pairs through a point where the first derivative vanishes (his Theorem 1). The transition above 4 lies between 4.0007109410 and 4.0007109411, at a height between 16.342539 and 16.384603; the same pair returns to the line near 6.343472. The single-product values 1, 2, 3, 4, 7 are listed.
- **L. Bétermin, L. Šamaj, I. Travěnec, arXiv:2110.09368 (2021).** Same family (their Δ² is our c, with a factor ½), heights below 21. "Edge" zeros where two zeros on the line merge, a square-root law beside them, and a figure with dashed lines at 1, 2, 3, 4, 7 "with no off-critical zeros".

What follows for this repository:

- **The mechanism of KS-63 (pairs through a double zero) and the list of quiet values of KS-61 are known.** They are reproductions.
- **The post-hoc extrapolation of KS-63 above 4 (about 4.0007, height 16.36) agrees with McPhedran's value.** It is an independent check of the instrument, not a finding.
- **The linearity of (Re s − ½)² in c used for that extrapolation is the square-root law of the second source.**
- **Not found in either, as far as read:** the widths of the quiet intervals on the two sides of the five values (the nine-sided table of KS-63), the near-coincidence above 3 (departures estimated at 3.0001 and 3.0003), and the zero with Re s > 1 for 4.60 ≤ c ≤ 4.94 noted in KS-61. "Not found" in a partial reading is weak; these are not claimed as new.
- Not searched: the further references the two papers cite (Borwein et al. 2013, *Lattice Sums Then and Now*; Bogomolny–Leboeuf 1994; Ki 2006; Lagarias–Suzuki 2006).

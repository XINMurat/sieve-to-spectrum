# KS-72 results, 2026-12-14

Protocol: `../ks72-protocol-2026-12-14.md` (committed before the code, c6ac744). Code: `code/tohum72_olcek.py` (21e84ca). One run.

**Outcome: all three gates passed. The calibration prediction and three of the four test predictions failed. As registered, q does not put the curves on one line better than r does.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | N = 2000 in KS-70's far band gives 0.1516 | 0.1516 | passed |
| G2 | false zeros show a gain in no q band | none | passed |
| G3 | at least three counted bands for each variable | 4 and 4 | passed |

## Measurements

Fraction removed ± shuffle spread (candidates). Heights of the last zero used: 470.8, 811.2, 1419.4, 2515.3.

**Against q = 2πn/(T·ln n)**

| q | N = 250 | N = 500 | N = 1000 | N = 2000 |
|---|---|---|---|---|
| 0.25–0.5 | — | 0.802 ± 0.093 (59) | 0.769 ± 0.065 (112) | 0.943 ± 0.030 (216) |
| 0.5–1 | 0.822 ± 0.095 (69) | 0.799 ± 0.053 (130) | 0.789 ± 0.032 (248) | 0.812 ± 0.018 (474) |
| 1–2 | 0.237 ± 0.046 (156) | 0.548 ± 0.026 (289) | 0.525 ± 0.013 (544) | 0.479 ± 0.007 (1031) |
| 2–4 | 0.260 ± 0.021 (341) | 0.203 ± 0.013 (631) | 0.199 ± 0.007 (1178) | 0.178 ± 0.003 (2225) |
| 4–8 | 0.120 ± 0.009 (747) | 0.073 ± 0.006 (1368) | 0.067 ± 0.004 (2544) | 0.104 ± 0.007 (1215) |

**Against r = T/(πn)**

| r | N = 250 | N = 500 | N = 1000 | N = 2000 |
|---|---|---|---|---|
| 0.5–1 | 0.693 ± 0.136 (38) | 0.859 ± 0.097 (68) | 0.903 ± 0.067 (120) | 0.782 ± 0.039 (213) |
| 0.25–0.5 | 0.377 ± 0.081 (80) | 0.729 ± 0.054 (138) | 0.735 ± 0.033 (241) | 0.855 ± 0.018 (427) |
| 0.125–0.25 | 0.394 ± 0.051 (159) | 0.336 ± 0.029 (276) | 0.504 ± 0.016 (482) | 0.488 ± 0.010 (854) |
| 0.0625–0.125 | 0.273 ± 0.027 (320) | 0.169 ± 0.014 (551) | 0.214 ± 0.008 (964) | 0.223 ± 0.005 (1708) |
| 0.03125–0.0625 | 0.124 ± 0.013 (640) | 0.101 ± 0.006 (1101) | 0.087 ± 0.004 (1927) | 0.120 ± 0.005 (1918) |

**Spread between curves** (curves with at least 150 candidates; bands with at least two such curves)

| q band | curves | spread |
|---|---|---|
| 0.5–1 | 1000, 2000 | 0.023 |
| 1–2 | 250, 500, 1000, 2000 | 0.311 |
| 2–4 | 250, 500, 1000, 2000 | 0.081 |
| 4–8 | 250, 500, 1000, 2000 | 0.053 |

| r band | curves | spread |
|---|---|---|
| 0.25–0.5 | 1000, 2000 | 0.120 |
| 0.125–0.25 | 250, 500, 1000, 2000 | 0.167 |
| 0.0625–0.125 | 250, 500, 1000, 2000 | 0.105 |
| 0.03125–0.0625 | 250, 500, 1000, 2000 | 0.037 |

Mean spread: q 0.117, r 0.107.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| K1 (calibration) | N = 2000 first exceeds 0.5 in band q 1–2 | 0.479 there; it exceeds 0.5 in q 0.5–1 | **failed** (by 0.02) |
| P1 | mean spread under q smaller than under r | 0.117 against 0.107 | **refuted** |
| P2 | under q, spread at most 0.08 in every counted band | largest 0.311 | **refuted** (I gave it 40 %) |
| P3 | under r, mean spread at least 0.08 | 0.107 | held |
| P4 | under r, more zeros gives a fraction at least as high, in every band | not so (for example r 0.125–0.25: 0.394, 0.336, 0.504, 0.488) | **refuted** |

## Reading

- **The consequence I drew from KS-71 was not found.** If what is read is the number's own term through its neighbours, I expected the number of primes sharing the blur to be the variable. As registered it is no better than r: both leave the curves about 0.11 apart on average.
- **P3 held: the curves really are apart under r.** KS-70's difference between 1000 and 2000 zeros was not a feature of one band.
- **Neither variable is a law at this precision.** That is the result. The sentence "the zeros needed grow like n/ln n" is not supported by this run, and neither is "like n".

## Post-hoc observations (not findings; nothing here rescues P1)

- **One curve carries most of the spread under q.** In band q 1–2 the 250-zero curve reads 0.237 on 156 candidates while the other three read 0.548, 0.525, 0.479. Without the 250-zero curve the spreads under q are 0.023, 0.069, 0.024, 0.037 and under r 0.120, 0.167, 0.055, 0.033. Dropping a curve after seeing it is exactly what a protocol exists to prevent; this is recorded as a reason for a new protocol, not as a result.
- **The 250-zero curve is not monotone** (0.237 at q 1–2, 0.260 at q 2–4), which no resolution law would give. Its bands are the smallest and its n the lowest (a few hundred to a few thousand); whether the truncated formula is simply rough with so few zeros was not examined.
- **Bands cut by the edge of the data.** The range stops at n = 20 000, so for N = 2000 the band q 4–8 holds only its lower part (q up to about 5), which reads higher (0.104) than the full bands of the other curves (0.067, 0.073). A band a factor of 2 wide on a steep curve compares different mixtures when one curve is cut. The design did not guard against this.
- **The top is not flat at 0.8 for 2000 zeros.** Band q 0.25–0.5 reads 0.943 on 216 candidates; KS-70's coarser bands had hidden it.

## What a clean test would need

- Curves of at least 500 zeros, bands that no curve leaves partly empty, narrower bands, and candidates this run did not use: n above 20 000, which needs more zeros to reach the same q. That is a new protocol with a larger zero computation, not a rereading of this one.

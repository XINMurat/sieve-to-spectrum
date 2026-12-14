# KS-68 results, 2026-12-14

Protocol: `../ks68-protocol-2026-12-14.md` (committed before the code, 6ea2b56). Code: `code/tohum68_nitelik_net.py` (d81f599). One run on the registered range; one rerun on a third range, which the protocol requires when P1 or P2 fails; one post-hoc diagnostic.

**Outcome: all gates passed. P2 failed as registered: the cubic attributes "show a gain". The diagnostic finds the gain is made by the shuffle, not by the primes. P2 stays recorded as failed; the reading below is post-hoc.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | sieve agrees with trial division on 2000 numbers; count 1 143 275 | agrees; 1,143,275 | passed (the value of π(5·10⁷) written from memory was right) |
| G2 | planted control shows a gain, net between 0.004 and 0.010 | +0.00638 | passed |
| G3 | R30 over B0 shows a gain | +0.90682 | passed |
| G4 | a shuffled F2 scored as an attribute shows no gain | +0.00022 | passed |

## Measurements

Bits per prime on the test blocks. Registered range 3·10⁷ to 5·10⁷ (1,143,275 primes); rerun 5·10⁷ to 7·10⁷ (1,116,930 primes, same code).

| step | raw gain | 100 shuffles (mean ± sd) | net gain | shows a gain | net, rerun | shows, rerun |
|---|---|---|---|---|---|---|
| R30 over B0 | +0.90639 | -0.00043 ± 0.00006 | +0.90682 | yes | +0.90590 | yes |
| R210 over R30 | +0.24616 | -0.03346 ± 0.00026 | +0.27963 | yes | +0.27906 | yes |
| L over R210 | -0.03108 | -0.03144 ± 0.00024 | +0.00036 | no | -0.00020 | no |
| PG over R210 | -0.05563 | -0.11850 ± 0.00046 | +0.06287 | yes | +0.06351 | yes |
| F2 over R210 | -0.06628 | -0.06645 ± 0.00032 | +0.00017 | no | -0.00010 | no |
| F3 over R210 | -0.06691 | -0.06653 ± 0.00031 | -0.00038 | no | +0.00049 | no |
| F2+F3 over R210 | -0.77956 | -0.77989 ± 0.00081 | +0.00033 | no | +0.00122 | no |
| C2 over R210 | -0.00214 | -0.00909 ± 0.00013 | +0.00695 | yes | +0.00702 | yes |
| C3 over R210 | -0.00218 | -0.00909 ± 0.00013 | +0.00690 | yes | +0.00700 | yes |
| C2+C3 over R210 | -0.00666 | -0.01798 ± 0.00019 | +0.01131 | yes | +0.01155 | yes |
| planted over R210 | +0.00182 | -0.00456 ± 0.00010 | +0.00638 | yes | +0.00676 | yes |
| false alarm (shuffled F2) over R210 | -0.06633 | -0.06655 ± 0.00031 | +0.00022 | no | -0.00003 | no |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| K1 (calibration) | R30 net at least 0.8 | 0.907 | held |
| K2 (calibration) | R210 over R30 net at least 0.2 | 0.280 | held |
| K3 (calibration) | PG net at least 0.03 | 0.063 | held |
| P1 | no Fermat step shows a gain | none does, in either range | held |
| P2 | no cubic step shows a gain | all three do, in both ranges | **failed as registered** |
| P3 | L net below 0.005 | +0.00036 | held |
| P4 | largest non-periodic net below a hundredth of the table's (0.0119) | 0.0113 (C2 + C3) | held as computed, by a margin the artifact below nearly closed |

## The failure of P2 (post-hoc)

- **What the protocol asked for.** A rerun on a third range, and a search for a leak. The rerun repeats the gain to the third decimal (0.0070, 0.0070, 0.0116), which rules out chance and says nothing about its cause.
- **The leak.** C2 and C3 are 0 whenever p is not 1 mod 3, and p mod 3 is inside the base R210. Shuffling across all primes breaks that tie. The shuffled attribute splits each of the 48 cells in three; the real one splits 24 of them in two and leaves 24 alone. Extra cells cost bits on held-out data, so the real attribute pays about a quarter of what its shuffles pay, and the difference appears as a net gain. Predicted from the cell count: 0.0091 × 24/96 = 0.0023 bits of cost for the real attribute; observed raw gain -0.00214.
- **The diagnostic** (`code/tohum68_tanilama.py`, written after the run): the same steps on the registered range, the attribute shuffled inside each R210 class, which keeps the tie.

| attribute | raw gain | 100 shuffles inside the class | largest shuffle | net gain |
|---|---|---|---|---|
| C2 | -0.00214 | -0.00227 ± 0.00007 | -0.00210 | +0.00013 |
| C3 | -0.00218 | -0.00228 ± 0.00007 | -0.00208 | +0.00009 |
| C2+C3 | -0.00666 | -0.00678 ± 0.00011 | -0.00653 | +0.00011 |
| F2 | -0.06628 | -0.06648 ± 0.00032 | -0.06566 | +0.00020 |
| planted | +0.00182 | -0.00459 ± 0.00010 | -0.00433 | +0.00641 |

- With the tie kept, the cubic attributes carry 0.00013, 0.00009 and 0.00011 bits net: below the registered floor of 0.0005 and inside the spread of their shuffles. The planted bit is unchanged at 0.0064.
- **Status.** P2 failed under the registered instrument. The cause is a flaw of the instrument that the protocol named as the thing to look for (an attribute tied to the base). The diagnostic is post-hoc and was not preregistered; it supports "no gain from the cubic attributes" and does not establish it as a tested prediction.

## Reading

- The columns of the table remove about 1.19 of 4.40 bits of the next gap; the gap before p a further 0.063; the size of p inside the range nothing measurable.
- The Fermat quotients show no gain in two disjoint ranges (P1 held twice; with KS-67, three ranges, the first one not readable).
- The cubic attributes show no gain once the shuffle respects the base (post-hoc).
- For seed Y9: at this resolution, with these attributes, nothing that is not a column or a neighbouring gap moved the next prime. That is one tested prediction (P1) and one post-hoc diagnostic, on one target.

## Other post-hoc observations

- F2 + F3 in the rerun has a net of +0.00122 with a shuffle spread of 0.00087; it is not above all its shuffles and does not "show a gain".
- The instrument has now needed a correction twice (cell cost in KS-67, the shuffle here). A third protocol would register the within-class shuffle from the start.

## Correction, 2026-12-14, after KS-69

- The "further 0.063" bits for the gap before p in the Reading above was measured with the shuffle across all primes. KS-69, with the shuffle inside the base, measures 0.0016 bits for the same step on its own range. The gap before p is tied to the column in the same way as the cubic attributes. The earlier line is left as written.
- The 0.280 for R210 over R30 carries the same artifact; KS-69 gives 0.248.


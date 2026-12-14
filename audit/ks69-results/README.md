# KS-69 results, 2026-12-14

Protocol: `../ks69-protocol-2026-12-14.md` (committed before the code, 94e7c3c). Code: `code/tohum69_taban_ici.py` (df783b6). One run.

**Outcome: all five gates passed; both calibration predictions and all five test predictions held.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | sieve agrees with trial division on 2000 numbers | agrees (1,098,890 primes in the range) | passed |
| G2 | planted control shows a gain, net between 0.004 and 0.010 | +0.00653 | passed |
| G3 | tied planted control shows a gain, net between 0.0015 and 0.006 | +0.00320 | passed |
| G4 | tied empty control and false alarm show no gain | -0.00010 and -0.00040 | passed |
| G5 | R30 over B0 shows a gain | +0.90410 | passed |

## Measurements

Primes between 7·10⁷ and 9·10⁷; 549,890 train, 549,000 test; 51 gap classes. Bits per prime on the test blocks; every shuffle inside the base.

| step | raw gain | 100 shuffles (mean ± sd) | net gain | shows a gain |
|---|---|---|---|---|
| R30 over B0 | +0.90364 | -0.00046 ± 0.00005 | +0.90410 | yes |
| R210 over R30 | +0.24430 | -0.00385 ± 0.00011 | +0.24815 | yes |
| PG over R210 | -0.05820 | -0.05976 ± 0.00032 | +0.00156 | yes |
| F2 over R210 | -0.06890 | -0.06886 ± 0.00031 | -0.00004 | no |
| F3 over R210 | -0.06883 | -0.06888 ± 0.00030 | +0.00005 | no |
| F2+F3 over R210 | -0.79002 | -0.78953 ± 0.00090 | -0.00050 | no |
| C2 over R210 | -0.00242 | -0.00241 ± 0.00007 | -0.00002 | no |
| C3 over R210 | -0.00256 | -0.00241 ± 0.00007 | -0.00016 | no |
| C2+C3 over R210 | -0.00738 | -0.00712 ± 0.00012 | -0.00027 | no |
| planted over R210 | +0.00174 | -0.00479 ± 0.00009 | +0.00653 | yes |
| tied planted over R210 | +0.00079 | -0.00241 ± 0.00006 | +0.00320 | yes |
| tied empty over R210 | -0.00250 | -0.00240 ± 0.00007 | -0.00010 | no |
| false alarm (shuffled F2) over R210 | -0.06924 | -0.06884 ± 0.00033 | -0.00040 | no |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| K1 (calibration) | R30 net at least 0.8 | 0.904 | held |
| K2 (calibration) | R210 over R30 net at least 0.2 | 0.248 | held |
| P1 | no cubic step shows a gain | none; nets -0.00002, -0.00016, -0.00027 | held |
| P2 | no Fermat step shows a gain | none; nets -0.00004, +0.00005, -0.00050 | held |
| P3 | PG shows a gain | net +0.00156, above all 100 shuffles | held |
| P4 | PG net below 0.04 | 0.0016 | held, by far more than guessed |
| P5 | largest Fermat or cubic net below a thousandth of the table's (0.00115) | +0.00005 | held |

## Reading

- **The table.** The columns mod 30 and mod 210 remove 1.15 of 4.46 bits of the next gap.
- **The gap before p.** 0.0016 bits, about 5 times the spread of its shuffles: real, and forty times smaller than the 0.063 of KS-68. **The sentence in the KS-68 results page that the previous gap gives "a further 0.063" is wrong by that factor**; nearly all of it was what the column already says about which previous gaps are possible.
- **Attributes no column fixes.** The Fermat quotients to bases 2 and 3 and the cubic character of 2 and 3 give nothing above 0.0005 bits. The instrument could see 0.003 bits through the same structure (G3) and did not invent a gain where there was none (G4).
- **For seed Y9.** The claim "behaviour from place, never place from behaviour" now has a tested form: at this resolution, the place of the next prime is narrowed by the columns (1.15 bits), by the neighbouring gap (0.0016 bits), and by none of the four non-periodic attributes tried.

## Limits (as registered)

- One range, one resolution (16 bins for the quotients), one target. The null is "below 0.0005 bits", not "no information".
- Four attributes. Nothing here speaks for attributes not tried.
- P1 was informed by the KS-68 diagnostic; it was a prediction on new data, not a blind one.
- Third instrument on one question in one day, each born from the failure of the last (KS-67: cell cost; KS-68: shuffle across the base).

## Post-hoc observations

- R210 over R30 fell from 0.280 (KS-68, shuffle across all primes) to 0.248 here. The raw gains are the same (0.246 and 0.244); the shuffled mean moved from −0.033 to -0.004. KS-68's net for this step carried the same artifact, at a size that changed no verdict.
- F2 + F3 has a net of -0.00050: as far below zero as the floor is above it, with a shuffle spread of 0.00090. With 12 288 cells this step is the noisiest of the instrument.

## Figure

`paper/fig/sekil_ks69.py` → `sekil-ks69-tr.png`, drawn from the result files of KS-68 and KS-69 without recomputing anything: what removes the uncertainty of the next gap; the net gain of each attribute added to the column, with the spread of its shuffles and the floor; and the same steps under the two shuffles.


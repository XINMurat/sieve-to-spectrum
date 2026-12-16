# KS-91 results, 2026-12-16

Protocol: `../ks91-protocol-2026-12-16.md` (committed before the code). Code: `code/tohum91_duz.py`. One run.

**Outcome: both gates passed; P1, P2 and P3 held; P4 and P5 failed. With the primes smeared into their density, the form has the same 27 negative eigenvalues and the same smallest eigenvalue, −1.3644, at every band from 10 to 160, and a largest eigenvalue equal to log(band/2π) to the second decimal. The archimedean term is the smooth density of the zeros. Switching the primes on from below does not improve the form steadily: it gets worse until almost all primes are in, and the sum of the eigenvalues stays within 5 % throughout.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | all primes on: KS-55's value at band 40 | equal to 10⁻⁹ | passed |
| G2 | no primes on equals the smooth world | equal to 10⁻⁹ | passed |

## Arm A: the smooth world

| band | dimension | λ_min | λ_max | log(band/2π) | below −10⁻⁶ | above 10⁻⁶ | sum of eigenvalues |
|---|---|---|---|---|---|---|---|
| 10 | 45 | -1.36430 | 0.4917 | 0.4647 | 27 | 18 | -12.5 |
| 20 | 89 | -1.36434 | 1.1695 | 1.1579 | 27 | 62 | 26.0 |
| 40 | 177 | -1.36436 | 1.8566 | 1.8510 | 27 | 150 | 162.7 |
| 80 | 353 | -1.36437 | 2.5471 | 2.5441 | 27 | 326 | 557.4 |
| 160 | 705 | -1.36438 | 3.2390 | 3.2373 | 27 | 678 | 1589.8 |

Slope of λ_max against log(band), bands 20 to 160: 0.995.

## Arm B: the line's primes with step h, band 40

| h | λ_min | λ_max | λ_min minus arm A | λ_max minus arm A |
|---|---|---|---|---|
| 0.2 | -971.4759 | 978.6436 | -970.1116 | +976.7870 |
| 0.1 | -1.2637 | 1.9570 | +0.1007 | +0.1004 |
| 0.05 | -1.3142 | 1.9078 | +0.0502 | +0.0512 |
| 0.02 | -1.3443 | 1.8767 | +0.0200 | +0.0200 |
| 0.01 | -1.3544 | 1.8666 | +0.0100 | +0.0100 |

## Arm C: prime powers up to Y as atoms, the density beyond, band 40

| Y | λ_min | λ_max | below −10⁻⁶ | above 10⁻⁶ | sum of eigenvalues |
|---|---|---|---|---|---|
| 1 | -1.3644 | 1.857 | 27 | 150 | 162.7 |
| 10 | -1.8335 | 4.716 | 66 | 111 | 170.2 |
| 100 | -2.0064 | 8.753 | 60 | 88 | 165.7 |
| 1 000 | -2.0416 | 10.997 | 80 | 97 | 163.9 |
| 10 000 | -2.1264 | 12.646 | 59 | 72 | 165.0 |
| 100 000 | -1.7032 | 14.118 | 29 | 44 | 166.6 |
| 1 000 000 | -0.0000 | 14.772 | 0 | 19 | 167.2 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | smooth world: λ_min between −3 and −0.5 at bands 20 to 160 | −1.3644 at each | held |
| P2 | slope of λ_max against log(band) between 0.7 and 1.3 | 0.995 | held |
| P3 | 15 to 45 negative eigenvalues at bands 20 to 160 | 27 at each | held |
| P4 | line with h ≤ 0.05 within 0.05 of the smooth world | off by 0.0502 at h = 0.05 | **failed** |
| P5 | λ_min does not decrease as Y grows | decreases from −1.36 to −2.13 before returning | **failed** |

## Reading

- **The archimedean term is the zeros' smooth density.** Without the primes' atoms the form is positive on all but 27 directions, and its largest eigenvalue follows log(band/2π) (1.857 against 1.851 at band 40; 3.239 against 3.237 at band 160). That logarithm is the classical average density of the zeros at height equal to the band.
- **The negative part is a fixed, low-frequency block.** Twenty-seven directions, smallest eigenvalue −1.3644, the same to four decimals from band 10 to band 160. The protocol's count of low modes was 28.
- **The primes do not add or remove; they rearrange.** The sum of the eigenvalues is 162.7 with no primes and 167.2 with all of them, and between 163.9 and 170.2 on the way. With no primes it is spread over 150 positive eigenvalues none larger than 1.86, against 27 negative ones. With all primes it sits in 19 eigenvalues, the largest 14.8, and nothing is negative. The primes, by being atoms, gather a smooth density into separate zeros and cancel the negative block exactly.
- **The rearrangement is not gradual (P5).** With the prime powers up to 10, 100, 1000, 10⁴ as atoms the smallest eigenvalue is lower than with none (−1.83, −2.01, −2.04, −2.13), and there are more negative directions (59 to 80) than in the smooth world (27). At 10⁵ it is still −1.70 with 29 negative directions. Only the last decade, 10⁵ to 10⁶, which is the end of the window, brings it to zero. Partial knowledge of the primes is worse than none, as KS-77 found from another side; the form closes only when the primes fill the window.
- **The limit q → 1 of the line is the smooth world, with a constant shift.** At h = 0.1 and below the line's primes give the smooth world's spectrum moved up by h.

## Post-hoc observations

- **Why P4 failed: the shift is exactly h.** The differences are +0.1007, +0.0502, +0.0200, +0.0100 for both the smallest and the largest eigenvalue. A comb of step h and its density differ, at frequencies far below 2π/h, by one atom of mass h at the origin, which the form reads as h times the identity; KS-90 added the same kind of term (2h for a curve) by hand. My threshold of 0.05 at h = 0.05 ignored it. The statement that the line tends to the smooth world as h → 0 stands, with the rate now known; the prediction as written failed.
- **At h = 0.2 the pole-sized mismatch of KS-89 reappears** (−971, +979): 2π/h is inside the band.
- **In what sense the integers are not the limit of the solved case.** The line has no zeros at any q, and its limit is the smooth world, which has no zeros either: only a density. The integers' zeros come from the primes being atoms at places that are not a lattice. This sentence describes arms B and C; it explains nothing.
- **The sum of the eigenvalues grows faster than the dimension in arm A** (26, 163, 557, 1590 at bands 20 to 160), as a density growing like the logarithm would give. Not examined further.

## What this does not show

- The digamma form of the term was quoted from memory; the agreement of λ_max with log(band/2π) to two decimals supports it without being a derivation.
- One window; the number 27 depends on it.
- "Gather" and "rearrange" describe the spectra in arm C. No mechanism is shown, and nothing here bears on why the integers' form is non-negative.

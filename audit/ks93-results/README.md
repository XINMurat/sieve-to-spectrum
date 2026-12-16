# KS-93 results, 2026-12-16

Protocol: `../ks93-protocol-2026-12-16.md` with amendment 1 (both committed before the run they govern). Code: `code/tohum93_blok.py`. Two runs.

**Outcome. First run: gate G2 failed; no prediction was read. The failure was in the instrument (numerical integration across a jump), was diagnosed and repaired under a recorded amendment, and the first run is kept as `results-run1.json`. Second run: all three gates passed and all six predictions held. The negative block of the smooth world is the part of the archimedean multiplier that lies below zero: its depth is ψ(¼) − log π + 4 = −1.3722 and its size is the window times 6.126/π. "Partial knowledge is worse than none" is true of cutting and false of mixing; a soft edge between known and smeared primes removes most of the damage.**

## Gates

| | Expected | First run | Second run |
|---|---|---|---|
| G1 | all primes on reproduces KS-55; none on reproduces KS-91 | passed | passed |
| G2 | sharp cut at 10⁴ reproduces KS-91's −2.1264 | **failed** (−2.1140) | passed (−2.1264) |
| G3 | numerical integration of the full density agrees with the closed formula | passed (2e-15) | passed |

The arms that do not use a sharp cut (A, B, C and D with δ > 0) are identical in the two result files.

## Arm A: the smooth world against the window (band 40)

m(0) = -1.37218; ω₀ = 6.1259.

| L | λ_min | λ_min − m(0) | (λ_min − m(0))·L² | negative eigenvalues | ω₀·L/π |
|---|---|---|---|---|---|
| 4.000 | -1.29893 | 0.0733 | 1.17 | 8 | 7.8 |
| 6.000 | -1.33568 | 0.0365 | 1.31 | 12 | 11.7 |
| 8.000 | -1.35045 | 0.0217 | 1.39 | 15 | 15.6 |
| 10.000 | -1.35779 | 0.0144 | 1.44 | 19 | 19.5 |
| 12.000 | -1.36196 | 0.0102 | 1.47 | 23 | 23.4 |
| 13.816 | -1.36436 | 0.0078 | 1.49 | 27 | 26.9 |
| 18.000 | -1.36747 | 0.0047 | 1.53 | 35 | 35.1 |
| 24.000 | -1.36948 | 0.0027 | 1.55 | 47 | 46.8 |

## Arm B: the spectrum against the multiplier (L = log 10⁶)

Sorted eigenvalues against sorted values of m at the 177 mode frequencies: root-mean-square difference 0.0124, largest difference 0.052.

## Arm C: mixing (every prime power known with weight t)

| t | λ_min | (1 − t)·λ_min(0) | negative eigenvalues |
|---|---|---|---|
| 0 | -1.364361 | -1.364361 | 27 |
| 0.25 | -1.023268 | -1.023270 | 27 |
| 0.5 | -0.682177 | -0.682180 | 27 |
| 0.75 | -0.341087 | -0.341090 | 27 |
| 0.9 | -0.136434 | -0.136436 | 27 |
| 0.99 | -0.013643 | -0.013644 | 27 |
| 1 | -0.000000 | -0.000000 | 0 |

## Arm D: a soft edge centred at Y = 10⁴

| half-width δ | λ_min | mean \|frequency\| of the lowest eigenvector |
|---|---|---|
| 0 | -2.1264 | 16.9 |
| 0.25 | -1.8402 | 18.6 |
| 0.5 | -1.6177 | 31.2 |
| 1 | -1.5585 | 29.0 |
| 2 | -1.2768 | 29.0 |
| 4 | -0.6168 | 29.0 |

Nine sharp cuts spread over the interval of δ = 2: λ_min from -2.126 to -1.650, mean -1.802. The soft edge over the same interval: -1.277.

## Arm E: the other half (density up to Y, atoms beyond; recorded)

| Y | λ_min | mean \|frequency\| of the lowest eigenvector |
|---|---|---|
| 10 | -3.077 | 9.1 |
| 100 | -4.602 | 7.0 |
| 1000 | -3.683 | 21.2 |
| 10000 | -2.422 | 13.9 |

## Predictions (second run)

| | Expected | Result | |
|---|---|---|---|
| P1 | λ_min above m(0), the distance shrinking as L grows | 0.073 down to 0.0027 | held |
| P2 | negative count within 2 of ω₀·L/π | within 0.6 at every window | held |
| P3 | sorted spectrum within 0.05 (rms) of the multiplier | 0.0124 | held |
| P4 | mixing: λ_min(t) ≥ (1 − t)·λ_min(0) | equal to five figures | held |
| P5 | soft edge at δ = 2 above −1.5 | -1.277 | held |
| P6 | λ_min does not decrease as δ grows | −2.13, −1.84, −1.62, −1.56, −1.28, −0.62 | held |

## Reading

- **The block is the negative part of the archimedean multiplier.** Its depth is a constant of the term, the digamma function at ¼ with log π and the companion pole: −1.3722. The smooth world reaches it from above as the window grows (−1.299 at L = 4, −1.3695 at L = 24). Its size is the number of the window's modes with |frequency| below ω₀ = 6.126: eight windows from 4 to 24, counts 8 to 47, each within one of ω₀·L/π. The whole smooth spectrum is the multiplier sampled at the window's modes, to 0.012.
- **So what the primes must do at low frequency is fixed in advance.** Below |ω| ≈ 6.1 the smooth terms are negative by up to 1.37, and the true form is non-negative; the atoms of the primes supply the difference. Above it the smooth terms are positive, by log(|ω|/2π) at large |ω|, and the atoms take almost all of that away, leaving the zeros.
- **Mixing is never worse than none; cutting is.** Knowing every prime power with weight t gives exactly (1 − t) times the smooth world's smallest eigenvalue. Cutting at Y gives −2.13.
- **The damage of a cut sits at its edge.** Softening the edge at 10⁴ over a half-width of 2 in the logarithm brings the form from −2.13 to −1.28, above the smooth world's −1.36; over a half-width of 4, to −0.62. The same interval covered by nine sharp cuts averages −1.80. The lowest eigenvector of the sharp cut has mean frequency 17, far above the block's 6; it is a different direction from the smooth world's, made by the edge.
- **Small primes cannot be smeared.** With the density up to Y and atoms beyond, the form is far worse than either the smooth world or the cut the other way: −3.1 with only the prime powers up to 10 smeared, −4.6 up to 100.

## Post-hoc observations

- **Mixing gives equality, not just the bound, and keeps all 27 directions.** λ_min(t) = (1 − t)·λ_min(0) to five figures, with 27 negative eigenvalues at every t below 1. For a sum of two symmetric forms the bound is reached only when the lowest direction of one is a null direction of the other. So the smooth world's most negative direction lies, to the accuracy seen, in the null space of the true form (which is 158 of 177 dimensions at this band). The primes do not fight the negative block direction by direction with something positive: on those directions they cancel it exactly. Seen in the numbers; not derived. A paper of December 2026 (Connes, Kastoris, arXiv:2612.11934; abstract only read) describes functions lying in the radical of the Weil form; whether this observation is an instance of what is known there has not been worked out, see `../prior-art-2026-12-16.md`. **Added after reading (same day):** the near-null space of the form is a published phenomenon (Connes, Consani, arXiv:2106.01715, sections 2.5 and 3) and is expected to fill nearly all of this band, so a direction lying in it is the rule and not a finding about the block; see section D of that note.
- **The distance to the floor falls like 1/L².** (λ_min − m(0))·L² is 1.2 to 1.6 over the eight windows, creeping upward. That is what a multiplier with a smooth minimum gives on a window of length L. Not tested beyond this table.
- **A soft edge of half-width 2 is better than no primes at all** (−1.28 against −1.36), and KS-91's "partial knowledge is worse than none" needs the qualification that it was about sharp cuts. KS-77's cuts were sharp as well.
- **The first run.** The gate was written to compare with KS-91 and caught an integration error I had not thought of; G3, which I wrote to test the integration, could not have caught it. The printed prediction flags of the first run were all true as well; the two values that changed are the sharp cut (−2.1140 to −2.1264) and arm E and the nine cuts, by up to 0.09.

## What this does not show

- The multiplier was written from memory; P1 to P3 agree with it to two or three figures, which supports it without deriving it.
- Linear tapers, one cut position, one band for arms B to E.
- That the primes cancel the block exactly is a restatement of the form being non-negative with a large null space; it does not say why they do.

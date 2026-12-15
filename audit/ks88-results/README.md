# KS-88 results, 2026-12-15

Protocol: `../ks88-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum88_gecis.py`. One run.

**Outcome: three gates passed; P1 and P5 held, P2, P3 and P4 failed. The explanation I gave is refuted. The lattice is not kinder than disorder above some step: the low value at h = 0.1 in KS-87 is a single dip that disappears when the lattice is shifted by half a step. P1 held only in the letter (the dip is at 0.1). What the run found instead, unpredicted, is the opposite effect at band 40: from h = 0.16 on, the snapped system is about sixty times worse than the jittered one, for both lattice positions.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | band 40, h = 0 reproduces KS-55 | equal to 10⁻⁹ | passed |
| G2 | band 40, h = 0.03 and 0.1 reproduce KS-87 | equal to 10⁻⁹ | passed |
| G3 | band 20, true primes: λ_min ≥ −10⁻⁶ | -1.1e-12 | passed |

## Band 40 (dimension 177)

| h | snapped | snapped, shifted lattice | jitter, median | jitter, range | R | R, shifted |
|---|---|---|---|---|---|---|
| 0.02 | -3.09 | -2.51 | -2.57 | -3.87 … -2.51 | 1.20 | 0.98 |
| 0.03 | -3.47 | -3.08 | -3.60 | -5.54 … -3.60 | 0.96 | 0.85 |
| 0.04 | -4.42 | -5.19 | -4.55 | -6.67 … -4.52 | 0.97 | 1.14 |
| 0.05 | -4.96 | -6.12 | -5.47 | -7.18 … -5.46 | 0.91 | 1.12 |
| 0.06 | -6.89 | -10.07 | -6.53 | -7.18 … -6.47 | 1.05 | 1.54 |
| 0.08 | -7.30 | -6.12 | -8.50 | -8.91 … -7.69 | 0.86 | 0.72 |
| 0.1 | -3.78 | -12.88 | -10.22 | -11.34 … -9.84 | 0.37 | 1.26 |
| 0.13 | -12.37 | -10.04 | -13.17 | -14.14 … -12.18 | 0.94 | 0.76 |
| 0.16 | -903.93 | -788.11 | -15.29 | -16.30 … -13.74 | 59.10 | 51.53 |
| 0.2 | -972.09 | -976.43 | -15.37 | -18.76 … -14.78 | 63.25 | 63.53 |
| 0.25 | -1009.06 | -945.17 | -16.96 | -17.43 … -15.38 | 59.50 | 55.74 |

## Band 20 (dimension 89)

| h | snapped | snapped, shifted lattice | jitter, median | jitter, range | R | R, shifted |
|---|---|---|---|---|---|---|
| 0.02 | -1.70 | -1.17 | -1.27 | -1.53 … -0.77 | 1.35 | 0.93 |
| 0.03 | -1.69 | -1.82 | -1.93 | -2.25 … -1.20 | 0.87 | 0.94 |
| 0.04 | -2.29 | -1.92 | -2.61 | -2.92 … -1.63 | 0.88 | 0.74 |
| 0.05 | -2.27 | -2.70 | -3.29 | -3.57 … -2.06 | 0.69 | 0.82 |
| 0.06 | -2.81 | -3.39 | -3.96 | -4.29 … -2.49 | 0.71 | 0.85 |
| 0.08 | -4.35 | -5.95 | -5.28 | -5.90 … -3.26 | 0.82 | 1.13 |
| 0.1 | -3.56 | -5.15 | -6.54 | -7.55 … -3.95 | 0.54 | 0.79 |
| 0.13 | -7.20 | -6.08 | -8.64 | -9.97 … -5.23 | 0.83 | 0.70 |
| 0.16 | -6.57 | -6.64 | -10.83 | -12.16 … -6.59 | 0.61 | 0.61 |
| 0.2 | -6.58 | -10.50 | -13.33 | -14.52 … -8.26 | 0.49 | 0.79 |
| 0.25 | -14.37 | -9.37 | -15.35 | -16.36 … -9.88 | 0.94 | 0.61 |

R = snapped / median of jittered. h* (smallest step with R < 0.6, lattice through zero): 0.1 at band 40, 0.1 at band 20.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | h* at band 40 is 0.06, 0.08 or 0.1 | 0.1 | held in the letter; see below |
| P2 | h* at band 20 is 0.13, 0.16 or 0.2 | 0.1 | **failed** |
| P3 | h* larger at band 20 than at band 40 | equal | **failed** |
| P4 | shifted lattice also has R < 0.6 at h = 0.13 … 0.25, band 40 | 0.76, 51.5, 63.5, 55.7 | **failed** |
| P5 | for h ≤ 0.04, R between 0.5 and 2 in both bands | 0.87 to 1.35 | held |

## Reading

- **The kindness of the lattice at h = 0.1 was an accident of where the lattice sits.** At band 40 the lattice through zero gives R = 0.37 at h = 0.1 and nothing like it at 0.08 (0.86) or 0.13 (0.94); the same step with the lattice shifted by half gives 1.26. At band 20 the dip is at the same step (0.54), not at twice the step. It belongs to h = 0.1 and to the origin, not to the band. KS-87's post-hoc remark, that this was "the first sign that being on a lattice matters to the form", is withdrawn.
- **Up to h = 0.13 a lattice is a displacement and nothing more**, in both bands and for both positions: R between 0.7 and 1.5 apart from the dip. KS-87's main finding stands and extends to steps thirty times larger.
- **P1 is not a success.** Its threshold was met by the dip the run was designed to explain. The prediction as a statement about a transition is false.

## Post-hoc observations

- **Where the dip comes from (arithmetic, not tested).** With the lattice through zero and h = 0.1, the smallest primes happen to lie almost on lattice points; their distances are log 2: 0.0069, log 3: 0.0014, log 5: 0.0094, log 7: 0.0459. Since 2, 3 and 5 barely move, and KS-73 showed small primes carry the largest weight per unit of movement, the cost is low. The shifted lattice moves them by nearly half a step. This fits P4's failure reading in the protocol: "about a few small primes, not about lattices."
- **The jump at band 40 from h = 0.16: about −900 to −1000 against −15 for jitter, both lattice positions.** At band 20 nothing of the kind up to h = 0.25. A band-dependent change exists after all, but in the other direction and at another place than I predicted: 2π/h falls below 40, the band itself (not twice the band), between h = 0.13 (2π/h = 48) and h = 0.16 (2π/h = 39). The size is suggestive: e^(L/2) = 1000 at this window, the size of the pole term. A system on a lattice has, besides the pole at 1, further poles at 1 + 2πik/h; the integers' pole term in the instrument does not contain them. Once the first of these lies inside the band, the form meets a pole-sized contribution with nothing to cancel it. The protocol's limits said the lattice system was being measured against the wrong pole; this appears to be that statement becoming visible. If right, band 20 should jump for h above 2π/20 = 0.31, outside the grid. Untested.
- **Consequence for the question that started these two runs.** The form does distinguish a lattice world from the integers, sharply, but only at frequencies of 2π/h and above, and what it sees there is a missing pole, not a kindness. Whether the lattice system is non-negative once its own poles are supplied is the open question, and it is the one that would actually compare the solved case with the unsolved one.

## What this does not show

- The pole and archimedean terms stayed the integers'.
- Two bands, eleven steps, two lattice positions, three seeds; the jump is located only between 0.13 and 0.16.
- The explanation of the jump is offered after seeing it; my previous explanation, offered before, failed.

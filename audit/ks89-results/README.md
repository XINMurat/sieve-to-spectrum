# KS-89 results, 2026-12-15

Protocol: `../ks89-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum89_tarak.py`. One run.

**Outcome: three gates passed; P3, P4 and P5 held, P1 and P2 failed. The jump is a missing pole: giving the lattice system a comb in place of the integers' density takes the form from about −900 … −1000 back to −3 … −15, and giving the true primes the comb produces the same −978 from the other side. The two predictions about exactly where the jump begins failed: it begins earlier and more gradually than the sharp edge I wrote down.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | band 40, true primes: KS-55's value | equal to 10⁻⁹ | passed |
| G2 | KS-88 reproduced at two points | equal to 10⁻⁹ | passed |
| G3 | density routine equals the instrument's pole term | to 10⁻¹⁰ | passed |

## Arm A: where the jump falls

Band 20 (edge 2π/h = 20 at h = 0.314):

| h | 2π/h | snapped | snapped, shifted | jitter, median | R | R, shifted |
|---|---|---|---|---|---|---|
| 0.25 | 25.1 | -14.4 | -9.4 | -15.4 | 0.94 | 0.61 |
| 0.28 | 22.4 | -7.0 | -82.7 | -15.8 | 0.44 | 5.23 |
| 0.3 | 20.9 | -183.4 | -35.5 | -15.8 | 11.60 | 2.25 |
| 0.32 | 19.6 | -663.2 | -908.9 | -15.6 | 42.58 | 58.36 |
| 0.34 | 18.5 | -966.0 | -821.7 | -15.1 | 63.85 | 54.31 |
| 0.36 | 17.5 | -1003.0 | -841.5 | -14.5 | 69.13 | 58.00 |
| 0.4 | 15.7 | -1005.6 | -905.7 | -13.6 | 74.14 | 66.77 |

Band 40 (edge 2π/h = 40 at h = 0.157):

| h | 2π/h | snapped | snapped, shifted | jitter, median | R | R, shifted |
|---|---|---|---|---|---|---|
| 0.14 | 44.9 | -5.0 | – | -14.3 | 0.35 | – |
| 0.15 | 41.9 | -91.8 | – | -15.1 | 6.09 | – |
| 0.155 | 40.5 | -133.1 | – | -15.2 | 8.76 | – |

## Arm B: the lattice's own pole, band 40

λ_min of the snapped primes.

| h | integers' pole | comb pole | shifted lattice, integers' pole (KS-88) | shifted lattice, comb pole | jitter, integers' pole (KS-88) |
|---|---|---|---|---|---|
| 0.05 | -4.96 | -4.97 | – | – | -5.47 |
| 0.1 | -3.78 | -3.76 | – | – | -10.22 |
| 0.13 | -12.37 | -12.43 | – | – | -13.17 |
| 0.16 | -903.93 | -6.96 | -788.1 | -11.06 | -15.29 |
| 0.2 | -972.09 | -3.39 | -976.4 | -11.46 | -15.37 |
| 0.25 | -1009.06 | -14.50 | -945.2 | -11.86 | -16.96 |

## Arm C: the mirror

True primes, not moved, comb pole of h = 0.2, band 40: λ_min = -978.1 (lattice through zero), -972.9 (shifted). With their own pole the same primes give −10⁻¹².

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | band 20: R ≤ 3 up to h = 0.30, R ≥ 10 from 0.32 | R = 11.6 already at 0.30 | **failed** |
| P2 | band 40: R ≤ 3 at h = 0.14 and 0.15 | 0.35 and 6.09 | **failed** |
| P3 | comb pole: λ_min ≥ −50 at h = 0.16, 0.2, 0.25 | −7.0, −3.4, −14.5 | held |
| P4 | true primes with comb pole: λ_min ≤ −300 | −978 | held |
| P5 | at h = 0.05 and 0.1 the two poles agree within a factor 2 | ratios 1.00 and 0.99 | held |

## Reading

- **The jump is a mismatch between a lattice and a density, and it is symmetric.** Lattice primes against the integers' pole: about −1000. True primes against a lattice pole: −978. Lattice primes against a lattice pole: −3 to −15, the size of a displacement. The number 1000 is e^(L/2), the size of the pole term at this window.
- **Below the band the two poles cannot be told apart.** At h = 0.05, 0.1 and 0.13 the comb and the density give the same value to three figures. The difference between a lattice world and the integers lives entirely at frequencies 2π/h and above; an instrument with a band below that sees one world.
- **So the knob exists, and it is the pole, not the primes.** KS-87 and KS-88 showed that moving primes onto a fine lattice is only a displacement. This run shows what the lattice changes when it is coarse enough to be seen: the continuous pole of the integers is replaced by a comb. The primes of the two worlds differ by displacement; the worlds differ by their poles.
- **The edge is not sharp (P1, P2).** At band 20 the snapped system is already at −183 at h = 0.30 (2π/h = 20.9) and at −663 at 0.32; at band 40, −92 at 0.15 (2π/h = 41.9). The onset is at the place the reading gives, to within about 5 %, but spread over that width. I wrote a step; it is a ramp.

## Post-hoc observations

- **Why a ramp (arithmetic, not tested).** The form's frequencies are spaced 2π/L = 0.45 apart and its highest frequency is slightly above the nominal band (20.2 and 40.3). A pole of size 1000 just outside leaks in through the finite window with a tail falling like one over the distance in units of that spacing; at 1.5 spacings that is of order 200, which is what h = 0.30 shows (−183). A contribution a thousand times larger than everything else does not need to be inside the band to be seen.
- **With its own pole the lattice system is, at these three steps, no worse and mostly better than jitter:** −7.0, −3.4, −14.5 against −15.3, −15.4, −17.0; shifted lattice −11.1, −11.5, −11.9. Recorded without a prediction. After KS-88 I do not read a pattern into it: the lattice through zero spares 2, 3 and 5 at some steps (h = 0.2 puts log 5 within 0.01 of a lattice point), and the shifted lattice, which does not, sits at −11 to −12, nearer to the jitter values.
- **The dip of KS-88 at h = 0.1 is unchanged by the pole** (−3.78 and −3.76): it is about where the small primes land, as said there.
- **At band 20, h = 0.28, the two lattice positions differ by a factor twelve** (−7 and −83). Near the edge the result depends strongly on the position; one more reason the thresholds of P1 failed.

## What this does not show

- The comb is a first lattice pole: masses from the density of prime weight, prime powers not treated separately, companion and archimedean terms the integers'. That it removes 99 % of the jump says it is the right kind of object, not that it is exact.
- What remains, −3 to −15, is negative. The snapped primes are displaced primes; nothing here says a lattice system is non-negative. For that one needs the primes of a system whose zeta function is known (the polynomials of KS-86) put through a form built for it, which has not been done.
- Two bands, one window. The reading of the ramp is offered after seeing it.

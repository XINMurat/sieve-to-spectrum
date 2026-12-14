# KS-73 results, 2026-12-14

Protocol: `../ks73-protocol-2026-12-14.md` (committed before the code, b49c1cf). Code: `code/tohum73_kaydirma.py` (48cc38b). One run. Window L = log 10⁶, band Ω = 40, dimension 177, tolerance 10⁻⁶.

**Outcome: all three gates passed. P1, P2, P4 and P5 held; P3 failed for one prime of the four (101).**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | unmoved form and deletion of 10 007 reproduce KS-55 to 10⁻⁹ | -1.651e-12 and -0.092078 | passed |
| G2 | a move by 0 changes nothing | unchanged to 10⁻¹² | passed |
| G3 | a false prime at 10 008 gives between −2w and −0.5w (w = 0.0921) | -0.092078 | passed |

## Measurements

**Smallest eigenvalue after the move**

| move | p = 101 | p = 1009 | p = 10007 | p = 100003 |
|---|---|---|---|---|
| Δu = 10⁻⁶ | -2.353e-05 | -8.341e-06 | -3.326e-06 | -1.172e-06 |
| 10⁻⁵ | -2.362e-04 | -8.378e-05 | -3.367e-05 | -1.187e-05 |
| 10⁻⁴ | -2.391e-03 | -8.405e-04 | -3.414e-04 | -1.193e-04 |
| 10⁻³ | -2.440e-02 | -8.438e-03 | -3.447e-03 | -1.196e-03 |
| 10⁻² | -2.472e-01 | -8.423e-02 | -3.439e-02 | -1.191e-02 |
| 10⁻¹ | -1.296e+00 | -4.353e-01 | -1.837e-01 | -7.090e-02 |
| p → p + 1 | -2.435e-01 | -8.359e-03 | -3.412e-04 | -1.187e-05 |
| p → p + 2 | -4.785e-01 | -1.673e-02 | -6.838e-04 | -2.376e-05 |

**The same divided by the first-order estimate, −λ_min/(w·Ω·Δu)**

| move | p = 101 | p = 1009 | p = 10007 | p = 100003 |
|---|---|---|---|---|
| Δu = 10⁻⁶ | 1.281 | 0.958 | 0.903 | 0.805 |
| 10⁻⁵ | 1.286 | 0.962 | 0.914 | 0.815 |
| 10⁻⁴ | 1.302 | 0.965 | 0.927 | 0.819 |
| 10⁻³ | 1.328 | 0.969 | 0.936 | 0.821 |
| 10⁻² | 1.346 | 0.967 | 0.934 | 0.818 |
| 10⁻¹ | 0.705 | 0.500 | 0.499 | 0.487 |

Slopes of log(−λ_min) against log Δu over 10⁻⁵ to 10⁻³: 1.007, 1.002, 1.005, 1.002.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | slope between 0.8 and 1.2 for all four primes | 1.007, 1.002, 1.005, 1.002 | held |
| P2 | at Δu = 10⁻⁴ the ratio to w·Ω·Δu is between 0.2 and 2 | 1.30, 0.96, 0.93, 0.82 | held |
| P3 | at Δu = 10⁻¹, −λ_min between 0.8w and 2.2w | 2.82w, 2.00w, 1.99w, 1.95w | **failed** at 101 |
| P4 | 10 007 → 10 009 gives λ_min below −10⁻⁴ | -6.84e-04 | held |
| P5 | 100 003 → 100 004 gives λ_min below −10⁻⁶ | -1.19e-05 | held |

## Reading

- **The slot is as narrow as the instrument can see.** Moving a prime by Δu in log makes the form negative by about w·Ω·Δu, linearly, from the smallest move tried (10⁻⁶) up to 10⁻²: five decades on one line, with a constant between 0.8 and 1.3. There is no flat bottom. With every other prime in place, positivity leaves no room at all for one prime to sit elsewhere; what limits the detection is the tolerance of the arithmetic, not the form.
- **Finer than an integer, with band 40.** Moving 10 007 to 10 008 costs 3.4·10⁻⁴, three hundred times the tolerance; moving 100 003 to 100 004 costs 1.2·10⁻⁵, twelve times. By the linear law the smallest detectable move of 10 007 at this tolerance is about 0.003 of a unit.
- **Pinning is not reading.** KS-70 needed zeros up to a height of thousands to read whether a number near 10⁴ is prime, and failed to find the scale law. Here a band of 40 pins the same prime to a fraction of a unit. The first is a resolution, the second a derivative: reading asks where a prime is among unknown neighbours; pinning asks whether one prime can move while all the others are known.
- **A full displacement costs twice a deletion.** At Δu = 0.1, beyond π/Ω = 0.079, three of the four primes give 1.95w to 2.00w: one w for the hole left behind (KS-55's deletion) and one for the false prime put down (G3 gives exactly −w for a false prime at 10 008).
- **P3 failed at 101,** which gives 2.82w. The protocol's upper bound assumed deletion and false prime at most add. 101 is the only one of the four whose higher powers are inside the window (101² and 101³ are below 10⁶), and its higher powers were left in place while the first power moved; whether that is the reason was not tested.

## Post-hoc observations

- **The constant falls slowly with p:** 1.29, 0.96, 0.92, 0.82 for 101, 1009, 10 007, 100 003 in the linear range. Not predicted. log p runs from 4.6 to 11.5 in a window of 13.8, so the larger primes sit nearer the end of the window; no reading is offered.
- **The linear law bends only at the end:** the ratio is unchanged to three digits from 10⁻⁶ to 10⁻² and halves between 10⁻² and 10⁻¹.
- **Deleting a prime and adding a false one at the next integer cost the same to nine digits** (−0.0920781795 both). In the form a missing prime and an extra prime are mirror images.

## What this does not show

- A theorem at work (seed W4). The form is positive exactly when the zeros it sees are on the line; moving a prime moves the zeros. That a move is detected says the form is sensitive, not why the true places make it positive.
- The pinning uses all the other primes. Nothing here places a prime from less.
- One window, one band, double precision. No literature search was made for this run.

## Figure

`paper/fig/sekil_ks73.py` → `sekil-ks73-tr.png`, drawn from `results.json` without recomputing anything: the fall of the smallest eigenvalue against the size of the move for the four primes, with the tolerance; the same divided by w·Ω·Δu; and the cost of moving each prime by one and by two units, in multiples of the tolerance.

## Added on 2026-12-14 (later): the reason for 2.82 at 101

The suspicion in the Reading above, that the higher powers of 101 left in place cause the excess, was tested in KS-74 and is refuted. A mass at 102, which has no powers in the form, costs 1.4142 times its weight. The factor is 2·cos(π/(m + 1)), m being the number of pieces a distance log p apart that fit in the window: 1 for the three larger primes (m = 2) and √2 for 101 (m = 3), hence 2 and 2.83 for a full displacement. See `../ks74-results/README.md`.


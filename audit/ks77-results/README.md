# KS-77 results, 2026-12-15

Protocol: `../ks77-protocol-2026-12-15.md` (committed before the code, 9511eec). Code: `code/tohum77_fiyat.py`. One run. Window L = log 10⁶, band 40.

**Outcome: three gates passed; P1, P2, P3 and P5 held; P4, P6 and P7 failed. No part of the prime side pins a prime: not the small primes the sieve uses, not the neighbours, not everything except the neighbours. Only the end of the window can be left unknown, and less of it than I predicted.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | full arm, 10 007 moved by +0.01, reproduces KS-73 to 10⁻⁹ | reproduced | passed |
| G2 | full arm reproduces KS-55's λ_min to 10⁻⁹ | reproduced | passed |
| G3 | smooth density on the whole window equals the e^{u/2} half of the pole to 10⁻⁹ | 3.7e-12 | passed |

## Measurements

"Drop" is λ₀ − λ(δ): positive means moving the target by δ made the form more negative, negative means moving it *improved* the form. All six δ are in `results.json`; two are shown.

**Target 10 007** (weight 0.092)

| Arm | Case | exact masses | λ₀ | drop at −0.01 | drop at +0.01 | positive | located |
|---|---|---|---|---|---|---|---|
| F (full) | full | 78733 | -8.49e-13 | +3.42e-02 | +3.44e-02 | yes | yes |
| S (small primes only) | Y = 100 | 35 | -1.96 | +7.76e-03 | -6.11e-04 | no | no |
| S (small primes only) | Y = 1001 | 193 | -2.05 | +1.38e-02 | -1.72e-02 | no | no |
| S (small primes only) | Y = 5003 | 712 | -1.98 | +1.44e-02 | -6.38e-03 | no | no |
| N (neighbours only) | r = 0.2 | 437 | -1.48 | +4.49e-05 | -4.05e-05 | no | no |
| N (neighbours only) | r = 1.0 | 2497 | -1.42 | -2.78e-04 | +2.80e-04 | no | no |
| N (neighbours only) | r = 2.0 | 7149 | -2.81 | +1.20e-02 | -1.22e-02 | no | no |
| SN (small and neighbours) | r = 0.2 | 472 | -2.33 | +7.01e-03 | -7.17e-03 | no | no |
| SN (small and neighbours) | r = 1.0 | 2532 | -3.17 | -1.79e-03 | +1.18e-02 | no | no |
| SN (small and neighbours) | r = 2.0 | 7184 | -3.04 | -1.44e-02 | +1.44e-02 | no | no |
| C (all but the neighbours) | r = 0.05 | 78625 | -0.11 | +1.22e-05 | -1.28e-05 | no | no |
| C (all but the neighbours) | r = 0.2 | 78296 | -0.867 | -1.45e-02 | +1.51e-02 | no | no |
| C (all but the neighbours) | r = 1.0 | 76236 | -2.1 | -5.36e-03 | +1.62e-02 | no | no |
| T (end cut off) | Z = 2p | 2328 | -1.7 | -6.92e-03 | +1.96e-03 | no | no |
| T (end cut off) | Z = 10p | 9705 | -1.7 | -7.99e-03 | +5.90e-03 | no | no |
| T (end cut off) | ℓ = 0.7 | 41462 | -0.593 | -3.88e-03 | +7.00e-03 | no | no |
| T (end cut off) | ℓ = 0.2 | 65538 | -0.168 | +1.78e-03 | +1.06e-03 | no | yes |
| T (end cut off) | ℓ = 0.05 | 75233 | -0.0054 | +2.88e-02 | +2.92e-02 | no | yes |

**Target 1 009** (weight 0.218)

| Arm | Case | exact masses | λ₀ | drop at −0.01 | drop at +0.01 | positive | located |
|---|---|---|---|---|---|---|---|
| F (full) | full | 78733 | -8.9e-13 | +8.48e-02 | +8.42e-02 | yes | yes |
| S (small primes only) | Y = 32 | 18 | -2.21 | -3.82e-02 | +2.57e-02 | no | no |
| S (small primes only) | Y = 179 | 55 | -2.46 | -4.11e-02 | +2.07e-02 | no | no |
| S (small primes only) | Y = 504 | 115 | -2.11 | +5.47e-02 | -4.43e-02 | no | no |
| N (neighbours only) | r = 0.2 | 61 | -1.67 | +1.64e-04 | -1.63e-04 | no | no |
| N (neighbours only) | r = 1.0 | 342 | -1.73 | -5.03e-05 | +5.07e-05 | no | no |
| N (neighbours only) | r = 2.0 | 945 | -2.95 | -6.55e-02 | +5.99e-02 | no | no |
| SN (small and neighbours) | r = 0.2 | 79 | -3.04 | -4.37e-02 | +2.88e-02 | no | no |
| SN (small and neighbours) | r = 1.0 | 360 | -4.31 | -5.06e-02 | +3.57e-02 | no | no |
| SN (small and neighbours) | r = 2.0 | 963 | -2.71 | -4.91e-02 | +6.37e-02 | no | no |
| C (all but the neighbours) | r = 0.05 | 78717 | -0.0783 | -2.72e-02 | +5.84e-02 | no | no |
| C (all but the neighbours) | r = 0.2 | 78672 | -0.947 | +4.42e-02 | -2.53e-02 | no | no |
| C (all but the neighbours) | r = 1.0 | 78391 | -2.48 | +2.81e-02 | -3.30e-02 | no | no |
| T (end cut off) | Z = 2p | 335 | -1.9 | -3.92e-02 | +5.44e-02 | no | no |
| T (end cut off) | Z = 10p | 1287 | -2.27 | -2.52e-02 | +2.46e-02 | no | no |
| T (end cut off) | ℓ = 0.7 | 41462 | -0.593 | +6.79e-03 | +8.28e-03 | no | yes |
| T (end cut off) | ℓ = 0.2 | 65538 | -0.168 | +9.05e-03 | +8.84e-03 | no | yes |
| T (end cut off) | ℓ = 0.05 | 75233 | -0.0054 | +7.94e-02 | +7.88e-02 | no | yes |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | arm S neither positive nor located | λ₀ between −1.96 and −2.46; not located in all six cases | held |
| P2 | arms N and SN not positive | λ₀ between −1.42 and −4.31 | held |
| P3 | arm C not positive | λ₀ = −0.11 and −0.078 at r = 0.05, about −0.9 at 0.2, below −2 at 1.0 | held |
| P4 | arm T at ℓ = 0.05: λ₀ > −10⁻⁴ and located | located, but λ₀ = −5.4·10⁻³ | **failed** |
| P5 | arm T elsewhere: λ₀ < −10⁻³ | −0.17, −0.59, −1.7 to −2.3 | held |
| P6 | located exactly where positive | located without being positive in five cases of arm T | **failed** |
| P7 | pinning share at ℓ = 0.05 between 0.9 and 1.1 | 0.849 for 10 007, 0.936 for 1 009 | **failed** (one of two) |

## Reading

- **The sieve's information does not pin the prime.** With the primes up to 100 exact and the rest smooth, the form is at −1.96 and moving 10 007 to the right *improves* it. The same for 1 009 with the primes up to 32 (there a movement to the left improves it). Knowing more small primes (up to p^0.75, up to p/2) changes nothing.
- **Neighbours do not pin it either.** With only the primes within ±0.2 of the target exact, moving the target changes λ by 10⁻⁵, nearly antisymmetric in δ and nearly linear: the form has a slope at the target, not a minimum. Adding the small primes does not help.
- **Nor does everything except the neighbours.** Blurring the primes within ±0.05 of 10 007 (108 primes out of 78 733) is enough: λ₀ = −0.11 and the target is no longer at the best place.
- **Outside arm T the response to a small movement is one-sided,** as the protocol argued: once λ₀ is clearly negative, one direction of movement helps and the other hurts. In those 24 cases the true place is never the best of the seven.
- **The end of the window is the only part that can be left out,** and even 5 % of the range costs 5·10⁻³. KS-76 found that *deleting* the primes there is free; *replacing them by the smooth density* is not, because the density is itself a mass the form sees where the primes were balancing the pole.

## Post-hoc observations

- **A negative form can still locate (P6 failed in this direction only).** With the end cut off at ℓ = 0.05 and 0.2 (both targets) and at 0.7 (1 009), the form is negative, yet every movement of the target makes it more negative: the true place is still the best. So "pinned" needs less than "positive" when the damage is far from the target in lag. The protocol's slope argument did not expect this. Not explained.
- **The pin weakens fast as the cut moves in:** share of the full drop at +0.01 is 0.85 / 0.94 at ℓ = 0.05, then 0.03 / 0.10 at ℓ = 0.2 (10 007 / 1 009). In the ℓ = 0.2 case the drop grows nearly as δ² (2·10⁻⁵, 1·10⁻³, 1·10⁻² at +0.003, +0.01, +0.03 for 10 007) where the full form gives a drop linear in |δ|.
- **No case was positive except the full one.** The converse half of P6 (positive but not located) was therefore not tested.
- **My estimate for P4 mixed two things.** I took KS-76's cost of one hole at the edge (six millionths of its weight) and applied it to a smooth replacement, whose mismatch is not a hole.
- **The count of exact masses is no guide:** 78 625 exact masses out of 78 733 (arm C, r = 0.05) fail, while 75 233 (arm T, ℓ = 0.05) nearly succeed. What matters is where the unknown part lies.

## What this does not show

- "Unknown" was modelled by one choice, the density e^{u/2}. A different model of ignorance could give other numbers; in particular a model that knows the low zeros would not be ignorant in the same way.
- Region boundaries are sharp cuts, and part of each λ₀ is the mismatch at the cut.
- One window, one band, two targets.
- That positivity cannot be bought in parts at this window says how the instrument uses information. It says nothing about why the form is positive.

## Figure

`paper/fig/sekil_ks77.py` → `sekil-ks77-tr.png`, drawn from `results.json` without recomputing anything: a sketch of which part of the window is exact and which is smoothed in six of the configurations (target 10 007); −λ₀ for the seventeen partial configurations and both targets, coloured by whether the target is located; and the change of λ when 10 007 is moved, for four configurations (a V where it is pinned, a line through zero where it is not).

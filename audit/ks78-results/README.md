# KS-78 results, 2026-12-15

Protocol: `../ks78-protocol-2026-12-15.md` (committed before the code, 3e7584a). Code: `code/tohum78_beurling.py`. **Two runs.** The first is kept as `results-run1.json`; after it the solver was changed (a separate commit, described below) and the second run is `results.json`. Window L = log 10⁶, band 40.

**Outcome: gates passed in both runs. Read by the letter, on the first run, P1, P2, P5 and P6 failed and P3 and P4 held: the search did not converge. The failure was numerical. With the solver repaired (post-hoc), a Beurling system is found whose primes between 10³ and 10⁴ are moved by up to 3 %, whose integers are visibly irregular, and whose form equals the true one to 6·10⁻¹¹. The same displacements in a shuffled order give λ_min = −1.65.**

## Gates (both runs)

| | Expected | Result | |
|---|---|---|---|
| G1 | δ = 0 reproduces KS-55's λ_min to 10⁻⁹ | reproduced | passed |
| G2 | the code's reading equals the instrument's `atoms` to 10⁻⁹ | passed | passed |
| G3 | the true primes' Beurling integers are the integers up to 10⁵ | 99 999 numbers, largest deviation 1 | passed |

## First run (the preregistered verdict)

The Newton iteration of arm K did not reach 10⁻¹⁰. At d = 0.001, 0.01 and 0.03 it wandered near a matrix difference of 1.2·10⁻⁵ with λ_min ≈ −4·10⁻⁶; at d = 0.1 it diverged.

| | Expected | Result | |
|---|---|---|---|
| P1 | arm K converges at d = 0.01, largest \|δ\| ≥ 0.005, λ_min ≥ −10⁻⁶ | not converged; λ_min = −3.8·10⁻⁶ | **failed** |
| P2 | arm K converges at d = 0.1 with largest \|δ\| ≥ 0.05 | diverged | **failed** |
| P3 | arm R: λ_min < −10⁻³ at d ≥ 0.01 | −0.54, −1.59 (the value at d = 0.1 is meaningless: the iteration had diverged) | held |
| P4 | arm L: full rank, start negative, Newton returns to the primes | smallest/largest singular value 0.038; start −9.4·10⁻³; returned to the primes (largest \|δ\| 2·10⁻¹⁴) | held |
| P5 | arm K's integers deviate by more than 5 | not measured (no converged system) | **failed** |
| P6 | K and R equally irregular, opposite signs | not measured | **failed** |

Even unconverged, the compensated displacements were five orders of magnitude better than the same displacements shuffled (−3.8·10⁻⁶ against −0.54 at d = 0.01).

## The code fix (post-hoc)

- **Diagnosis after the run:** the minimum-norm correction used a singular-value cut-off of 10⁻¹³. The Jacobian of the reading has numerical rank 48 (at 10⁻¹⁰), so almost all of its 356 singular values are rounding noise; dividing by those just above the cut-off amplified the noise and kept the iteration from settling. With the cut-off at 10⁻¹⁰ it stalls at 9·10⁻¹⁰, at 10⁻⁸ at 3·10⁻⁸, at 10⁻⁶ at 4·10⁻⁶.
- **Change:** cut-off 10⁻¹¹; the iteration returns its best iterate. Threshold (10⁻¹⁰) and everything else unchanged.
- The cut-off was chosen after seeing which values converge. The second run is therefore not a preregistered test; its numbers are measurements.

## Second run (post-hoc)

**Arm K, compensated, and arm R, the same displacements shuffled.** 1 061 primes in (10³, 10⁴].

| d | converged | largest \|δ\| | median \|δ\| | largest move in mean gaps | matrix difference | λ_min compensated | λ_min shuffled |
|---|---|---|---|---|---|---|---|
| 0.001 | yes | 0.0010 | 0.00017 | 0.7 | 1.4e-11 | −7.6e-12 | −0.054 |
| 0.01 | yes | 0.0100 | 0.0017 | 7.1 | 5.2e-11 | −1.5e-11 | −0.55 |
| 0.03 | yes | 0.0301 | 0.0052 | 21.4 | 5.9e-11 | −2.7e-11 | −1.65 |
| 0.1 | no (best 0.66) | 0.099 | 0.017 | 74 | 0.66 | −0.44 | −4.59 |

**Arm L** as in the first run: the 25 primes up to 100 have no joint free direction; the least costly one, at largest |δ| = 0.001, gives λ_min = −9.4·10⁻³ and the iteration returns to the primes.

**The integers up to 10⁵** (at d = 0.03):

| System | Beurling integers up to 10⁵ | largest \|N(x) − x\| | λ_min |
|---|---|---|---|
| true primes | 99 999 | 1.0 | 0 (−1.7e-12) |
| arm K (compensated) | 99 988 | 31.7 | 0 (−2.7e-11) |
| arm R (shuffled) | 99 993 | 32.0 | −1.65 |

Had these been the first run's numbers, P1, P3, P4, P5 and P6 would have held and P2 failed.

## Reading

- **A prime cannot be moved alone; a thousand can be moved together.** KS-73's law stands for one prime. Jointly, the 1 061 primes between 10³ and 10⁴ constrain the form through 48 numbers only, and displacements of up to 3 % (21 times the mean gap between primes there) leave the form matrix unchanged to 6·10⁻¹¹.
- **The resulting system is not the integers.** Its "integers" up to 10⁵ are off the count by up to 32, where the true integers are off by at most 1.
- **Regular integers do not decide the sign.** The compensated and the shuffled system are equally irregular (31.7 and 32.0); one form is zero, the other −1.65. What decides it is whether the displacements cancel inside the band.
- **Small primes are held jointly.** The 25 primes up to 100 have no free joint direction at all: the least costly one costs 9·10⁻³ at a movement of 0.001.
- **So positivity at one window and band is not a signature of the integers.** It is shared by a large family of systems. Whatever ties it to the integers has to come from all windows and bands together.

## Post-hoc observations

- **Rank 48.** The 1 061 primes span 2.3 units of u; a band of 80 in the lags holds about 80·2.3/(2π) ≈ 29 functions there, twice that with both parts of the reading. The measured 48 is of that order. Not a derivation.
- **At d = 0.1 no system was found.** The iteration is undamped and diverges; whether a system with 10 % displacements exists is not known from this run.
- **My 85 % for P1 was right about the mathematics and wrong about the experiment:** I did not foresee that the solver's cut-off would decide the outcome.

## What this does not show

- The smooth terms are those of the ordinary integers; this is the integers' form fed with other primes, not a Weil form of the Beurling system.
- One window, one band. A wider band adds equations; the free family must shrink with it. How fast was not measured, and that is the measurement that would say whether the integers are singled out in the limit.
- One system from one random start; not a typical or an extreme member.
- The primes moved are between 10³ and 10⁴ only; integers counted to 10⁵.
- Nothing about why the form is positive.

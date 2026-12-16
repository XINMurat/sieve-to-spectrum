# KS-92 results, 2026-12-16

Protocol: `../ks92-protocol-2026-12-16.md` (committed before the code). Code: `code/tohum92_cins2.py`. One run. **Largely a demonstration of a known theorem through the project's instrument.**

**Outcome: both gates passed; P1, P2 and P3 held; P4 failed. Every curve of genus 2 over F_5 and F_7 (16 906 curves, 219 distinct sets of zeros) gives a non-negative form equal to the sum over its zeros. A pair of zeros moved off the line by hand is detected in every case, but how strongly depends on where the other pair sits: between the full sensitivity of genus 1 and 270 times less. The form is not always fuller than in genus 1.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | closed points of every degree are non-negative whole numbers | all | passed |
| G2 | form from primes equals form from zeros, eight cases | largest difference 1e-11 | passed |

## Arm A: all curves y² = f(x), f a monic quintic without repeated roots

| p | curves | distinct (e₁, e₂) | smallest λ_min | largest \|\|α\|/√p − 1\| | zeros with \|γ\| ≤ 40 | eigenvalues above 10⁻⁶ | genus 1 (KS-90) |
|---|---|---|---|---|---|---|---|
| 5 | 2500 | 81 | -1.0e-12 | 7e-09 | 80–84 | 49–92 | 48–49 |
| 7 | 14406 | 138 | -2.6e-12 | 7e-09 | 98–100 | 58–109 | 57–58 |

## Arm B: one pair of zeros replaced by a real pair off the line

The pair of largest angle is replaced by √p·e^(±φ), cosh φ = 1 + ε; the table gives the angle of the pair left in place.

| p | (e₁, e₂) | angle of the remaining pair | unchanged | ε = 10⁻² | ε = 10⁻⁴ | ε = 10⁻⁶ | ratio to genus 1 at ε = 10⁻⁶ |
|---|---|---|---|---|---|---|---|
| 5 | (-5, 13) | 1.73 | -9e-14 | -4.170 | -3.87e-02 | -3.86e-04 | 1.001 |
| 5 | (-2, 10) | 1.57 | -9e-14 | -3.956 | -3.61e-02 | -3.61e-04 | 0.934 |
| 5 | (0, 0) | 0.79 | -1e-13 | -2.900 | -2.37e-02 | -2.36e-04 | 0.612 |
| 5 | (2, 0) | 0.26 | -1e-13 | -0.041 | -1.44e-04 | -1.42e-06 | 0.004 |
| 5 | (5, 15) | 0.63 | -8e-14 | -1.149 | -8.16e-03 | -8.14e-05 | 0.211 |
| 7 | (-7, 24) | 1.96 | -1e-13 | -3.398 | -2.70e-02 | -2.02e-04 | 0.858 |
| 7 | (-2, 2) | 1.06 | -2e-13 | -3.311 | -2.50e-02 | -1.67e-04 | 0.709 |
| 7 | (0, 0) | 0.79 | -8e-14 | -1.380 | -6.85e-03 | -3.98e-05 | 0.169 |
| 7 | (2, 10) | 0.91 | -2e-13 | -2.499 | -1.56e-02 | -8.89e-05 | 0.377 |
| 7 | (7, 25) | 0.51 | -8e-14 | -0.158 | -5.96e-04 | -4.39e-06 | 0.019 |

Median at ε = 10⁻⁶: -2.36e-04 at p = 5, -8.89e-05 at p = 7.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | λ_min ≥ −10⁻⁸ for every pair | smallest −3·10⁻¹² | held |
| P2 | ε = 10⁻⁴: λ_min < −10⁻⁶ in all ten cases | −1.4·10⁻⁴ to −3.9·10⁻² | held |
| P3 | median at ε = 10⁻⁶ within a factor 3 of genus 1 | ratios 0.61 and 0.38 | held |
| P4 | at least 73 (p = 5) and 86 (p = 7) eigenvalues above 10⁻⁶ for every pair | smallest 49 and 58 | **failed** |

## Reading

- **The reading of KS-90 extends unchanged.** Form = sum over zeros (to 10⁻¹¹), non-negative for every curve, null elsewhere. All |α| equal √p to rounding: Weil's theorem, read by the instrument from point counts over two fields only.
- **How full the form is depends on the zeros, not on the genus alone (P4).** The number of eigenvalues above 10⁻⁶ ranges from 49 to 92 at p = 5 and from 58 to 109 at p = 7. The lower ends are genus 1's values.
- **A violation in one pair is always seen, and the other pair can hide most of it.** At ε = 10⁻⁶ the form goes to between −1.4·10⁻⁶ and −3.9·10⁻⁴: every case below the tolerance, the weakest by a factor 1.4 only. The strongest equals genus 1's value to four figures; the weakest is 270 times smaller.

## Post-hoc observations

- **Why some forms are no fuller than genus 1 (checked on the stored roots, not predicted).** In the cases with the fewest eigenvalues the four α coincide in pairs: the curve has the zeros of an elliptic curve, each counted twice. Two zeros at the same place span one direction, so the form has the rank of genus 1 with doubled eigenvalues. The form counts distinct zeros in the band.
- **What the hiding seems to follow.** The moved pair is placed at angle 0. Within each field the five cases are ordered the same way by the angle of the pair left in place and by the strength of the response: the closer that pair is to angle 0, the weaker the response (see the table). A zero on the line close to the one moved off supplies positive weight in nearly the same direction. Ten cases, no prediction; a pattern to test, not a finding.
- **A flaw in the design of arm B.** Replacing a pair by a real pair moves it to angle 0 as well as off the line. Only the off-line part can make the form negative (a zero on the line anywhere is non-negative), so the detection result stands; but the cases are not small perturbations of the curves they started from, and "the same curve with a slightly violated pair" was not measured.

## What this does not show

- A known theorem; the instrument confirms and does not explain it.
- One family of curves, two small fields, genus 2 only.
- Nothing about the integers. The masking seen in arm B is a property of this finite situation; whether a zero of the zeta function off the line could be partly hidden by neighbours on it was measured only in KS-55's planted case.

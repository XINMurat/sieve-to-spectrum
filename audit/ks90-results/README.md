# KS-90 results, 2026-12-15

Protocol: `../ks90-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum90_cisim.py`. One run. **Largely a demonstration of known theorems through the project's instrument.**

**Outcome: both gates passed and all four predictions held. With the pole changed from a density to a comb and the archimedean term dropped, the instrument built for the integers reads the solved case as solved: the line gives a form that is zero, every one of the 328 curves a form that is non-negative, and a hand-made violation of Hasse's bound a form that is negative, down to an excess of one part in a million.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | closed points of every degree are non-negative whole numbers | all | passed |
| G2 | form from primes equals form from zeros, twelve curves | largest difference 8e-12 | passed |

## Arm A: the line

| field | degrees in the window | largest \|eigenvalue\| |
|---|---|---|
| F_2 | 19 | 1.1e-12 |
| F_3 | 12 | 7.9e-13 |
| F_5 | 8 | 9.0e-13 |

## Arm B: elliptic curves

Window log 10⁶, band 40, dimension 177.

| p | curves | distinct a | smallest λ_min | λ_max | zeros with \|γ\| ≤ 40 | eigenvalues above 10⁻⁶ |
|---|---|---|---|---|---|---|
| 5 | 20 | 9 | -9.4e-13 | 15.22 … 17.57 | 40–42 | 48–49 |
| 7 | 42 | 11 | -2.3e-12 | 15.57 … 18.28 | 48–50 | 57–58 |
| 11 | 110 | 13 | -8.2e-13 | 14.39 … 17.73 | 60–62 | 70–70 |
| 13 | 156 | 15 | -1.7e-12 | 15.39 … 26.00 | 64–66 | 74–75 |

For comparison, the integers in the same window and band (KS-55): λ_min = -2e-12, with 158 of 177 eigenvalues below 10⁻⁶.

## Arm C: violations made by hand

| p | a = ⌊2√p⌋ + 1 (bound) | λ_min | ε = 10⁻² | ε = 10⁻⁴ | ε = 10⁻⁶ | at the bound, ε = 0 | distance of the zeros from the line at ε = 10⁻⁶ |
|---|---|---|---|---|---|---|---|
| 5 | 5 (4.47) | -107.8 | -4.17 | -3.87e-02 | -3.86e-04 | -2e-13 | 8.8e-04 |
| 7 | 6 (5.29) | -92.8 | -3.43 | -2.95e-02 | -2.36e-04 | -1e-13 | 7.3e-04 |
| 11 | 7 (6.63) | -11.0 | -1.73 | -1.68e-02 | -1.68e-04 | -2e-13 | 5.9e-04 |
| 13 | 8 (7.21) | -27.5 | -1.85 | -1.80e-02 | -1.80e-04 | -3e-13 | 5.5e-04 |

ε is the relative excess of a over 2√p. The last column is √(2ε)/log p.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | the line: all eigenvalues below 10⁻⁸ | largest 10⁻¹² | held |
| P2 | all 328 curves: λ_min ≥ −10⁻⁸ | smallest −2·10⁻¹² | held |
| P3 | a = ⌊2√p⌋ + 1: λ_min < −10⁻³ | −11 to −108 | held |
| P4 | ε = 10⁻⁴: λ_min < −10⁻⁶ | −0.017 to −0.039 | held |

## Reading

- **The instrument reads the solved case as solved.** Nothing was changed in how the form is built from a set of primes; only the pole (a comb, as KS-89 suggested and as the zeta function gives exactly) and the absence of an archimedean term. For the line, feeding in the irreducible polynomials degree by degree from Gauss's counts cancels the poles to twelve decimals: no zeros, no form.
- **For a curve the form is exactly the sum over its zeros** (G2, to 10⁻¹¹), and non-negative. The primes here are the closed points of the curve, counted by degree; they came out as whole numbers for every curve, which is itself a check of the pencil work.
- **Three worlds in one frame.** The line: form zero. A curve: non-negative, with 48 to 75 of the 177 eigenvalues above 10⁻⁶, against 40 to 66 zeros inside the band; the rest null. The integers: non-negative as far as measured, with 19 of 177 eigenvalues above 10⁻⁶, against 12 zeros inside the band (six pairs up to 40). In all three the form is the sum over the zeros the band can reach, and null elsewhere. In this band a curve has more zeros than the integers, because its two zeros repeat with period 2π/h along the line; the integers' zeros thicken only slowly with height.
- **A violation is seen at one part in a million.** An excess of 10⁻⁶ in a over Hasse's bound moves the zeros off the line by about 10⁻³ and gives λ_min between −1.7·10⁻⁴ and −3.9·10⁻⁴, hundreds of times the tolerance. At the bound itself the form is non-negative to 10⁻¹³.

## Post-hoc observations

- **The response is linear in the excess, quadratic in the distance from the line.** From ε = 10⁻⁶ to 10⁻⁴ λ_min grows by a factor 100 for every p (for p = 5: −3.86·10⁻⁴, −3.87·10⁻²). The zeros' distance from the line is proportional to √ε, so λ_min goes as the square of that distance, as KS-55 found for a zero planted off the line among the integers' zeros. Extrapolated, the tolerance 10⁻⁶ is reached near ε ≈ 3·10⁻⁹ to 6·10⁻⁹, a distance from the line of about 5·10⁻⁵.
- **The eigenvalues above 10⁻⁶ outnumber the zeros in the band by eight to ten.** Zeros just outside the band reach in through the finite window, as the pole did in KS-89. Not examined further.

## Correction, 2026-12-15

The first version of this page said that in the solved case the form is mostly empty and for the integers mostly full. That was wrong: KS-55's stored result has 19 of 177 eigenvalues above 10⁻⁶, fewer than any curve here. The third bullet of the reading was rewritten in a separate commit the same day.

## What this does not show

- Known theorems. The instrument confirms them; it does not explain them. The proof of Hasse's bound uses the geometry of the curve, which the instrument neither uses nor sees.
- That the instrument reads the solved case correctly says nothing about the integers. What differs is the pole (a comb against a density), the archimedean term, and the zeros being periodic and finite in kind against infinite and aperiodic; none of it is an argument.
- Small fields, genus one, one window, one band.

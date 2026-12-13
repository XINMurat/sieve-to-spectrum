# KS-57 results, 2026-12-13

The protocol `../ks57-protocol-2026-12-13.md` and the code were committed before the run (d1200b4). One run, a few minutes. Window L = log 14 (prime powers 2, 3, 4, 5, 7, 8, 9, 11, 13), even sector of dimension 27, frequencies up to 60. No zero of ζ enters the construction; the zeros used for comparison come from mpmath's `zetazero` at 60 digits.

| | Required | Result | |
|---|---|---|---|
| G | λ_min > 0, the same at 120 and 160 digits within 10⁻³ | 3.59·10⁻⁴⁷, relative difference 4·10⁻⁷⁵ | passed |
| R1 | a zero of ĝ within 10⁻⁶ of γ₁ | 4.1·10⁻⁴³ | held |
| R2 | γ₁ … γ₅ each within 10⁻³ | worst 1.6·10⁻³² | held |
| R3 | exactly 5 sign changes in (0.5, 35) | 5 | held |
| R4 | control (13 deleted): at most one of γ₁ … γ₅ within 10⁻³ | one (γ₁, 2.6·10⁻⁴) | held |
| R5 | double precision at least 10 times worse on γ₁ | 5.6·10⁻¹⁶ against 4.1·10⁻⁴³ | held |

Distance from each zero of ζ below 60 to the nearest zero of ĝ, arm M:

| γ | 14.13 | 21.02 | 25.01 | 30.42 | 32.94 | 37.59 | 40.92 | 43.33 | 48.01 | 49.77 | 52.97 | 56.45 | 59.35 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| error | 4·10⁻⁴³ | 1·10⁻³⁹ | 2·10⁻³⁷ | 5·10⁻³⁴ | 2·10⁻³² | 7·10⁻³⁰ | 2·10⁻²⁷ | 5·10⁻²⁶ | 1·10⁻²² | 2·10⁻²¹ | 2·10⁻¹⁹ | 1·10⁻¹⁶ | 1·10⁻¹³ |

## Reading

- **The reproduction works on this instrument.** From six primes, the pole and the archimedean term, the minimal eigenvector of the form has the first 13 zeros of ζ as the zeros of its transform, the first to 43 digits. The cited paper reports 2.5·10⁻⁵⁵ for the first zero with its own basis and size; ours is a smaller version of the same effect.
- **R3 held beyond what was asked.** ĝ has 13 sign changes in (0.5, 60), and ζ has 13 zeros there. It has those zeros and no others.
- **The control needs the missing prime.** With 13 deleted the form is no longer positive (λ_min = −0.0073), ĝ has 23 sign changes, and the errors on γ₁ … γ₅ are 2.6·10⁻⁴ to 2.2·10⁻². R4 held, but only just: one zero is still inside 10⁻³, and all five are inside 0.03. Deleting a prime degrades the reading by forty orders of magnitude; it does not scatter it.

## Post-hoc (not preregistered)

- **The spectrum falls by a factor of about 10⁵ per step:** 3.6·10⁻⁴⁷, 1.0·10⁻⁴⁰, 4.1·10⁻³⁵, 5.4·10⁻³⁰, …, 8.9·10⁻³, 0.24, 0.92. Fourteen of the 27 eigenvalues are below 0.3 and thirteen are of order 1 to 4. Thirteen is the number of zeros in the band. A geometric fall of this kind is what prolate functions give; the cited authors use them. Not tested here.
- **Double precision finds the zeros and adds false ones.** Arm F gives γ₁ to 6·10⁻¹⁶ and γ₁₃ to 4·10⁻⁷, but ĝ has 17 sign changes: four extra, at 1.19, 3.89, 8.61 and 22.66. The breaking point written in seed W2 ("the minimal vector is arbitrary in double precision") was half right: the zeros survive, the absence of other zeros does not.
- **The accuracy falls steadily with height,** about three orders of magnitude per zero, from 10⁻⁴³ at γ₁ to 10⁻¹³ at γ₁₃.

## What it does not show

- A reproduction of Connes–Consani–Moscovici (arXiv:2511.22755), at one window, one band and one basis. Nothing here is new.
- W4 stands. The result uses only the explicit formula. It reads the zeros from the form; it does not say why the form is positive.

## Added on 2026-12-13 (later): two corrections

- **A miscount.** "Fourteen of the 27 eigenvalues are below 0.3 and thirteen are of order 1 to 4" is wrong. The stored list has thirteen below 0.3, one at 0.92 and thirteen from 1.5 to 4.1.
- **"R3 held beyond what was asked" is an instance of a theorem.** That the transform of the minimal eigenvector has only real zeros follows, under its hypotheses, from Connes and van Suijlekom (arXiv:2511.23257). And the fall of the spectrum is studied, without a band limit, in X. Zhu, arXiv:2608.24827; see the note added to `../ks64-results/README.md`.

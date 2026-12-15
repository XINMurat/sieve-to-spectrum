# KS-74 results, 2026-12-14

Protocol: `../ks74-protocol-2026-12-14.md` (committed before the code, ca39547). Code: `code/tohum74_blok.py` (a2f4d96). One run. Window L = log 10⁶, band 40, as in KS-55 and KS-73.

**Outcome: both gates passed and all six predictions held. The 2.82 of KS-73 is the number of copies of the lag that fit in the window, not the powers of 101.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | false mass at 10 008 and 101 moved by 0.1 reproduce KS-73 | -0.0920781795 and -1.295604 | passed |
| G2 | unmoved form reproduces KS-55 to 10⁻⁹ | -1.651e-12 | passed |

## Measurements

The predicted cost is c(m)·w with c(m) = 2·cos(π/(m + 1)) and m = ⌊L/log x⌋ + 1; for a displacement, twice that.

**Arm F: a false mass at a number that is not a prime power (no powers anywhere in the form)**

| x | blocks m | weight w | λ_min | cost / w | predicted | ratio |
|---|---|---|---|---|---|---|
| 2002 | 2 | 0.1699 | -0.169899 | 1.0000 | 1.0000 | 1.00000 |
| 502 | 3 | 0.2775 | -0.392515 | 1.4142 | 1.4142 | 1.00000 |
| 202 | 3 | 0.3735 | -0.528192 | 1.4142 | 1.4142 | 1.00000 |
| 102 | 3 | 0.4579 | -0.647626 | 1.4142 | 1.4142 | 1.00000 |
| 62 | 4 | 0.5241 | -0.848087 | 1.6180 | 1.6180 | 1.00000 |
| 38 | 4 | 0.5901 | -0.954793 | 1.6180 | 1.6180 | 1.00000 |
| 22 | 5 | 0.6590 | -1.141443 | 1.7321 | 1.7321 | 1.00000 |
| 18 | 5 | 0.6813 | -1.179989 | 1.7321 | 1.7321 | 1.00000 |
| 12 | 6 | 0.7173 | -1.292585 | 1.8019 | 1.8019 | 1.00000 |

**Arm D: the first power of a true prime deleted, its higher powers left in place**

| x | blocks m | weight w | λ_min | cost / w | predicted | ratio |
|---|---|---|---|---|---|---|
| 2003 | 2 | 0.1699 | -0.169868 | 1.0000 | 1.0000 | 1.00000 |
| 499 | 3 | 0.2781 | -0.393313 | 1.4142 | 1.4142 | 1.00000 |
| 211 | 3 | 0.3684 | -0.521049 | 1.4142 | 1.4142 | 1.00000 |
| 101 | 3 | 0.4592 | -0.649437 | 1.4142 | 1.4142 | 1.00000 |
| 53 | 4 | 0.5454 | -0.882414 | 1.6180 | 1.6180 | 1.00000 |
| 37 | 4 | 0.5936 | -0.960516 | 1.6180 | 1.6180 | 1.00000 |

**Arm M: the first power of a true prime moved by 0.1**

| x | blocks m | weight w | λ_min | cost / w | predicted | ratio |
|---|---|---|---|---|---|---|
| 2003 | 2 | 0.1699 | -0.339568 | 1.9990 | 2.0000 | 0.99951 |
| 211 | 3 | 0.3684 | -1.035480 | 2.8105 | 2.8284 | 0.99365 |
| 53 | 4 | 0.5454 | -1.755715 | 3.2194 | 3.2361 | 0.99484 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | the false mass at 102 costs more than 1.3w | 1.4142w | held |
| P2 | no cost in F or D exceeds c(m)·w by more than 0.5 % | largest deviation from the bound 9.1e-12 | held |
| P3 | F within 3 % of c(m)·w for m = 2, 3, 4 | equal to five digits | held |
| P4 | the same for m = 5, 6 | equal to five digits | held |
| P5 | D within 3 % of c(m)·w | equal to five digits | held |
| P6 | M within 4 % of 2·c(m)·w | 0.9995, 0.9937, 0.9948 | held |

## Reading

- **Not the powers.** The mass put at 102 has no square or cube in the form and costs 1.4142 times its weight, the same factor as deleting the first power of 101 with its square and cube in place. The suspicion written on the KS-73 page is refuted.
- **The factor is 2·cos(π/(m + 1)),** where m is how many pieces a distance log x apart fit in the window: 1, √2, the golden ratio 1.618, √3, 1.802 for m = 2 … 6. Every one of the fifteen single-mass cases gives it to five digits.
- **Adding and deleting are mirror images at every m,** with or without higher powers present (arms F and D).
- **A displacement is a hole plus a false mass, a little short of the sum:** 99.4 to 99.95 % of twice the factor. 101 in KS-73 gave 2.8213 against 2.8284, the same shortfall.
- **This is a property of the window, not of 101.** A prime costs more than its weight when two or more copies of its lag fit in the window, and the excess is fixed by that count alone. In a longer window the same prime would have more blocks and a larger factor, tending to 2.

## Post-hoc observations

- **The bound is reached, not approached.** I gave P4 40 % because I expected the functions that reach the bound to leave the null directions of the true form at short lags. They do not, down to lag log 12 with six blocks. In this basis the true form is null, to the precision seen, on everything the chain argument needs. Not explained.
- **The agreement is too exact to be a measurement of anything about primes.** Fifteen cases equal to five digits means the number being read is the top eigenvalue of a chain of m sites, which is arithmetic-free. The run confirms the mechanism; it does not add evidence about the form.
- **KS-55 already had the word.** Its post-hoc note on deleting 101 at L = 6 says "half of 2 log p/√p, two blocks". The count of blocks was seen there for m = 2 and not carried to m = 3 when KS-73 was written.
- **The shortfall of a displacement** (0.05 %, 0.63 %, 0.52 %) is not monotone in m. Hole and false mass are 0.1 apart, and the two worst functions do not coincide exactly. Not analysed.

## What this does not show

- Nothing about why the form is positive, and nothing about the primes: a property of a finite window.
- The chain argument is a pencil derivation, confirmed here numerically at one window and one band. No literature search was made; a statement this simple about a truncated convolution is likely known.
- Author of both explanations, the protocol and the code is the same.

## Figure

`paper/fig/sekil_ks74.py` → `sekil-ks74-tr.png`, drawn from `results.json` without recomputing anything: a sketch of how many pieces a distance log x apart fit in the window; the measured cost against the number of blocks with the curve 2·cos(π/(m + 1)); and the two explanations' values for 102 beside the measured 102 and 101.

## Added on 2026-12-15: why the bound is reached

The first post-hoc observation above ("Not explained") was tested in KS-75. The functions that reach the bound are free on an interval of length ℓ = L − (m − 1)·log x, about 12.7·ℓ of them at this band, and the true form occupies about nineteen directions. The bound is reached once ℓ passes about 1 and missed below it; the shortest ℓ in this run was 1.39. See `../ks75-results/README.md`.


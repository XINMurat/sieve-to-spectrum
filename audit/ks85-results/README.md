# KS-85 results, 2026-12-15

Protocol: `../ks85-protocol-2026-12-15.md` (committed before the code). Code: `code/tohum85_farey.py`. One run.

**Outcome: three gates passed; P1, P2 and P3 held; P4 failed as written. The Farey fractions are spread as evenly as the hypothesis requires at these sizes, and prime and composite denominators carry the unevenness alike. P4 failed because of how I asked the question (a numerical tolerance), not because the count is wrong; see below.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | number of fractions equals Σ φ(q) | equal at all six orders | passed |
| G2 | Σ cos(2π r_j) equals the Mertens function | equal to 10⁻¹⁰ | passed |
| G3 | determinant of Redheffer's matrix equals M(n), n ≤ 200 | equal | passed |

## Farey fractions

| N | fractions | D1 = Σ\|δ\| | D1/√N | D2 = Σδ² | M(N) |
|---|---|---|---|---|---|
| 50 | 774 | 1.707 | 0.241 | 9.76e-03 | -3 |
| 100 | 3044 | 2.044 | 0.204 | 5.11e-03 | 1 |
| 200 | 12232 | 3.512 | 0.248 | 3.18e-03 | -8 |
| 500 | 76116 | 4.142 | 0.185 | 1.25e-03 | -6 |
| 1000 | 304192 | 5.167 | 0.163 | 6.39e-04 | 2 |
| 2000 | 1216588 | 6.763 | 0.151 | 3.28e-04 | 5 |

Slope of log D1 against log N: 0.373.

At N = 2000, fractions with denominator in (1000, 2000]: mean |δ| = 5.686e-06 over 200788 fractions with prime denominator, 5.958e-06 over 711608 with composite denominator; ratio 0.954.

## Redheffer's matrix

| n | eigenvalues within 10⁻⁶ of 1 | within 0.05 of 1 (post-hoc) | clearly different | n − ⌊log₂ n⌋ − 1 |
|---|---|---|---|---|
| 100 | 49 | 93 | 7 | 93 |
| 200 | 100 | 192 | 8 | 192 |

The eigenvalues clearly different from 1 at n = 100: +12.261, -7.330, +0.786+0.235i, +0.786-0.235i, +0.281+0.421i, +0.281-0.421i, -0.065.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | slope of log D1 against log N between 0.3 and 0.7 | 0.373 | held |
| P2 | D1/√N within a factor 3 over the six orders | 1.64 | held |
| P3 | prime and composite denominators within 20 % | ratio 0.954 | held |
| P4 | eigenvalues equal to 1 (to 10⁻⁶): n − ⌊log₂ n⌋ − 1 | 49 and 100, against 93 and 192 | **failed** |

## Reading

- **The fractions are evenly spread, to the extent the hypothesis asks.** The total deviation grows more slowly than √N here (slope 0.37; D1/√N falls from 0.24 to 0.15). Six orders up to 2000 cannot fix an exponent; nothing is above one half.
- **The fractions know the Möbius function exactly.** Summing cos(2π·r) over all fractions of order N gives the Mertens function to ten decimals. The evenness of the fractions and the bookkeeping of the sieve are the same object seen twice; KS-84 found the sieve's coefficients from a third side.
- **Prime and composite denominators carry the unevenness alike** (ratio 0.95). Splitting the fractions by the kind of denominator does not give a handle.

## Post-hoc observations

- **Why P4 failed.** Redheffer's matrix has the eigenvalue 1 with a large multiplicity but few independent eigenvectors. A numerical eigenvalue routine then returns a cloud of values around 1, spread as far as 10⁻³, and a test "within 10⁻⁶" counts only about half of them. Counting within 0.05 instead gives 93 and 192, which is n − ⌊log₂ n⌋ − 1 at both sizes; the eigenvalues clearly different from 1 number 7 and 8. So the remembered statement agrees with the computation and my threshold was wrong for this matrix. The prediction stays failed as written; the tolerance of 0.05 was chosen after seeing the output.
- **Two of the clearly different eigenvalues are large and real** (12.3 and −7.3 at n = 100, near ±√n), and the rest are small. The Mertens function, as the determinant, is the product of these few numbers.
- **The slope is below one half.** That is not evidence of anything better than the hypothesis; small orders and the slowly varying factors expected in D1 can easily produce it.

## What this does not show

- Orders up to 2000 and matrices up to 200.
- The Franel–Landau theorem, the cosine identity and Redheffer's determinant are from memory; the last two were confirmed numerically here, the first was not tested and cannot be at finite size.
- Equivalents of the hypothesis at small size cannot support or weaken it.

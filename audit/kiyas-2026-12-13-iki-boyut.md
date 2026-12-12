# Kıyas seeds: two-dimensional statistics of the table (2026-12-13)

## Problem in one sentence

Every recent measurement (KS-40 to KS-50) projected the table onto one line: the value n = ij, the sum s = i + j, or one triple at a time. A missing product Spec ℤ × Spec ℤ could only show in statistics that keep both coordinates. Which two-dimensional statistics are not a one-dimensional object in disguise?

## Note made before generating

KS-27, KS-29 and KS-31 already used two-dimensional matrices (1_{a+b prime}, Dirichlet sections). But each was read through the spectrum of one operator, which is a one-dimensional reduction. The test for every seed below is: can it be rewritten as a one-variable integral or sum?

## Z1 [H-aday]: the triple Möbius correlation against random multiplicative functions (O1, with a control)

- **Statistic.** T(N) = Σ_{a + b = c ≤ N} μ(a)μ(b)μ(c). It needs both fibers at once: μ is multiplicative in each term, and the terms are tied additively. It can be computed for N ≤ 10⁷ by FFT convolution.
- **Claim.**
  - It is known that T(N) = o(N²), by the circle method together with Davenport's minor-arc bound for μ.
  - The open question is the size. Square-root cancellation would give |T(N)| ≈ N^{1+ε}, like a sum of about N² random signs with N-scale correlations.
  - Seed: |T(N)| grows like N^α with α the same as for Rademacher random multiplicative functions f (where f(p) = ±1 at random), within the control band. If ℤ is "random" on the joint statistic, its exponent matches. If the missing structure acts on the joint statistic, it may show as an α outside the band.
- **Illet.** The Möbius randomness heuristic (Sarnak, Chowla) applied to a statistic that couples both operations.
- **Breaking point.** Z4 says T reduces to a one-dimensional integral. Then Z1 measures nothing that Mertens does not.
- **Cheapest refutation.** N up to 10⁷, 50 random multiplicative functions as control, α fitted over N = 10⁴…10⁷.
- **Prior art.** Davenport 1937; Vinogradov's ternary method; Chowla's conjecture; Tao (logarithmic Chowla, 2016); Harper (random multiplicative functions, from memory, not verified). Not searched for this exact sum.
- **Arbiter.** runtime.

## Z2 [H-aday]: the affine graph x ↦ x + 1, 2x, 3x mod P (O3; both operations as one group)

- **Statistic.** On ℤ/P, the Schreier graph of the maps x ↦ x ± 1, x ↦ 2^{±1}x and x ↦ 3^{±1}x. This puts both operations in one object, the affine group. Its spectral gap 1 − λ₂ measures how strongly addition and multiplication mix.
- **Claim.** The gap stays bounded below across primes P ≤ 5000, apart from primes where 2 and 3 have small multiplicative order. A random 6-regular graph on P vertices is the control.
- **Illet.** Sum-product phenomenon: addition and multiplication cannot both preserve small structure (Bourgain–Katz–Tao 2004). Expansion in affine and linear groups (Bourgain–Gamburd 2008).
- **Breaking point.** If the gap tracks ord_P(2) and ord_P(3) alone, the "mixing" is one-dimensional, the multiplicative order on one line.
- **Cheapest refutation.** Sparse eigenvalues for all primes P ≤ 5000. Then regress the gap on log ord_P(2) and log ord_P(3).
- **Prior art.** Bourgain–Katz–Tao 2004; Bourgain–Gamburd 2008; the literature on expansion of x ↦ x + 1, x ↦ 2x mod p. All from memory, not searched. No originality claim; the question is how the table's two operations mix.
- **Arbiter.** runtime.

## Z3 [S]: the two-dimensional object already exists: the Bost–Connes system (O2)

- **Claim.** The Hecke algebra of the ax + b group over ℚ, relative to ℤ, gives a quantum statistical system whose partition function is exactly ζ(β), with a phase transition at β = 1 (Bost–Connes 1995). This is the table's two operations in one object, with ζ as output. What it lacks is the positivity that would place the zeros.
- **Test.** None cheap. It is a theorem. [S], recorded as the nearest prior art to "the 2D table".

## Z4 [S], against Z1 (O6): additive 2D sums are 1D in disguise

- **Claim.** T(N) = ∫₀¹ S(α)² S(−α) dα, where S(α) = Σ μ(n)e(nα). Every sum over a + b = c built from linear forms reduces to one-variable exponential sums. This is the circle method. So "2D" statistics made of linear constraints do not leave the one-dimensional world. A genuinely 2D statistic would need a non-linear coupling of i and j, such as ij = n and i + j = s at once. That is the conic t² − st + n with discriminant s² − 4n.
- **Consequence.** Z1 can at best show that the joint statistic is "random". It cannot show a second dimension. Its value is as a control on Z2, and as a check that the 2D/1D distinction is real.

## Discards

- **A Hodge-index analogue (Gram matrix of fiber families under cell intersection).** No illet. Self-intersection needs a way to move a fiber, and the table has none.
- **Counting cells where M_n meets A_s.** This is the discriminant being a square, which is just the cells themselves, so it is trivial.
- **2D Fourier transform of the prime indicator.** Already KS-27 territory, and a 1D reduction (Z4).

## Symmetry

Z4 cuts against the whole batch. Z2 can also come out one-dimensional (the gap explained by orders alone).

## Pair pass

| Pair | Relation |
|---|---|
| Z1–Z4 | contradicts (Z4 says Z1 is 1D). The cheapest discriminating test is Z1's α against both the random multiplicative control and the Mertens exponent. |
| Z1–Z2 | independent |
| Z2–Z3 | shared_illet (both use the ax + b group) |
| Z3–Z4 | independent |

4 seeds, about 2.5 independent bets. Two are [H-aday] (Z1, Z2).

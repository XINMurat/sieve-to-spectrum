# Kıyas seeds: measuring the positivity itself (2026-12-13)

## Problem in one sentence

KS-51 to KS-54 narrowed the missing dimension to one thing: a positivity that would do for the Riemann zeros what self-adjointness does for the cusp forms. Every instrument so far read the zeros (KS-28, KS-43, KS-53) and none measured that positivity. Can it be measured from the prime side, with controls that lack it?

## Inputs

- H3 (`kiyas-2026-12-13-eksik-h1.md`): the operator is known (translation in u = log n); the inner product is missing. That is Weil positivity.
- KS-54: the positive structure of the modular surface holds the cusp forms on Re s = ½ and does not hold the Riemann zeros.
- KS-27, 29, 30, 31, 33: coarse statistics do not tell the true primes from random models. KS-43 and KS-49 are the two results that survived a matched control.
- KS-28: a planted off-line zero (β = 0.6) is the project's sensitivity control.
- Operators used: O7 (substrate swap: from reading zeros to reading the sign of a quadratic form), O4 (limiting case: delete one prime, displace one zero by δ → 0), O1 (transfer from the cut-off cusp), O2 (inversion, for the seed against).

## Prior art (searched 2026-12-13; read from search summaries and abstracts only, not from the papers)

- Weil's criterion: RH holds if and only if the quadratic form of the explicit formula is positive semidefinite. Stated in this form in Bombieri, *Remarks on Weil's quadratic functional in the theory of prime numbers I*, Rend. Lincei 11 (2000) 183–233.
- Yoshida, *On Hermitian forms attached to zeta functions*, Adv. Stud. Pure Math. 21 (1992): the form is positive definite for test functions of small enough support. A later preprint gives the range as support length ≤ log 2; not checked against the original.
- Connes–Consani, *Weil positivity and trace formula, the archimedean place*, arXiv:2006.13771 (Selecta Math. 2021): the single archimedean place, prolate functions, Toeplitz matrices.
- Connes–Consani, *Spectral triples and ζ-cycles*, arXiv:2106.01715: very small eigenvalues of the form restricted to a fixed interval, linked to the zeros.
- Connes–Consani–Moscovici, *Zeta spectral triples*, arXiv:2511.22755: from the Euler factors of the primes ≤ 13 alone, the minimal eigenvector of the restricted form gives the first 50 zeros (their stated errors: 2.5·10⁻⁵⁵ for the first, about 10⁻³ for the fiftieth).
- Hejhal (1990) and Lagarias–Suzuki, arXiv:math/0412039 (J. Number Theory 118 (2006)): the constant term a₀(y, s) of the Eisenstein series has all its zeros on Re s = ½ for y ≥ 1, apart from at most two real ones.
- Colin de Verdière's pseudo-Laplacian: searched, nothing returned. Still cited from memory only.
- Not searched: the specific control arms of W1 (deleting one prime, Cramér primes). No originality is claimed for any seed.

## W1 [H-aday]: the Weil form sees each prime and each off-line zero, at a rate that can be predicted (O7 + O4)

- **Claim.** Build the Weil form on test functions supported in a window of length L in u, from the primes ≤ e^L, the pole and the archimedean term. Then:
  - with the true primes its smallest eigenvalue is ≥ 0 within numerical tolerance;
  - deleting one prime p makes it negative once L exceeds log p by a margin, by an amount fixed by p alone (the minimum of 2 log p · Re Σ_k p^{−k/2} e^{ikt log p} over t, cut by the window);
  - planting a zero quartet at distance δ from the line makes it negative by about c·δ²L³;
  - Cramér primes make it strongly negative at every L.
- **Illet.** For g supported in the window, the form equals Σ_γ ĝ(γ)·conj ĝ(γ̄). It is a sum of squares exactly when every γ is real. So the sign of the form is the position of the zeros, read without locating any zero. A deleted prime adds zeros on Re s = 0. A planted quartet adds an indefinite rank-2 term whose negative part is δ²|∫u h|².
- **Breaking point.**
  - For the true primes the result is forced by the numerical verification of RH; unknown zeros lie too high to matter at these L. That arm calibrates the instrument and is not a prediction about nature.
  - Positivity at finite L is necessary for RH, not sufficient.
  - In double precision the smallest eigenvalue of the true form is below rounding, so only its sign within a tolerance is read.
- **Cheapest refutation.** Seconds: primes to 10⁶, a cosine-windowed Fourier basis with frequencies up to 40, L from 0.6 to log 10⁶.
- **Capacity control (A2).** No capacity is added. Every arm uses the same basis, the same L and the same tolerance.
- **Calibration (A3).** The tolerance comes from this instrument: the prime-side matrix must equal the zero-side matrix built from the first 400 zeros. If it does not, no arm is read.
- **Arbiter.** runtime.
- **Base rate (AD6).** Of the project's attempts to separate the true primes from random models with one statistic, most failed (KS-27, 29, 30, 31, 33) and two held (KS-43, KS-49). That base does not apply here: the sign of the Weil form separates them by theorem. The uncertain parts are the three magnitudes (deleted prime, δ²L³ law, the L at which each effect appears).

## W2 [S]: the minimal eigenvector of the form has the zeros as its zeros (reproduction)

- **Claim.** The eigenvector of the smallest eigenvalue of W1's form, Fourier transformed, vanishes close to γ₁, γ₂, …, from a handful of primes.
- **Illet.** λ_min = Σ_γ |ĝ(γ)|² for a real even g. A tiny λ_min forces ĝ to be tiny at every zero in the band.
- **Breaking point.** In double precision the near-null space has many dimensions and the "minimal" vector is arbitrary inside it. The test needs multiprecision arithmetic.
- **Prior art.** This is the result of Connes–Consani–Moscovici (arXiv:2511.22755), far beyond what we could add. A run would be a reproduction.
- **Tier.** [S]: occupied by prior art; kept as a possible figure, not as a hypothesis.

## W3 [S], demonstration: closing the cusp puts the wrong zeros on the line (O1)

- **Claim.** Cutting the cusp of the modular surface at height y gives a self-adjoint problem. The zeros it places on Re s = ½ are those of a₀(y, s) = ξ(2s)y^s + ξ(2s − 1)y^{1−s}. They move with y and are not γ/2.
- **Illet.** KS-54's missing step is "carry the resonances into the discrete spectrum". The cut-off does carry something there, and what it carries can be computed.
- **Breaking point.** A theorem (Hejhal 1990; Lagarias–Suzuki 2006). The link to the pseudo-Laplacian is from memory.
- **Test.** Minutes with mpmath. A demonstration in the sense of KS-52 and KS-53, not a test.

## W4 [S], against the reading (O2): positivity is not evidence of a second dimension

- **Claim.** The form is positive for any system whose zeros are real: Dirichlet L-functions, or an artificial set of real frequencies. So W1 holding says "the zeros are on the line as far as this window sees", which was known. It cannot tell a geometric origin of positivity (a surface, an H¹) from zeros that merely sit on the line.
- **Illet.** The identity in W1's illet uses only the explicit formula.
- **Test.** None that W1 does not already contain. [S].

## Discards

- **Elliptic-curve calibration of the form** (proposed in conversation before these seeds). The Toeplitz matrix of c(m) = (q^m + 1 − N_m)q^{−m/2} is positive with rank 2g, but our N_m come from α itself, so the check is circular, and it runs through different code from the ℤ instrument. Replaced by the zero-side gate of W1.
- **Li coefficients.** Already discarded in `kiyas-2026-12-13-eksik-h1.md`: done extensively.
- **Reading the exponent 3 of δ²L³ as a dimension.** It is the second moment of u over a window. Discarded in advance (AD1), after e, π and −½.
- **A Hodge-index style Gram matrix on the table.** Already discarded in `kiyas-2026-12-13-iki-boyut.md`.

## Symmetry

W4 cuts against the reading. W1 can fail in an informative way too: if deleting a prime near e^L does not turn the form negative, positivity at window L is blind to the primes near its edge.

## Pair pass

| Pair | Relation |
|---|---|
| W1–W2 | shared_illet (the same form; W2 reads its null vector, W1 its sign) |
| W1–W3 | independent |
| W1–W4 | W4 limits what W1 can mean; no experiment separates them |
| W2–W3 | independent |
| W2–W4 | independent |
| W3–W4 | same direction (both say positivity alone does not locate the Riemann zeros) |

4 seeds, about 2 independent bets. One is [H-aday] (W1), preregistered as KS-55.

Sources: https://arxiv.org/abs/2006.13771 · https://arxiv.org/abs/2106.01715 · https://arxiv.org/abs/2511.22755 · https://arxiv.org/abs/math/0412039 · https://eudml.org/doc/252338

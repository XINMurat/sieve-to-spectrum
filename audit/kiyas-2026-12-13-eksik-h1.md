# Kıyas seeds: the missing H¹, the space the explicit formula would be a trace on (2026-12-13)

## Problem in one sentence

Every object we built from the table is on the counting layer: primes, ψ, Mertens and Björner's holes, all growing with n. Over function fields the zeros live one layer up, on a fixed space H¹ on which Frobenius acts. The question is whether the "missing dimension = missing H¹" reading can be turned into a test, or whether it is empty.

## Inputs

- KS-28 and KS-39: the shift operator reads the zeros as frequencies; γ₄ has a floor of about 0.02.
- D2 and KS-40: operators compatible with the filtration are triangular with a free spectrum; ×p is translation by log p.
- KS-41: over a curve, α enters the holes only through counts, and Frobenius acts trivially on them.
- KS-31: tables built from random Beurling primes cannot be told apart from the true one at table level.
- Lefschetz: N_m = q^m + 1 − tr(F^m | H¹).
- Operators used: O1 (transfer to function fields), O3 (change of coordinate, rank in place of counts), O6 (inversion), O2 (limiting case).

## Gate for everything below (calibration, not a seed)

Over a curve of genus g, the sequence N_m (m = 1, 2, …) satisfies a linear recurrence of order 2g + 2, because the zeta function is rational (Dwork, Weil). So its Hankel matrix has exact rank 2g + 2, whatever the length. **A fixed space shows up as a Hankel rank that does not grow.** Check this for E1, E2 (g = 1, rank 4) and for one genus-2 curve (rank 6). It is classical, and it calibrates the instrument.

## H1 [H-aday]: the fixed layer shows as rank saturation; Cramér primes do not saturate (O3 + O1)

- **Claim.** Take y(u) = (ψ(e^u) − e^u)e^{−u/2} with KS-28's Δu fixed. Over a band of frequencies |γ| ≤ T, the zeros contribute 2N(T) exponentials, a number independent of how far in n we go.
  - So the numerical rank of the band-limited Hankel matrix, counted above a noise floor calibrated on a surrogate, **saturates** as the window end X grows from 10⁵ to 10⁸.
  - For the Cramér model (random primes with probability 1/log n), the same quantity **does not saturate.** Its fluctuation has no fixed line spectrum.
- **Illet.** The gate: a fixed space with a linear operator means finite Hankel rank. On the zero side ℤ behaves like a fixed space per band. The counting layer (Björner) grows.
- **Breaking point.** Band-limiting and the noise floor set the rank. If the floor is chosen after seeing the data, the test is threshold shopping. So the floor is fixed beforehand from the Cramér arm at X = 10⁵.
- **Cheapest refutation.** X ∈ {10⁵, 10⁶, 10⁷, 10⁸}, band T = 60, the same Δu, Cramér with 20 seeds. Minutes.
- **Capacity control (A2).** A longer window means more data, which by itself raises the measured rank. The Cramér arm is the matched control: same length, same Δu, same filter.
- **Prior art.** Prony/ESPRIT model-order estimation (signal processing, standard). The explicit formula (Riemann–von Mangoldt). The Cramér model (1936). Weil/Dwork rationality for the gate. Not searched for this exact comparison. No originality claim. It checks whether "fixed layer" has a measurable signature on our data.
- **Arbiter.** runtime.
- **Base rate (AD6).** The answer is almost forced by the explicit formula. The informative part is whether the instrument sees it at these X. The KS-39 floor warns that it may not.

## H2 [S], against the reading (O6): "trace shape" does not single out ℤ

- **Claim.** Beurling generalized prime systems also have explicit formulas: sums over primes equal sums over the zeros of their zeta. Some of them violate RH (Diamond–Montgomery–Vorhauer 2006, cited from memory). So "the explicit formula is a trace" holds for systems with no positivity. The missing H¹ for ℤ cannot be characterised by trace shape. It must carry what Beurling systems lack: a positivity, the role the Hodge index theorem plays for C × C.
- **Illet.** The explicit formula needs only an Euler product and analytic continuation, not geometry.
- **Breaking point.** If Beurling zeta functions with off-line zeros failed to give a well-defined trace form, the argument would weaken.
- **Test.** No cheap one: building a Beurling system with a controlled off-line zero is the DMV construction, which is not cheap. [S].

## H3 [S]: the operator is known; the space and its inner product are missing (O2, limiting case)

- **Claim.** In u = log n, the infinitesimal generator of the ×p translations is d/du. On the span of the translates of y it already has the zeros as eigenvalues (KS-28 measured this, up to the floor). What is missing is not an operator. It is a Hilbert space structure on which this generator is self-adjoint, so that the eigenvalues are forced onto the line. That is Weil positivity.
- **Illet.** Over 𝔽_q, Frobenius is known and the positivity comes from the surface. Over ℤ, the translations are known and the positivity is missing.
- **Prior art.** Deninger, ICM 1998 (primes as closed orbits of length log p of a flow; zeros as the spectrum of its generator on H¹). Connes' trace formula and positivity programme. Weil 1952 explicit-formula criterion. All cited from memory. This is a restatement of known programmes in our terms, not new.
- **Test.** None that is not RH itself. [S].

## Discards

- **The Li coefficients as a test of positivity.** Computable from the prime side, but done extensively (Li 1997; Keiper; Maślanka). Running them would reproduce known numbers. Rejected as having no new information.
- **"Björner's holes are H¹".** Already rejected (KS-41: they grow, nothing acts on them). [GB] relative of D2.
- **"Frobenius = ×2".** No illet (seed file `kiyas-2026-12-13-delik-operatoru.md`).

## Symmetry

H2 cuts against the reading. H1 can come out against it too: if real data do not saturate at these X, the fixed layer is invisible to our instruments.

## Pair pass

| Pair | Relation |
|---|---|
| H1–H2 | independent (H2 has no test) |
| H1–H3 | shared_illet (both read zeros as a fixed spectrum of the shift); H1 tests only the finite-rank face |
| H2–H3 | same direction (both say positivity is what is missing) |

3 seeds, about 2 independent bets. One is [H-aday] (H1).

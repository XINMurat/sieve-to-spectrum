# Kıyas seeds: primes and holes, the Björner complex (2026-12-13)

## Problem in one sentence

Can "primes are the gaps of the multiplication table" be read topologically, as holes of a space, in a way that touches the zeros of ζ?

## Source (verified 2026-12-13)

Anders Björner, "A cell complex in number theory", Adv. in Appl. Math. (online 20 Oct 2010), doi:10.1016/j.aam.2010.09.007; arXiv:1101.5704. Only the abstract was read, not the full text. What the abstract states:

- Δ_n is the simplicial complex of squarefree integers ≤ n, ordered by divisibility (vertices = primes ≤ n). Its Euler characteristic is the Mertens function M(n), up to the sign convention.
- Δ_n has the homotopy type of a wedge of spheres. Σ_k b_k(Δ_n) = 2n/π² + O(n^θ) for every θ > 17/54.
- A CW extension tΔ_n has one cell for every integer ≤ n. Its Euler characteristic is the summatory Liouville function L(n). It is also a wedge of spheres, with Σ_k b_k = n/3 + O(n^θ), θ > 22/27.
- The sphere dimensions and the individual b_k are not given in the abstract. The paper studies them, so **any claim about b_k is prior art until the full text is read** (step 0 of any protocol).

## What this already says (no experiment needed)

- The holes are huge in number (≈ 2n/π²) but cancel almost perfectly: their alternating count is M(n), which is O(n^{1/2+ε}) exactly when RH holds.
- So RH is a statement about the **balance of even- and odd-dimensional holes**, not about their number.
- The primes are vertices, not holes. Holes come from squarefree combinations of primes.

## T1 [S, H-aday after step 0]: the zero waves live in each dimension separately

- **Claim.** Write b_k(n) = main term + fluctuation. For fixed small k, the fluctuation in u = log n carries the explicit-formula waves e^{iγu} (as KS-18 found for ψ), not only their alternating sum.
- **Illet.** If b_k counts numbers with a fixed number of prime factors (as the counting of squarefree faces suggests), then b_k is a Landau-type count π_k(n). Such counts have explicit formulas whose oscillation comes from the zeros of ζ.
- **Breaking point.** If b_k is not such a count (Morse matching can mix k), the waves may appear only in χ.
- **Cheapest refutation.** Step 0: read Björner's full text for the formula of b_k. If there is no formula: compute b_k(Δ_n) by GF(2) rank (a wedge of spheres has torsion-free homology, so mod-2 ranks give the Betti numbers) for n ≤ 2·10⁴, and search the fluctuation of b_1, b_2 for a peak at γ₁ = 14.13 against shuffled controls.
- **Prior art.** Björner 2011 (direct). Landau's π_k(n). Not searched further. **No originality claim.**
- **Arbiter.** runtime.
- **Tier.** [S] until step 0 is done.

## T2 [S], symmetric: the holes carry nothing beyond M(n)

- **Claim.** The homology of Δ_n is a repackaging. Every zero signal is already in M(n), and the dimension split adds no spectral information.
- **Cheapest refutation.** Same test as T1. **T1 and T2 contradict each other; one test decides.**

## Discards

- **"Primes are holes."** No illet: in Δ_n primes are vertices. A single missing point is not a hole.
- **Persistent homology of the primes.** Not searched. No illet was found beyond "point cloud".
- **Rédei symbol = Borromean rings (Morishita).** This is a real dictionary, but it touches the multiplicative side only through quadratic residues. There is no test that connects it to our fibers.

## Pair pass

T1 and T2 contradict each other. One test decides both, so they are 1 independent bet.

## Base rate (AD6)

Björner already wrote about the individual b_k. The honest expectation is that the answer is in the paper, and the seed reduces to reading it.

## Step 0 done (2026-12-13): full text read; T1 and T2 closed by prior art

Björner's full text was read: sections 1–5 verbatim (ar5iv), the rest of section 6 only as a summary.

- **Theorem 3.1.** Δ_n is shifted. Its reduced Betti number β_k is the number of **odd squarefree b with n/2 < b ≤ n and k+1 prime factors**.
  - We checked this independently by GF(2) homology (`code/kontrol_bjorner_betti.py`) at n = 30, 100, 211, 500 and 1000. It matched exactly in every case.
- **Theorem 3.6.** For fixed k, β_k ~ (n/(2 log n))·(log log n)^k/k!, a Landau count.
- **Theorem 5.4 / Cor. 5.5.** tΔ_n is a wedge of suspensions of the Δ_{n/r²}.
- **The paper's own reading.** The Betti results do not shed new light on M(n). It suggests "deeper topological invariants" might.

**T1.** It is closed by prior art, not by a test. β_k is a Landau-type count in a dyadic window, and the error terms of such counts are known to carry the zeros of ζ (Selberg–Delange). So the waves are there by known theory. The topology adds nothing beyond the count.

**T2.** Refuted as stated. The dimension split carries more than M(n): it carries each Landau count. But that extra information is classical, not topological.

**Remaining direction [S].** Björner's "deeper invariants" means something that acts on the holes, such as an operator whose eigenvalues would be the γ. This is a topological form of Hilbert–Pólya. No test can be designed for it, so it stays [S].

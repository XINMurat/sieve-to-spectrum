# Kıyas seeds: an operator on the holes (2026-12-13)

## Problem in one sentence

Björner's complex Δ_n has exactly counted holes, but nothing acts on them. The open problem is whether some natural operator acts on them, as Frobenius acts on H¹ of a curve, with eigenvalues tied to the zeros γ.

## Inputs

- **Björner, Theorem 3.1** (verified independently by us at n ≤ 1000): β_k(Δ_n) counts the odd squarefree b with n/2 < b ≤ n and k+1 prime factors.
- **Weil.** The zeros of a curve's zeta function are the Frobenius eigenvalues on H¹.
- **KS-37/38.** Over 𝔽₂[t] the place ∞ is a prime like any other, and the far branch is closed.
- **KS-28/39.** A shift operator in u = log n reads the zeros from ψ; γ₄ has a floor of about 0.02.
- **Operators used** (from `operators.md`): O1 transfer across domains, O3 change of coordinate, O6 inversion (symmetric), O2 limiting case.

## D1 [H-aday]: in log n, the holes live in a window of fixed width log 2 (O3: coordinate change)

- **Claim.** Filter by n (Δ_n ⊂ Δ_{n+1}) and compute persistent homology over GF(2). Every bar is exactly [b, 2b) for an odd squarefree b, in dimension ω(b) − 1. In u = log n, every hole lives exactly log 2.
- **Consequence if it holds.** β_k(e^u) is the prime-factor counting measure convolved with a box of width log 2. The zero wave e^{iγu} then enters β_k multiplied by the window factor (1 − 2^{−ρ})/ρ. This factor never vanishes, because Re ρ > 0. So the holes carry every zero, damped by a fixed known factor.
- **Illet.** Shiftedness: 2 is the smallest prime, and multiplying by it is the move that kills a hole.
- **Breaking point.** Theorem 3.1 fixes only the counts. Persistence pairing (the elder rule) could pair births and deaths differently while the counts still agree.
- **Cheapest refutation.** Persistence over GF(2) for n ≤ 3000. Compare the bar set to {[b, 2b)}. Seconds to minutes.
- **Prior art.** Björner 2011 (counts only). One web search (2026-12-13) found no barcode computation for this complex. Not searched further. No originality claim beyond "not found".
- **Arbiter.** runtime.

## D2 [S], against D1's promise (O6 inversion): a filtration-compatible operator has no forced spectrum

- **Claim.** If D1 holds, the persistence module is a direct sum of interval modules [b, 2b). Its endomorphisms are determined by which bars overlap. So any operator that commutes with the inclusions Δ_n → Δ_m has a spectrum chosen freely, one scalar per bar, up to the maps between bars. Nothing forces γ. The Hilbert–Pólya operator, if it exists, cannot be built from the filtration alone; it needs outside structure (the role Frobenius plays over 𝔽_q).
- **Illet.** Interval decomposition (the structure theorem of persistence) and the Hom between intervals.
- **Breaking point.** Operators that do not commute with the inclusions (for example multiplication by 2, which moves b to 2b and leaves the odd set) escape the argument.
- **Cheapest refutation.** This is a derivation, not an experiment. It is checked by writing out Hom([a, 2a), [c, 2c)). Tier [S] until written out.

## D3 [H-aday]: over a curve of genus g > 0, Björner's Euler characteristic reads Weil's holes (O1: transfer to function fields)

- **Claim.** Over a function field, build Björner's complex from squarefree effective divisors of degree ≤ D, with prime divisors as vertices.
  - On 𝔽_q[t] (the affine line, genus 0) its Euler characteristic is eventually constant. Σ_{deg f = d} μ(f) = 0 for d ≥ 2.
  - On an elliptic curve E/𝔽_q (genus 1) it oscillates like Re(α^D), where α is the Frobenius eigenvalue on H¹(E), |α| = √q.
  - So the Björner holes see Weil's holes only through χ, exactly as over ℤ they see the zeros only through M(n).
- **Illet.** 1/Z(T) generates the Möbius sums. For E, Z(T) = (1 − aT + qT²)/((1 − T)(1 − qT)), and its numerator is the characteristic polynomial of Frobenius on H¹.
- **Breaking point.** χ is an identity. The real question is whether individual β_k also carry α, the analogue of D1. If they carry α only through χ, D3 confirms D2.
- **Cheapest refutation.** E: y² + y = x³ + x over 𝔽₂ (or any curve with a ≠ 0). Prime divisor counts come from Z(T). Build the complex up to D ≈ 10, compute β_k by GF(2) rank, and fit χ(D) and β_k(D) against q^{D/2}·Re(α^D).
- **Prior art.** The Mertens function over function fields: Cha (2008, on the Mertens conjecture over 𝔽_q[t] and curves), from memory, not verified. Björner's complex has not been seen over function fields (not searched). The χ statement is classical, so the claim is in the β_k part.
- **Arbiter.** runtime.

## D4 [S] (O2 limiting case): the Liouville complex as the topology of ζ(2s)/ζ(s)

- **Claim.** Björner's Theorem 5.4, tΔ_n ≃ ⋁_r susp^{2Ω(r)} Δ_{n/r²}, realises the Dirichlet identity λ = μ * 1_{squares} as a wedge of suspensions. This suggests a dictionary in which Dirichlet convolution becomes wedge plus suspension, and Euler products become something like joins.
- **Breaking point.** Weights such as log p (Λ) are not signs, so χ cannot see them. The explicit formula for ψ has no topological counterpart here.
- **Test.** None designable now. [S].

## Discards

- **"Multiplying by 2 is the Frobenius."** No illet: Frobenius fixes a field, whereas multiplying by 2 moves b out of the odd set. This is a surface analogy, recorded only as D2's breaking point.
- **Hole count ≈ 2n/π² as a "dimension of H¹".** H¹ of a curve has fixed dimension 2g, while Björner's hole count grows with n. Weil's holes are finitely many and acted on; Björner's are infinitely many and not acted on. Rejected as an equivalence.
- **Persistent homology of the prime point cloud.** No illet. [GB]-adjacent to surface resonance.
- **A KS-28 shift operator on H_k.** The shift acts on the signal y(u), not on homology classes. Without a chain map, no illet.

## Symmetry

D2 cuts against the program. D3 may confirm D2, which also cuts against it.

## Pair pass

| Pair | Relation |
|---|---|
| D1–D2 | depends_on (D2 assumes D1's interval structure) |
| D1–D3 | independent (different base) |
| D2–D3 | same direction (D3's β_k test can confirm D2) |
| D1–D4, D2–D4, D3–D4 | independent |

4 seeds, about 3 independent bets. Two are [H-aday] (D1, D3).

## Base rate (AD6)

- D1 is a structural prediction from shiftedness. The honest expectation is that it holds.
- D3's χ part is an identity. The β_k part is open, and a coin flip.

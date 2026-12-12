# D2 written out: operators on Björner's persistence module (2026-12-13)

Seed D2 in `audit/kiyas-2026-12-13-delik-operatoru.md`. It rests on KS-40: every bar is [b, 2b) for an odd squarefree b ≥ 1, in dimension ω(b) − 1. Coefficients are a field k. Over GF(2) this is what KS-40 measured. Over ℚ or ℂ the barcode is the same, because Δ_n is a wedge of spheres with torsion-free homology. The persistence pairing over ℚ was not computed separately; this is a stated assumption.

## 1. The module

V_n = H̃_*(Δ_n; k) with the inclusion maps V_n → V_m (n ≤ m). By KS-40 and the structure theorem of persistence:

V ≅ ⊕_b I[b, 2b), where b runs over the odd squarefree numbers, graded by ω(b) − 1.

Here I[s, t) is k at levels s ≤ n < t, with identity maps inside and zero outside.

## 2. Maps between two bars

For interval modules over a totally ordered index set (standard; e.g. Bauer–Lesnick 2015):

Hom(I[a, a'), I[c, c')) = k if c ≤ a < c' ≤ a', and 0 otherwise.

A map can only push a bar to one that was born no later and dies no later. With a' = 2a and c' = 2c this becomes:

**Hom(bar a, bar c) ≠ 0 ⇔ a/2 < c ≤ a**, and a filtration-compatible operator of degree 0 also needs ω(a) = ω(c).

## 3. Endomorphisms are triangular

Order the bars by birth b. By §2, an endomorphism φ of V has a nonzero entry from bar a to bar c only when c ≤ a. So φ is triangular in this order. Its diagonal entries are arbitrary scalars λ_b ∈ End(I[b, 2b)) = k, one per bar and independent of each other.

On the finite-dimensional space V_n, φ_n is triangular too, so its eigenvalues are exactly {λ_b : n/2 < b ≤ n, b odd squarefree}.

**Conclusion (D2 holds).** Every operator compatible with the filtration has a spectrum that is chosen freely, one number per hole. The structure forces nothing. A spectrum equal to the γ could be put in by hand, but it would be an input, not an output.

There is also a counting mismatch:
- The bars alive at level n number about 2n/π². They are indexed by integers b and live a fixed log 2.
- The zeros up to height T number about (T/2π) log T. They do not depend on n.

There is no natural bijection between holes and zeros.

## 4. What escapes the argument: operators that change the level

Multiplication by an odd prime p with p ∤ b sends P(b) to P(pb), which is still squarefree. It maps the bar [b, 2b) to [pb, 2pb) and raises the dimension by 1. So T_p maps V_n to V_{pn}, a Hecke-like map that does not commute with the identity of levels.

In u = log n, T_p is **translation by log p**, which is the shift operator of KS-28. Read spectrally, such translations see the zeros only as frequencies of the counting function (the explicit formula), not as eigenvalues on a fixed space. This is exactly what KS-28 and KS-39 measured, γ₄'s floor included.

## 5. Reading

- Björner's holes are inert. Every compatible operator is triangular with a free diagonal.
- The only natural movers are the ×p translations, and they return us to the signal picture, not to an operator with spectrum γ.
- This matches §7's thesis from a third side. On the multiplicative side, the natural operators are translations in log, and what is missing is a second, independent operation. Over 𝔽_q that operation is Frobenius, which acts on a fixed H¹ of fixed dimension 2g.
- This also explains why Björner's "deeper invariants" cannot come from the persistence module alone.

## Status

- D2: derived. Its premise is KS-40, measured over GF(2). The ℚ barcode is assumed to be the same. The Hom lemma is standard.
- Tier: [K] as a derivation, conditional on the barcode over ℚ.
- Prior art: Zomorodian–Carlsson 2005 (structure theorem); Crawley-Boevey 2015 (decomposition of pointwise finite-dimensional persistence modules); Bauer–Lesnick 2015 (maps between intervals). All three are cited from memory and were not checked online.
- The application to Björner's complex was not found in the one search we made (2026-12-13).

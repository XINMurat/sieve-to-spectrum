# The gap definition: statements and proofs

*Companion to `gap-definition.md`. That note reports what four runs measured. This one states what can be proved, proves it, and says where proof stops. Written 2026-12-16 by the assistant; **not checked by a mathematician**. Each statement is paired with a numerical check (KS-96, `audit/ks96-protocol-2026-12-16.md`); all ten checks passed (`audit/ks96-results/`), which fails to refute the statements at the sizes tried and proves nothing. No novelty is claimed: the proofs are a few lines each and may well be known.*

Notation. A sequence is a finite increasing list of reals greater than 1. With a tolerance ε > 0, an element x is **covered** if |yz − x| ≤ ε for some elements y, z; otherwise it is a **gap**. For integers a ≥ 1, b ≥ 1 with a² ≡ a (mod b), M(a,b) is the set of integers n > 1 with n ≡ a (mod b); it is closed under multiplication. A **split** of n is a pair M ≤ N of elements with MN = n.

## Part A. Stretching a congruence monoid

Fix M(a,b), an element X of it, and η with |η| < 1. The stretched sequence is x_k = a + b(1 + η)k for the k with a + bk in M(a,b) and a + bk ≤ X; so X is the largest integer whose partner is in the sequence. The element x_k is the *partner* of the integer a + bk; write x(n) for the partner of n.

**Proposition 1 (the miss).** For elements M, N of M(a,b),

  x(M)·x(N) − x(MN) = η·[(1 + η)(M − a)(N − a) − a(a − 1)].

*Proof.* Put d = b(1 + η), M = a + bm, N = a + bn. Then x(M)x(N) = a² + ad(m + n) + d²mn. The index of MN is k = (a² − a)/b + a(m + n) + bmn, an integer because a² ≡ a mod b, so x(MN) = a + (1 + η)(a² − a) + ad(m + n) + bd·mn. Subtracting, x(M)x(N) − x(MN) = −η(a² − a) + (d² − bd)mn = −ηa(a − 1) + η(1 + η)b²mn, and b²mn = (M − a)(N − a). ∎

Write μ(M, N) for this quantity.

**Proposition 2 (when the rule is exact).** Suppose ε < b/2, X ≥ b and

  3|η|(X + b) ≤ b − 2ε.  (H)

Then an element x(n) is covered if and only if n has a split with |μ(M, N)| ≤ ε.

*Proof.* "If" needs no hypothesis: x(M)x(N) is within ε of x(n). For "only if", let y = x(M)x(N) be any product of two elements. Since a ≤ M (and M ≥ 1 + b when a = 1) one checks (M − a)(N − a) + a(a − 1) ≤ MN, so |μ(M, N)| ≤ |η|(1 + |η|)MN ≤ 2|η|MN.

*Case MN ≤ X.* Then MN is an element with partner x(MN), and y lies within |μ| ≤ 2|η|X of it. Consecutive elements are b(1 + η) apart, so y is farther than b(1 − |η|) − 2|η|X from every other element. By (H), 2|η|X ≤ (2/3)(b − 2ε) and b|η| ≤ (b − 2ε)/6 (using X ≥ b), so that distance exceeds b − (5/6)(b − 2ε) > ε. Hence y is within ε of an element only if that element is x(MN) and |μ(M, N)| ≤ ε.

*Case MN > X.* Then MN ≥ X + b, since MN and X are both ≡ a mod b. Each x(M) ≥ (1 − |η|)M, so y ≥ (1 − 2|η|)(X + b), while every element is at most (1 + |η|)X. The difference is at least b − 3|η|(X + b) ≥ 2ε > ε by (H). So y is within ε of no element. ∎

Outside (H) the "if" direction still holds; the "only if" can fail through *accidents*, a product landing near an element that is not its partner. The runs measured how rare these are; nothing is proved about them.

**Corollary 2.1 (a protected split).** If a > 1 and n = a·N with N an element, then |μ(a, N)| = a(a − 1)|η|, whatever the size of n. So for a(a − 1)|η| ≤ ε every such n is covered, with no hypothesis on X.

**Corollary 2.2 (a periodic monoid falls at once, under a condition).** Let a > 1 and a | b. By the theorem of Hartzer and O'Neill the reducible elements are exactly those ≡ a² mod ab, and each is a times an element. Suppose also b²(1 − |η|) ≥ 2a(a − 1). Then under (H): if a(a − 1)|η| ≤ ε every reducible is covered; if a(a − 1)|η| > ε none is.

*Proof.* The first half is Corollary 2.1. For the second, a split M ≤ N of n with M > a has (M − a)(N − a) ≥ b², so |μ| ≥ |η|[(1 − |η|)b² − a(a − 1)] ≥ a(a − 1)|η| > ε; the split with M = a has |μ| = a(a − 1)|η| > ε. Apply Proposition 2. ∎

*The condition is needed.* In M(3,3), the multiples of 3, the element 36 = 6·6 has μ(6, 6) = η[9(1 + η) − 6] ≈ 3η, half the 6η of its split 3·12. So 36 outlasts the common threshold. M(7,42) satisfies the condition (42² against 84).

## Part B. Random deformation

Each element n of a sequence of integers is replaced by n + e_n, the e_n independent and uniform on [−δ, δ].

**Proposition 3 (one split, exactly).** Let n = M·N with M < N, and suppose

  (M + 1)δ + ε ≤ δ(N − δ).  (H′)

Then the probability that this split covers n, that is P(|(M + e_M)(N + e_N) − (n + e_n)| ≤ ε), equals

  (ε / 2δ²)·ln((N + δ)/(N − δ)) = (ε / Nδ)·(1 + δ²/3N² + …).

*Proof.* The difference is Δ = e_M·(N + e_N) + M·e_N − e_n. Fix e_N and e_n. Then Δ is uniform on an interval centred at c = M·e_N − e_n of half-length δ(N + e_N). Since |c| ≤ (M + 1)δ, hypothesis (H′) puts [−ε, ε] inside that interval, so the conditional probability is ε/(δ(N + e_N)). Averaging over e_N gives (ε/δ)·(1/2δ)·∫ dt/(N + t) over [−δ, δ]. ∎

**Corollary 3.1 (the constant 2).** To first order in δ/N the probability is ε/(Nδ), which equals ½ at δ = 2ε/N. Hypothesis (H′) holds there when N ≥ 2M + 2 + 2δ. So for a number whose only split has N ≥ 2M + 2, the deformation at which that split covers it half the time is 2ε/N, up to a relative correction of order (ε/N²)².

**Proposition 3′ (a square).** Let n = M², M > δ, and δ + ε ≤ 2Mδ − δ². Then the probability that the split M·M covers n lies between ε/(2δ·√(M² + δ + ε)) and ε/(2δ·√(M² − δ − ε)).

*Proof.* Δ = f(e_M) − e_n with f(e) = 2Me + e², increasing on [−δ, δ]. For fixed e_n the admissible e_M form the interval between f⁻¹(e_n − ε) and f⁻¹(e_n + ε), which the hypothesis keeps inside [−δ, δ]; f⁻¹(y) = −M + √(M² + y), and the length of that interval lies between ε/√(M² + δ + ε) and ε/√(M² − δ − ε). Divide by 2δ. ∎

So a square behaves as a split with longer side 2M, which is why the notes define w that way.

**Remark 3.2 (nearly square splits, first order only).** If M ≤ N ≤ 2M, dropping e_n and the second-order term leaves S = N·u₁ + M·u₂ with u uniform on [−δ, δ], whose distribution is a trapezoid; P(|S| ≤ ε) = ½ at

  δ = ε / (N + M − √(2MN)).

Then δ·N/ε = N/(N + M − √(2MN)), which runs from 2 at N = 2M down to 1/(2 − √2) ≈ 1.71 as N approaches M. This is a first-order statement with the term e_n neglected; it is not a theorem about the full Δ.

**What is not proved in Part B.** (i) *Several splits.* The probability that n is covered is at least the largest of its splits' probabilities; the events share e_n and are not independent, and no formula is offered. The measured rise of the constant with the number of splits (2.1, 2.3, 2.6, 3.2) is an observation. (ii) *Accidents.* As in Part A.

## Part C. Real multiplicative systems

A system is the set of all finite products of a set of real generators greater than 1, listed up to a bound. Its composites are the products of at least two generators. Every composite is covered at any ε. A generator is **misread** if a composite lies within ε of it.

**Proposition 4 (bounded gaps give exact reading).** If distinct elements of the system are always more than ε apart, no generator is misread at tolerance ε.

*Proof.* A composite within ε of a generator would be two distinct elements within ε. (If a composite *equals* a generator, the generator is not irreducible and the table is right to call it covered.) ∎

This applies to the integers for ε < 1 and to the system {n^c}, c > 1, generated by the p^c.

**Proposition 5 (near the integers the reading is exact up to a size).** Let the generators be the odd primes and α = 2 + h, 0 < h < 1, and let ε < 1. If an odd prime g is misread, then

  (h/α)·(g + ε)·log_α(g + ε) ≥ 1 − ε.

*Proof.* The composites are odd composite integers, at distance at least 2 from g, and numbers y = α^k·m with k ≥ 1 and m odd. Let E = 2^k·m, an even integer. By the mean value theorem 0 < α^k − 2^k ≤ k·h·α^(k−1), so 0 < y − E ≤ (kh/α)·y. If |y − g| ≤ ε then, g being odd, |g − E| ≥ 1 and so y − E ≥ 1 − ε. Hence (kh/α)·y ≥ 1 − ε, and k ≤ log_α y with y ≤ g + ε. ∎

So for a fixed bound G every odd prime below G is read correctly once h·G·log₂G is below about 2; and for fixed h the first error cannot come before a size of order 1/(h·log(1/h)).

**Proposition 6 (the rate through one power; uses a classical theorem).** Same generators, α > 1 any real, ε < ½. Fix k ≥ 1 with α^k irrational. The share of odd primes g ≤ G lying within ε of some α^k·m with m odd tends to ε/α^k as G grows.

*Proof.* |α^k·m − g| ≤ ε for some odd m means that (g/α^k − 1)/2 is within ε/(2α^k) of an integer. By Vinogradov's theorem the numbers θg, g prime, are equidistributed modulo 1 for irrational θ; take θ = 1/(2α^k). The set in question has measure ε/α^k. ∎

(The theorem is quoted from memory and was not looked up.)

**Corollary 6.1 (a case that closes).** If α² is an odd integer and α is irrational (as for α = √5), the share of odd primes misread tends to ε/α exactly.

*Proof.* For even k, α^k·m is an odd integer, hence at distance 0 or at least 2 from g; distance 0 happens for finitely many g (for √5, only g = 5 = α²). For odd k = 2j + 1, α^k·m = α·(α^(2j)·m) with α^(2j)·m odd, a number already counted at k = 1. So the misread primes are those of Proposition 6 with k = 1, up to finitely many. ∎

This is the value 0.553·ε/(α − 1) found after the fact in KS-95.

**What is not proved in Part C.** (i) *The full rate ε/(α − 1).* Proposition 6 gives, for irrational α, a lower bound ε/α for the limiting share. Summing over k suggests ε/(α − 1) minus overlaps of order ε²; to prove it one needs the equidistribution uniformly in k up to about log G and jointly for different k. Not attempted. (ii) *The formula 1 − exp(−2ε·ρ)* for systems with every generator real is a model (composites placed as a Poisson process of density ρ, independent of the generators). It fits the five systems of KS-95 within 3 %; it is not a theorem. (iii) Whether a system of reals, not of integers, can have gaps bounded both below and above is the question of Lagarias on which Ruzsa has a conjecture; nothing here bears on it.

## Summary

| Measured law | Status after this note |
|---|---|
| Stretch: the miss formula | Proved, exact (Prop. 1). |
| Stretch: "covered iff smallest miss ≤ ε" | Proved in the range (H) (Prop. 2); outside it only the "if" direction. |
| Periodic monoid falls at one threshold | Proved under a condition on a, b (Cor. 2.2); false without it (M(3,3)). |
| Random deformation: δ ≈ 2ε/w | Proved for one split with N ≥ 2M + 2 and for squares (Prop. 3, 3′, Cor. 3.1). First-order formula for nearly square splits. Several splits: not proved. |
| Composite gaps behave as primes | Immediate: the definition never refers to divisors outside the sequence. |
| Bounded gaps, no misreading | Proved, trivial (Prop. 4). |
| Exact reading below a size near the integers | Proved, with an explicit bound (Prop. 5). |
| Misreading rate ε/(α − 1) | Lower bound ε/α proved from Vinogradov's theorem; exact value proved when α² is an odd integer (Cor. 6.1); the general value not proved. |
| Misreading rate 1 − exp(−2ερ) | A model. Not proved. |

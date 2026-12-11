# KS-14b prospective protocol — 2026-12-11

Recorded before execution. Object: abc in 𝔽_p[t] (Mason–Stothers), counted with a multiplication-table sieve for polynomials.

**Setting.** Fields 𝔽₂ (all nonzero polynomials of degree ≤ 10) and 𝔽₃ (all nonzero polynomials of degree ≤ 6). Irreducibles found by
a polynomial multiplication-table sieve (a monic polynomial not marked as a product of smaller-degree monic ones is irreducible).
rad(f) = product of the distinct monic irreducible factors; deg rad from the sieve. Triples: a + b = c, a, b, c nonzero, deg ≤ D,
gcd(a, b) = 1 (no common irreducible factor), unordered in (a, b).

**Instrument gate.** G1: the number of monic irreducibles of each degree n ≤ D equals Gauss's formula (1/n) Σ_{d|n} μ(d) p^{n/d}.
G2: every polynomial's factorisation from the sieve multiplies back to it.

**Targets.**
- B1 (Mason–Stothers, expected to hold): among triples where not all of a′, b′, c′ are zero, max(deg a, deg b, deg c) ≤ deg rad(abc) − 1.
  Zero violations required.
- Control B2 (must fail): among triples where a′ = b′ = c′ = 0 (all p-th powers), at least one violation of the bound exists.
- B3: the function-field "quality" q_F = max deg / deg rad(abc) is < 1 for every triple in B1 (follows from B1; checked directly).

**Descriptive only:** number of triples; the share where the bound is tight (max deg = deg rad − 1); next to KS-13: the share of coprime
integer triples with c ≤ 10⁴ having q > 1 (recomputed here).

Scope: finite degrees, a known theorem rechecked with the sieve. No claim about abc over ℤ. Preserve failures, hashes, versions, UTC.

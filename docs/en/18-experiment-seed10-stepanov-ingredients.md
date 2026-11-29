# Experiment — KS-10: the ingredients of Stepanov's method (scoped)

2026-11-29 · **Four of four ingredients passed. The method itself (constructing the auxiliary polynomial) was not run.**

> [Türkçe](../tr/18-deney-tohum10-stepanov-parcalari.md)

[K] Exact arithmetic over 𝔽_p. The scope was narrowed before running: the full construction needs a linear system with tens of thousands of
unknowns for a p where the bound means something. This round tested the four ingredients the method rests on.

## Preregistration and one correction

[Protocol](../../audit/ks10-protocol-2026-11-29.md). The first run **stopped at the instrument gate**: the "known" value in the protocol was wrong
(N = 5 was written for y² = x³ + x + 1 over 𝔽₅; a hand count gives 9). The tool was right. The value was corrected by a dated amendment before any
target ran; the failed run is kept as `ks10-results/results-gate-failed-1.json`.

## Result

| Ingredient | Result |
|---|---|
| Derivatives kill p-th powers: (X^(jp))' = 0, (X^(jp+1))' ≠ 0 | 9/9 |
| On the squares x^((p−1)/2) = 1, x^p = x; −1 on non-squares | 6/6 |
| Π(X − s)^ℓ has degree ℓ·|S| and order exactly ℓ | 9/9 |
| Hasse: 5 ≤ p ≤ 200, four curve families, (N − p − 1)² ≤ 4p | 173/173; largest ratio 0.992 |

## What it shows, and what it does not

The four stones of Stepanov's argument are in place in exact arithmetic: p-th powers vanish under differentiation, the auxiliary coordinates are
constant on the point set, high-order zeros bound the count by the degree, and the counted set obeys the Hasse bound. **The bound itself was not
built from these parts**; that stays open. Record: protocol `7607c263a3a7`, script `db6bb58648d9`, 2026-11-29T20:48:55 UTC.
[Code](../../code/tohum10_stepanov_parcalari.py) · [Result](../../audit/ks10-results/results.json)

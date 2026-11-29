# Experiment — KS-12: Seed 3's characters and the proof's auxiliary primes

2026-11-29 · **All gates and 5/5 targets passed.** The proposal of article 11, pending since 26 November.

> [Türkçe](../tr/20-deney-tohum12-yardimci-asallar.md)

[K] Exact integer arithmetic. Residue-class arithmetic only: `PairGood`'s analytic conditions, the zero-free boxes, RH and the Lean proof were not tested.

## Preregistration

[Protocol](../../audit/ks12-protocol-2026-11-29.md). Two parts: the original's prime pairs (q ≡ 3 mod 8, d ≡ 7 mod 16, q | d + 1) and the shortened
proof's single prime (d ≡ q₀/2 − 1 mod q₀).

## Result

| Check | Result |
|---|---|
| Gate: Euler's criterion = Jacobi algorithm (d < 2000); Möbius by two definitions; φ = 12 characters for (3, 7) | passed |
| A2: pairs meeting the conditions, d ≤ 3000 | 43 pairs (first (3, 23), (3, 71), (19, 151)) |
| A1: exactly 4 characters trivial on H per pair; principal even, (·/q) odd, (·/d) odd, product even | 43/43 |
| B1: q₀ = 18480, d ≡ 9239, d < 10⁷: d ≡ 7 mod 8 and (p/d) = 1 for p ∈ {2, 3, 5, 7, 11} | 159/159 primes |
| B2: q₀ = 36960, d ≡ 18479 | 97/97 primes |
| B0 control: the neighbouring class d ≡ 9241 must not have the property | it did not, for 173/173 primes |

**Descriptive (no threshold, not a test):** Möbius-weighted sums M_χ(X) = Σ μ(n) χ(n) at X = 10⁵; √X ≈ 316.

| (q, d) | M_(·/q) | M_(·/d) | M_(·/q)(·/d) | M principal (coprime to qd) |
|---|---|---|---|---|
| (3, 23) | -90 | 58 | -115 | -85 |
| (3, 71) | -90 | 3 | -178 | -66 |
| (19, 151) | -226 | 237 | 120 | -66 |

## What it shows, and what it does not

- Through the auxiliary subgroup the original's pair comes down to exactly Seed 3's object, a small family of four characters, whose parities are fixed by
  q ≡ d ≡ 3 (mod 4).
- The shortened proof's claim `chiK_eq_one_of_dvd` (every prime dividing q₀ splits in K = ℚ(√−d)) checked numerically for 256 primes d; the neighbouring-class
  control failed as it should. A small numerical test of a source claim, not a proof.
- The Möbius sums are of order √X; an observation, no hypothesis tested.

Record: protocol `321f3970456a`, script `313f220366e7`, 2026-11-29T20:49:57 UTC. [Code](../../code/tohum12_yardimci_asallar.py) · [Result](../../audit/ks12-results/results.json)

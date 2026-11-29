# Experiment — KS-09: Chebyshev's principle

2026-11-29 · **All gates and 5/5 targets passed.**

> [Türkçe](../tr/17-deney-tohum9-chebyshev-ilkesi.md)

[K] Exact integer arithmetic; no check was decided by a floating-point logarithm. The smallest instance of idea 4 of the invariant layer (size
against divisibility). Not tested: the prime number theorem, RH, the Lean proof.

## Preregistration

[Protocol](../../audit/ks09-protocol-2026-11-29.md), written before running. Every prime in (n, 2n] divides C(2n, n) and C(2n, n) < 4^n;
hence P(n) = Π p < 4^n, i.e. θ(2n) − θ(n) < 2n log 2.

## Result

| Check | Result |
|---|---|
| Gate: C(10, 5) = 252, divisible by 7 | passed |
| Gate: Legendre's formula matches direct counting (n ≤ 60) | passed |
| Broken control A: primes in (2n/3, n] do not divide C(2n, n) (n ≤ 2000) | detected |
| Broken control B: the false bound P(n) < 2^n fails somewhere | failed, but **at n = 1, by equality** (2 < 2 is false) |
| n ≤ 2000: divisibility | passed |
| n ≤ 2000: P(n) < 4^n and P(n) ≤ C(2n, n) | passed |
| n = 10⁴, 5·10⁴, 10⁵ (1,033, 4,459, 8,392 primes) | passed |

**Weak point:** control B did what the protocol asked, but weakly: its first failure is the equality at n = 1, not a genuine overshoot.
A stronger control (2^n exceeded at large n) was not in the protocol and was not added afterwards.

## What it shows, and what it does not

When divisibility (a sum in logs) meets size (an upper bound in logs), the prime sum is bounded above: an exact one-dimensional instance of
idea 4 of both proofs. It is an upper bound; it gives no error term. Record: protocol `8ba5569f44f2`, script `6228a38c13f2`, 2026-11-29T20:46:59 UTC.
[Code](../../code/tohum9_chebyshev_ilkesi.py) · [Result](../../audit/ks09-results/results.json)

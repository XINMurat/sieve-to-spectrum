# Experiment — KS-15: the table derivative and the additivity defect

2026-12-11 · **All four gates and all three targets passed.**

> [Türkçe](../tr/23-deney-tohum15-tablo-turevi.md)

[K] A finite count, c ≤ 10⁴; exact integer arithmetic. abc over ℤ was not tested.

## Question

The Mason–Stothers proof uses two properties of the derivative together: the Leibniz rule and additivity. The multiplication table gives Leibniz derivatives for free: D(n) = n·Σ e_p c_p. The integer-valued one is the arithmetic derivative (c_p = 1/p, p′ = 1). This experiment measures how far that derivative imitates the proof's step over ℤ.

For a coprime triple a + b = c:
- the additivity defect Δ = c′ − a′ − b′;
- the Wronskians W_ab = a′b − ab′ and W_ac = a′c − ac′; algebraically W_ab − W_ac = a·Δ;
- the powerful part P(x) = x / rad(x).

For polynomials Δ = 0, so W_ab = W_ac and P(a)P(b)P(c) divides the Wronskian. All the strength of the proof comes from this. Over ℤ, P(a) | a′ still holds, so P(a)P(b) | W_ab comes for free. But nothing forces P(c) | W_ab. Capture ratio (for P(c) > 1): κ = log gcd(W_ab, P(c)) / log P(c).

[Seed](12-post-lean-kiyas-seeds.md#after-abc-ks-15) · [Protocol](../../audit/ks15-protocol-2026-12-11.md)

## Result

| Check | Result |
|---|---|
| G1: P(n) \| n′, n ≤ 10⁴ | passed |
| G2: Leibniz (mn)′ = m′n + mn′ | passed |
| G3: W_ab − W_ac = a·Δ (15.2 million triples) | passed |
| G4 positive control, 𝔽₂[t] (degree ≤ 8): κ_F = 1 | 1 in 24,124 / 24,124 triples |
| **T1:** share with Δ ≠ 0 ≥ 99.9 % | **99.993 %, passed** (Δ = 0 in 1138 triples) |
| **T2:** median κ < 0.5 over triples with P(c) > 1 | **0.0, passed** (4.48 million triples) |
| **T3:** the median of the relative defect ρ = \|Δ\| / (\|a′\| + \|b′\| + \|c′\|) is lower for q > 1.2 | **0.620 < 0.757, passed** |

**Descriptive:**
- Among triples with P(c) > 1, the share with κ = 1 is 22.6 % and the share with κ = 0 is 61.0 %.
- 21 of the 22 triples with q > 1.2 have P(c) > 1. Only two of them have κ = 1: (1, 8, 9) and (1, 512, 513). Twelve have κ = 0.
- In the highest-quality triple, 1 + 4374 = 4375 (q = 1.568), κ = 0: the powerful part 5³ of c = 5⁴·7 does not enter the Wronskian at all.

## What it shows and what it does not

- [K] On the curve side the instrument sees Mason's structure completely: κ_F = 1 in all 24,124 triples. On the ℤ side the same measurement gives median κ = 0. The difference comes from the setting, not the instrument.
- [K] Through the Leibniz rule, the table derivative captures the powerful parts of a and b. It misses the powerful part of c, and what it misses is exactly a·Δ: W_ab − W_ac = a·Δ. Additivity almost never holds (Δ ≠ 0 in 99.993 %).
- [K] Mason's step breaks over ℤ exactly where it is needed, in high-quality triples. There the powerful part of c is large, yet mostly not captured at all.
- [H] T3 passed: the relative defect is smaller in high-quality triples. But it rests on only 22 triples and no significance test was run. The derivative of a powerful number is large relative to its size; the lower ρ may come from that as well.
- [S] Where the obstacle sits: every derivative the table gives satisfies Leibniz, and none is additive (over ℤ the only additive Leibniz derivative is zero). The missing amount in the Wronskian is a·Δ, a measurable form of "addition and multiplication do not diagonalise in the same coordinates". An absolute base (the absolute-shtuka dream) promises a derivative that makes this term vanish.
- It says nothing about abc over ℤ. Only one derivative (c_p = 1/p) was tested.

Record: protocol `2534e9d78855`, script `1f167f0d1075`, 2026-12-11T19:31:37 UTC. [Code](../../code/tohum15_tablo_turevi.py) · [Result](../../audit/ks15-results/results.json)

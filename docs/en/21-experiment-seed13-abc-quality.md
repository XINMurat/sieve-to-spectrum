# Experiment — KS-13: abc quality on the multiplication-table fiber

2026-12-11 · **Gates and both broken controls passed; the preregistered claim P1 was refuted (86.4 % < 90 %).**

> [Türkçe](../tr/21-deney-tohum13-abc-kalite.md)

[K] A finite count, c ≤ 10⁴; exact integer arithmetic for rad. Nothing about the abc conjecture, Goldbach, the Alpöge announcement or any Lean statement was tested.

## Preregistration

[Seed](12-post-lean-kiyas-seeds.md#after-the-abc-announcement-ks-13) · [Protocol](../../audit/ks13-protocol-2026-12-11.md).
The multiplication table's sieve gives rad(n) in bulk. On the addition fiber a + b = c we read the quality q = log c / log rad(abc).
**P1:** in at least 90 % of triples with q > 1.2, rad(x)/x ≤ 1/10 holds for at least two of a, b, c.

## Result

| Check | Result |
|---|---|
| G1: rad from the sieve = trial division, n ≤ 10⁴ | passed |
| G2: 2 + 3¹⁰·109 = 23⁵, rad = 15042 | passed, q = 1.6299 |
| **P1:** the rule on triples with q > 1.2 | **19/22 = 86.4 % — refuted** |
| A: without gcd, 2ᵏ + 2ᵏ = 2ᵏ⁺¹ | q = k + 1, unbounded — as expected |
| B: n in place of rad | largest q' = 0.613 < 1 — as expected |

**Descriptive (no threshold):** there are 15,198,742 coprime triples with c ≤ 10⁴. Of these, 22 have q > 1.2 and 3 have q > 1.4. The top five:

| q | a + b = c |
|---|---|
| 1.5679 | 1 + 2·3⁷ = 5⁴·7 |
| 1.4557 | 1 + 2⁵·3·5² = 7⁴ |
| 1.4266 | 3 + 5³ = 2⁷ |
| 1.3607 | 5⁴ + 2¹¹ = 3⁵·11 |
| 1.3376 | 17² + 2⁷·7² = 3⁸ |

In the set q > 1.2, the distribution by number of "small-radical" terms is: 0 → 1, 1 → 2, 2 → 14, 3 → 5. The same rule holds 3/3 at q > 1.4.

## Why it failed (after the fact, descriptive)

The three triples that break the rule are (1, 8, 9), (1, 80, 81) and (1, 512, 513). In all three a = 1, and the proxy does not count 1 as "small-radical" (rad(1)/1 = 1). Of the other two numbers, one misses the 1/10 threshold narrowly or because of scale: 8 = 2³ and 9 = 3² are powerful, but their ratios are 1/4 and 1/3. For 513 = 3³·19 the ratio is 57/513 ≈ 0.111.

This is exactly the weakness written down as the breaking point in the preregistration: the 1/10 threshold is an arbitrary proxy for "powerful" and too strict for small numbers. **The threshold is not changed after the fact.** P1 stays refuted. A better proxy (for example "powerful number": every prime divisor divides it at least squared) needs a new preregistration.

## What it shows and what it does not

- [K] The multiplication-table sieve produces the radical correctly and cheaply up to c ≤ 10⁴ (about 15 million triples in roughly 20 seconds). The first rung's instrument can read abc's quantity.
- [K] The two broken controls confirm both ingredients of the measurement. Without coprimality, quality is meaningless. What carries the quality is the radical, not the number itself.
- [H] In 19 of 22 triples at least two terms are small-radical by the 1/10 proxy; at q > 1.4, all three are. High quality concentrates on the multiplicative side (numbers full of powers). But the preregistered quantitative claim did not hold. The reading "quality comes from multiplicative structure" is not established by this experiment.
- It says nothing about abc or Goldbach. c ≤ 10⁴ is far below most of the known highest-quality triples.

## Prior literature

*Web search, 2026-12-11. For most sources only the abstract or a secondary account was read, not the full text.*

- **The abc conjecture:** Masser and Oesterlé (1985). The quality q = log c / log rad(abc) is the standard measure.
- **The check triple:** 2 + 3¹⁰·109 = 23⁵ is Reyssat's triple (1987, q ≈ 1.62991). It is cited as the highest-quality triple known; de Weger's triple is second (q ≈ 1.6260). [Wikipedia: abc conjecture](https://www.wikipedia.org/wiki/Abc_conjecture) · [Waldschmidt, abc notes](https://www.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcEnShort.pdf)
- **Tables of high-quality triples:** de Smit's lists and the ABC@Home distributed-computing project have surveyed this distribution far beyond c ≤ 10⁴. [abc triples (arXiv 1409.2974)](https://arxiv.org/pdf/1409.2974)
- **Where this experiment stands:** The q distribution itself is thoroughly known. What is new is only the instrument, the multiplication-table sieve, and its link to the ladder's first rung. No literature counterpart was sought for the "powerful number" proxy in P1.

Record: protocol `893d4c623d30`, script `e1575a180147`, 2026-12-11T19:09:50 UTC. [Code](../../code/tohum13_abc_kalite.py) · [Result](../../audit/ks13-results/results.json)

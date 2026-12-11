# Experiment — KS-16: moiré bands and prime indices

2026-12-11 · **Gates passed; the preregistered (negative) expectation held: the bands carry no information beyond r(s).**

> [Türkçe](../tr/24-deney-tohum16-moire-bantlari.md)

[K] A finite count, N = 20,000. Goldbach was not tested.

## Question

The addendum to 01 §2 computed how far the table deformed by r = 1 + ε strays from the grid: ε(i + j − 1) + ε². At first order this is the addition table. The cells where the product nearly lands on the grid form anti-diagonal bands (i + j = const, spaced 1/ε). Can the intersection of these bands with prime indices read the Goldbach fiber, which Seed 4 could not read through the spectrum, with a different instrument?

[Seed](12-post-lean-kiyas-seeds.md#after-abc-ks-16) · [Protocol](../../audit/ks16-protocol-2026-12-11.md)

## Preregistration

**The expectation was negative.** Band membership depends only on s = i + j. So the number of prime pairs on the bands should equal the sum of r(s) over the band's s values (G1). The measurement reduces to sampling r(s). What is tested is whether that sampling carries anything beyond the Hardy–Littlewood main term.

Statistic: ρ(B) = Σ_{s∈B} (r(s) − HL(s)) / Σ_{s∈B} HL(s). Null distribution: 200 shifted copies of the band set (B + t, t even, parity preserved). This control was built with the KS-14a error in mind: the shift really moves the bands, but keeps their structure (width, spacing, parity).

## Result

| Check | Result |
|---|---|
| G1: cell-by-cell count = Σ_{s∈B} r(s) (N = 2000) | passed |
| G2: r(s) by FFT = brute force (s ≤ 2000) | passed |
| G3: direct deviation = the formula ε(i + j − 1) + ε² | passed |
| **P1:** for all five ε, ρ inside the [1 %, 99 %] range of the null | **passed** |

| ε | band s values | ρ | percentile in the null | raw prime-pair share on bands | whole table |
|---|---|---|---|---|---|
| 0.01 | 797 | −0.0456 | 34 % | 0.01567 | 0.01439 |
| 0.007 | 797 | −0.0443 | 17 % | 0.01436 | 0.01439 |
| 0.00707107 | 797 | −0.0424 | 59 % | 0.01439 | 0.01439 |
| 0.003 | 793 | −0.0424 | 55 % | 0.01437 | 0.01439 |
| 0.0013 | 784 | −0.0432 | 21.5 % | 0.01448 | 0.01439 |

For every ε, ρ is about −0.04. This is not specific to the bands: it is the overall deviation of the HL approximation used in this range. The shifted copies show the same.

## What it shows and what it does not

- [K] The moiré bands carry no information about prime pairs beyond r(s). For all five ε the band residual stays among the shifted copies.
- [K] At ε = 0.01 the raw prime-pair share on the bands is 9 % higher (0.01567 / 0.01439). But this is not a signal. The bands fall around s ≈ 100k, and since 100 = 2²·5², the Hardy–Littlewood singular series is large at those s. After the HL correction the difference disappears (34th percentile). The bands only reflect the arithmetic of the s values they select.
- [K] This repeats Seed 4's result with a different instrument: the prime-pair content of the addition fiber is exhausted by r(s) and the singular series. The new coordinate from the r → 1 limit makes the addition fiber visible, but adds no new information to it.
- [H] The reason is structural: the deformation ε(i + j − 1) depends only on s. To interact with the primes it would need a term depending on i and j separately (multiplicatively). Such a term appears only at order ε² and beyond, and its structure is fixed.
- It says nothing about Goldbach.

Record: protocol `c178dafbd6f2`, script `09d42f201d24`, 2026-12-11T19:58:45 UTC. [Code](../../code/tohum16_moire_bantlari.py) · [Result](../../audit/ks16-results/results.json)

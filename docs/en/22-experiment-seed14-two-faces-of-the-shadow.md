# Experiment — KS-14a/b: two faces of the shadow

2026-12-11 · **KS-14a:** gates, A1 and A2 passed; **control A3 did not work as a control** (a design error). **KS-14b:** all gates and targets passed.

> [Türkçe](../tr/22-deney-tohum14-golgenin-iki-yuzu.md)

[K] Finite counts and one spectral observation. RH, abc over ℤ and the Alpöge announcement were not tested.

## Why two experiments

The question "if numbers are shadows" has two faces. On the ℤ side, radicals can be reached only on average, through a Dirichlet series and an Euler product (KS-14a). On the curve side, in 𝔽_p[t], abc is a theorem (Mason–Stothers) and the bound is sharp for individual triples (KS-14b). Both experiments use the same instrument: the multiplication-table sieve.

Seeds: [article 12](12-post-lean-kiyas-seeds.md#after-abc-ks-14ab) · [YAML](../kiyas-seeds-2026-12-11-ks14.yaml) (Turkish).

## KS-14a — the spectrum of the radical sum

[Protocol](../../audit/ks14a-protocol-2026-12-11.md). The derivation in the preregistration (done by hand, not checked against the literature): Σ rad(n) n⁻ˢ = ζ(s−1)·G(s) and G(s) = H(s)/ζ(2s−2). So under RH, E(x) = Σ_{n≤x} rad(n) − C x²/2 should carry oscillations x^{5/4}·cos((γ/2) log x).

| Check | Result |
|---|---|
| G1: sieve = trial division (n ≤ 10⁴) | passed |
| G2: peak of the synthetic signal x^{5/4}cos(7.067 log x) after the pipeline | 7.077, passed |
| A1: S(10⁷) / (C·10¹⁴/2) − 1 | 5.0·10⁻⁶ < 10⁻³, passed (C = 0.704442) |
| **A2:** is the largest peak in [2, 20] within γ₁/2 = 7.067 ± 0.5 | **7.077, passed** |
| **A3 control:** rad shuffled within blocks of 1000 should lose the peak | **it did not (6.907): the control did not work** |

**Descriptive:** the first five peaks of the main signal and the γ_k/2 values:

| Peak (relative height) | Nearest γ_k/2 |
|---|---|
| 7.077 (1.00) | γ₁/2 = 7.067 |
| 10.531 (0.82) | γ₂/2 = 10.511 |
| 16.414 (0.61) | γ₅/2 = 16.468 |
| 18.802 (0.49) | — (γ₆/2 ≈ 18.79; not listed in the preregistration) |
| 12.449 (0.37) | γ₃/2 = 12.505 |

γ₄/2 = 15.21 is not among the top five. γ₆ ≈ 37.586 is a known value, but the preregistration listed only k = 1…5, so this match is after the fact.

### Why A3 failed

I built the control wrongly. Shuffling within a block keeps the cumulative sum **exactly** at every block boundary: S₂(x) = S(x) whenever x is a multiple of 1000. For samples x ≥ 10³ the difference comes only from the last partial block, and it shrinks relative to x^{5/4} as x grows. The control could not remove the signal because it carried almost all of it. This does not show that the result is spurious; but under the protocol **A2 is not supported by a working control**.

A proper control (for example a random multiplicative function with the same local mean, or a shuffle that actually destroys the signal) needs a new preregistration. That the peaks fall within 0.06 of four separate γ_k/2 values is a strong sign [H], but it is not preregistered evidence.

## KS-14b — Mason–Stothers with the multiplication-table sieve

[Protocol](../../audit/ks14b-protocol-2026-12-11.md). Irreducible polynomials were found with a polynomial multiplication-table sieve: a monic polynomial not marked in the table as a product of two smaller polynomials is irreducible.

| Check | 𝔽₂, degree ≤ 10 | 𝔽₃, degree ≤ 6 |
|---|---|---|
| G1: number of irreducibles = Gauss's formula (every degree) | passed (226) | passed (196) |
| G2: every factorisation multiplies back to the polynomial | passed | passed |
| **B1:** violations of max deg ≤ deg rad − 1 among triples with a nonzero derivative | **0 / 1,047,552** | **0 / 1,594,080** |
| B2 control: triples of p-th powers should violate it | 450 / 1023 violate | 240 / 240 violate |
| B3: q_F = max deg / deg rad < 1 | largest 0.909 (10/11) | largest 0.857 (6/7) |

**Descriptive:** the share of triples where the bound is tight (max deg = deg rad − 1) is 0.015 % over 𝔽₂ and 0.050 % over 𝔽₃. On the ℤ side, 121 of the 15,198,742 coprime triples with c ≤ 10⁴ have q > 1, i.e. c > rad(abc) (share 8.0·10⁻⁶).

## What it shows and what it does not

- [K] On the curve side the abc bound has **no constant and no exception**: not one violation in 2.6 million triples. The quality never reaches 1. Violations appear only where the derivative vanishes: in triples of p-th powers. The derivative carries the proof, and the control breaks exactly where it is absent.
- [K] On the ℤ side the same measure can exceed 1 (121 triples). abc does not forbid this; it only says q exceeds 1 + ε for finitely many triples. The difference between the two sides lies in the constant and the ε.
- [K] The radical sum fits C x²/2 very well on average (relative error 5·10⁻⁶ at 10⁷). That average says nothing about individual triples: the rank-1 lesson of §1.
- [H] The spectrum of E(x) shows peaks at half the zeta zeros. On average, radicals may carry the same spectrum as the primes. Since the control failed, this is not a preregistered result.
- It says nothing about RH, abc over ℤ or the Alpöge announcement.

## Prior literature

*Web search, 2026-12-11. For most sources only the abstract or a secondary account was read, not the full text.*

- **Σ rad(n) ~ C x²/2, C = ∏(1 − 1/(p(p+1))):** A derivation with the same constant and an O(x^{3/2} log x) error term was found in an online note ([zwurc, 2015](https://zwurc.blogspot.com/2015/04/number-theory-average-order-of.html)). No peer-reviewed source was found in this search; the result follows by the standard Dirichlet-series method. [Radical of an integer](https://en.wikipedia.org/wiki/Radical_of_an_integer)
- **The γ/2 peaks:** For the counting function of squarefree numbers, the error term is tied through ζ(s)/ζ(2s) to the zeros of ζ(2s), that is to s = ρ/2 ([Gorodetsky–Matomäki–Radziwiłł–Rodgers, arXiv 2006.04060](https://arxiv.org/pdf/2006.04060)). The derivation in KS-14a (G(s) = H(s)/ζ(2s−2), poles at s = 1 + ρ/2) is the radical counterpart of this known mechanism. No source studying the spectrum of the radical sum directly was found in this search.
- **Mason–Stothers:** The first proof is Stothers (1981, *Quart. J. Math. Oxford*). Mason found it independently in a more general form (1983–84). Snyder gave a short elementary proof (2000). In the Wronskian proof abc/rad(abc) divides the Wronskian; the main application is Fermat for polynomials. [Lean 4 formalisation, arXiv 2408.15180](https://arxiv.org/pdf/2408.15180) · [MathWorld](https://mathworld.wolfram.com/MasonsTheorem.html)
- **Where this experiment stands:** Both results are known, or are the direct counterpart of a known mechanism. KS-14b is a finite recount of a known theorem.

Record: KS-14a protocol `cd4fec9eec9b`, script `73862c41ab36`, 2026-12-11T19:24:12 UTC · KS-14b protocol `1c1fef438f3a`, script `8fa15ef315a6`, 2026-12-11T19:24:58 UTC.
[Code 14a](../../code/tohum14a_radikal_toplam_spektrum.py) · [Result 14a](../../audit/ks14a-results/results.json) · [Code 14b](../../code/tohum14b_mason_stothers.py) · [Result 14b](../../audit/ks14b-results/results.json)

## KS-14c — the control redone properly (2026-12-11)

[Protocol](../../audit/ks14c-protocol-2026-12-11.md) · [Code](../../code/tohum14c_radikal_spektrum_kontrol.py) · [Result](../../audit/ks14c-results/results.json)

**What was prospective:** the spectrum up to 10⁷ had been seen in KS-14a. The null comparison and every result on the window extended to 10⁸ had not.

Statistic T: how many of the five largest peaks fall within ±0.15 of some γ_k/2 (k ≤ 10). Null model: the ratios rad(n)/n are randomly shuffled over [1, 10⁷] and multiplied by n. This keeps the mean and the x² growth and removes the arithmetic.

| Check | Result |
|---|---|
| G1: int32 sieve = trial division (n ≤ 10⁴ and 1000 random n up to 10⁸) | passed |
| G2: the KS-14a main result is reproduced (7.077) | passed |
| **P1 (new data):** T ≥ 4 on the window [10³, 10⁸] | **T = 5, passed** |
| **P2 (control):** share of null copies with T_sur ≥ T_observed ≤ 1 % | **0/200, passed** |

Peaks on the 10⁸ window and their targets:

| Peak | γ_k/2 | Difference |
|---|---|---|
| 7.0602 | γ₁/2 = 7.0674 | 0.007 |
| 10.5051 | γ₂/2 = 10.5110 | 0.006 |
| 16.4738 | γ₅/2 = 16.4675 | 0.006 |
| 18.7931 | γ₆/2 = 18.7931 | 0.000 |
| 12.4833 | γ₃/2 = 12.5054 | 0.022 |

Distribution of T over the null copies: 0 → 134, 1 → 59, 2 → 6, 3 → 1; none with 4 or 5.

**Reading.** Under this protocol the [H] result of KS-14a moves to [K] (numerical, finite range): the error term of Σ rad(n) carries the zeta zeros at the frequencies γ/2. On the longer window the peaks moved closer to their targets, as expected when resolution grows. γ₄/2 = 15.21 is again absent from the top five; whether this comes from a small amplitude was not examined.

**Breaking point (written beforehand).** The null model's fluctuations grow like x^{3/2}, larger than the signal (x^{5/4}). So what is tested is "arithmetic-free fluctuations do not align with γ/2", not a variance-matched alternative. The ±0.15 window and k ≤ 10 were chosen after seeing KS-14a's peak spacing. The mechanism (the zeros of ζ(2s−2)) is the counterpart of the known squarefree mechanism; RH was not tested.

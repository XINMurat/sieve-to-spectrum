# OK-01 item 6: operational criteria for the ladder pattern (draft, 2026-12-12)

The §8 paragraph "The pattern" says: "On every rung the multiplicative side has grown into a program. The additive side is a heuristic, a theorem only over function fields, a partial spectral transfer, or absent." The paper calls this "an observation, not a tested claim", and it has no refutation condition. This file writes the criteria down before the table is reclassified against them.

## Criteria (fixed first)

**"Filled".** An additive cell is filled when the additive analogue of the rung's main multiplicative statement is an unconditional theorem over ℤ. Levels:

| Level | Meaning |
|---|---|
| 0 | absent |
| 1 | heuristic or conjecture |
| 2 | theorem conditional on RH or GRH, or with a relaxed object (for example almost-primes) |
| 3F | complete only over function fields |
| 3 | unconditional over ℤ |

**"Second dimension available".** Two readings are tested side by side.

- **(D-geo)** A geometric object of dimension ≥ 2 is available: a surface, cohomology, a function-field base. This is the reading of §7.
- **(D-avg)** The statement averages over at least one variable beyond the single fiber. Examples: a third prime in ternary Goldbach, the summation over s in Fujii, the family parameter in Katz–Sarnak, the interval in Goldston–Montgomery.

**Refutation condition, for each reading.** One of the following refutes that reading:
- a cell at level 3 on a rung where the reading says no second dimension is available;
- a cell at level ≤ 1 where the reading says one is available.

## Classification (author as arbiter, so no promotion above [S] is possible)

| Rung | Additive analogue of the main statement | Level | D-geo | D-avg |
|---|---|---|---|---|
| Product | every even s ≥ 4 has a prime cell (binary Goldbach) | 1 | no | no (one fiber) |
| | Chen: p + P₂ [Chen 1973] | 2 (relaxed object) | no | no |
| Phase | ternary Goldbach, by the circle method [Vinogradov 1937; Helfgott 2013] | **3** | **no** | **yes** (third prime) |
| Zero statistics | the plateau from prime pairs [Bogomolny–Keating 1996] | 1 | no | no (fixed h) |
| Zero set | zeros in the Goldbach average [Fujii 1991] | 2 (on RH) | no | yes (sum over s) |
| Operator | none | 0 | no | no |
| Family | mixed character sums [Deligne 1980] | 3F | yes | yes |
| Langlands | shifted convolutions, Kuznetsov | 2 (partial) | partly (automorphic) | yes (sum over h or n) |

## Verdict of the criteria (descriptive; the arbiter is the author)

- **D-geo is refuted by the phase rung.** Ternary Goldbach is an unconditional theorem over ℤ with no geometric second dimension. The §8 sentence, "the additive side is a heuristic … or absent", is false for the phase rung, because the circle method is a complete program for three primes.
- **D-avg survives every row.** Each cell at level 2 or above averages over an extra variable. Each cell at level 0 or 1 is a pointwise statement on a single fiber: binary Goldbach, the plateau for fixed h, the operator.
- **KS-19 and KS-24 are numerical support for the same line.** The zeros are clean in the average over s. Pointwise, they are only the image of ψ and sink into the noise as the range grows.
- **Boundary case: Chen.** Chen's theorem is pointwise, but it relaxes the object (P₂ instead of a prime). That is a different price than an average. It is recorded as level 2, which keeps it consistent with D-avg: no level 3.

## Proposed rewrite of "The pattern" (not yet in the paper)

The original reading, "fills in only where a second *geometric* dimension is available", is refuted by the phase rung. A sharper statement survives on this table: the additive side is settled only where an extra variable is averaged. Examples are the third prime, the sum over s, and the family. Every statement that stays on a single additive fiber remains open or heuristic: binary Goldbach, the plateau at a fixed h, the operator.

**Refutation condition.** An unconditional proof over ℤ of a pointwise statement on a single additive fiber at any rung refutes this. Binary Goldbach for all large s would be one.

This is still classified by the author and against the literature, so it is `[S]`. It is not a theorem about why binary problems are hard. The parity barrier is the known technical reason, and its relation to this reading has not been examined.

## References used

All are already cited in the paper except Vinogradov 1937 and Helfgott 2013. Helfgott's arXiv entry was checked: arXiv:1312.7748, "The ternary Goldbach conjecture is true". Vinogradov 1937 was not checked online and must be verified before it enters the paper.

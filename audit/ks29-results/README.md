# KS-29 results, 2026-12-12

The protocol, `../ks29-protocol-2026-12-12.md`, was committed before the run.

| | Prediction (base rate) | Result | Verdict |
|---|---|---|---|
| Gate | symmetry, row 1 = Λ, nonzero count | exact | passed |
| P1 | ⟨r̃⟩ < 0.50 | **0.503** | **refuted** |
| P2 | within the range of 20 Cramér controls | controls 0.454–0.501; prime **0.503** | **refuted** (z = 2.6) |

**Descriptive.** The controls have mean 0.479 and standard deviation 0.0095. The prime matrix has 481 zero eigenvalues and 1469 exact degeneracies. Its largest eigenvalue is 84.9, against 87.5 for the controls on average.

**Reading.** The base rate was refuted. The Dirichlet section of Λ has more level repulsion than the Cramér controls built on the same divisibility structure. Its value sits between Poisson (0.386) and GOE (0.531), not at GUE (0.600). This differs from KS-27, where the additive matrix showed no arithmetic imprint. In the multiplicative structure, Λ itself leaves an imprint.

**Caveat recorded post hoc, as an observation only.** Λ(p^k) = log p repeats, while the control weights log m are almost all distinct. Some of the 1469 exact degeneracies may come from these repeated values. The statistic discards zero spacings, so the comparison may be biased. A follow-up should test this by giving the control arm the same repeated values on prime powers. Until that is done, this is not an arithmetic finding. It is a refuted base rate with a possible confound. The result holds for one size n and one statistic.

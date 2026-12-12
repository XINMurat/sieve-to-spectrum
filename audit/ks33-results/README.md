# KS-33 results, 2026-12-12

The protocol, `../ks33-protocol-2026-12-12.md`, was committed before the run.

| p₀ | Gate (pseudo-primes 545–555) | Real ⟨r̃⟩ | Fake tables (20) | z | P1 (blindness) | Signal (|z| ≥ 3)? |
|---|---|---|---|---|---|---|
| 63 | passed (550–552) | 0.5035 | 0.464–0.494, mean 0.480 | 2.92 | **refuted** | no, **marginal** |
| 13 | **failed** (548–557) | 0.5035 | 0.474–0.509 | 1.94 | no verdict | — |

**Descriptive.** For p₀ = 63:
- the mean absolute difference between the sorted spectra of the real and fake tables is only 0.004;
- the number of exact degeneracies falls from 1469 to 1436 on average.

**Post-hoc observation, not tested.** The fake tables differ from the real one only by tiny perturbations of log p. Their spectra are almost identical, yet ⟨r̃⟩ falls in every one of the 20. One mechanism fits this:
- The perturbation can split exact degeneracies of the real table into very small but nonzero spacings.
- The statistic drops only spacings ≤ 1e-12, so these split spacings enter it.
- Small spacings pull r̃ down.

On this reading, the gap is about how the statistic handles degeneracies. It is not about where the primes sit. The fall in degeneracies (1469 → 1436) is consistent with this reading but does not prove it.

**Status.** The preregistered criterion classes p₀ = 63 as marginal, not a signal. Given the mechanism above, it is not presented as evidence that the spectrum sees the exact large primes. A clean test would use a statistic that is robust to degeneracy, for example one that merges spacings below a relative threshold set in advance, and would need its own protocol.

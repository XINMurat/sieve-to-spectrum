# KS-48 results, 2026-12-13

The protocol `../ks48-protocol-2026-12-13.md` was committed before the run.

## Run log

- **Run 1** crashed in N5: it drew z = 2 (the solution 1 + 1 = 2), and "a below c/2" has no value there. N1–N4 had already printed.
- The fix (reject such draws) was committed separately. **Run 2** gave the same N1–N4 values and completed N5, in 3.6 min.

## Verdicts

| baseline | r_∞ | p* |
|---|---|---|
| N1 (KS-47) | 0.144 | 3.08 |
| N2 (c log-uniform) | 0.167 | 3.23 |
| N3 (a log-uniform, favours the far branch) | 0.192 | **4.82** |
| N4 (a, b independent) | 0.138 | 2.95 |
| N5 (c from the S₈ z values) | 0.156 | **off the curve** (the prime residuals are not monotone; r_∞ lies above all of them) |

- **G** (N1 reproduces 3.08): passed.
- **P1** (every p* ∈ [2.5, 4]): **refuted** (N3, N5).
- **P2** (max/min ≤ 1.3): **refuted**.

By the protocol, "∞ ≈ 3" depends on the baseline, and **any identification with a constant (e, π) is dropped.**

## Reading

- **With the three size-generic baselines (N1, N2, N4), p* stays between 2.95 and 3.23.** It moves when the baseline changes what it assumes about the far branch (N3) or about the size of c (N5). So p* measures the data relative to a choice, not a constant of the data.
- **What survives in every baseline:** r_∞ > 0. S-unit structure adds to the spread at ∞ as it does at the primes. In N1–N4, ∞ falls inside the range of the small primes.
- **N5, post-hoc and flagged.** Drawing c from the S₈ values makes c itself S-smooth, which brings the excess at every prime close to zero (−0.10 … 0.00), while ∞ keeps an excess of 0.156. N5 was meant as a size match. It turned out to be a smoothness match, a different baseline from what the protocol intended. Read this way, the excess at the primes is explained by c being smooth, while the excess at ∞ is not. That cuts *against* "∞ is like a prime" on this baseline, and it is a candidate seed, not a finding.

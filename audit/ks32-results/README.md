# KS-32 results, 2026-12-12: gate failed twice, no verdict

The protocol, with Amendment 1, is in `../ks32-protocol-2026-12-12.md`.

| Run | Design | Pseudo-primes in the 4000 (gate requires 545–555) | Gate |
|---|---|---|---|
| 1 | q_i ~ U(p_{i−1}, p_i], p_0 = 1 | 88–444 | failed |
| 2 (Amendment 1) | q_1 = 2 fixed | 388–475 | failed |

**Diagnosis.** Each q_i is drawn below p_i, so every product shifts downward. More generalized integers then fall below any bound. The 4000 smallest elements cover a shorter range than 1…4000 and contain fewer pseudo-primes. The scheme matches the *counting function of the primes*, but not the *counting function of the integers*. The protocol meant to match the latter, and it matters more here.

**Status.** Neither run is interpreted. P1 is not evaluated: both runs show "inside the range" (z = 0.76 and z = 1.35), but each was computed on tables that fail the matching requirement. Both runs are kept.

**Next design (not run).** Choose generalized-integer systems whose integer counting function N(x) is matched, not π(x). Two ways to do this:
- (a) Index the matrix by every generalized integer ≤ 4000 instead of the first 4000, and let the matrix size vary.
- (b) Perturb only the primes above some p₀, keeping the small primes true, so that N(x) stays close to x.

Either requires a new protocol.

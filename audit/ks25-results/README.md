# KS-25 results, 2026-12-12

Protocol: `../ks25-protocol-2026-12-12.md`, committed before the run. Raw output: `results.json`.

| | Prediction | Result | Verdict |
|---|---|---|---|
| G1, G2 | δ_p identities; v_p(δ_p(n)) = k − 1 | exact | passed |
| P1 | κ_p = 1 for odd p, p² \| c | 616 990 cases, 0 exceptions | passed |
| P2 | κ₂ = 0 for 4 \| c | 633 817 cases, 0 exceptions | passed |

The KS-15 arithmetic derivative, n′ = n Σ v_p/p, captures the powerful part of c with median κ = 0. Buium's Fermat quotient δ_p captures the p-part of c every time p is odd. This is a two-line lemma that was recorded before the run and is now checked on 1.25 million (triple, prime) cases.

The capture fails every time at p = 2, where C₂ = −ab is odd. In 11 % of the triples whose c is not squarefree, c has two or more primes with exponent at least 2. For those triples, a single δ_p sees only its own prime.

**Reading for §7.** The "missing derivative" over ℤ does exist p-adically, but only one prime at a time, and not at p = 2. A derivative that served all primes at once would need a base over which ℤ has positive relative dimension. That is the missing base of §7, now with a concrete failure attached. This lemma is very likely known in Buium's framework; no novelty is claimed.

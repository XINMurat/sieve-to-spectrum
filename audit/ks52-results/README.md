# KS-52 results (demonstration), 2026-12-13

The protocol `../ks52-protocol-2026-12-13.md` was committed before the run. It took one run of 30 s.

## Verdicts

| arm | median gap 101–500 | median gap 2500–5000 | ratio | exponent | |
|---|---|---|---|---|---|
| A: ax + b on ℤ/P (KS-51) | 0.141 | 0.076 | 0.54 | −0.23 | — |
| B: SL₂(ℤ) on ℙ¹(𝔽_P) | 0.025 | 0.020 | **0.796** | **−0.092** | misses D1 and D2 |
| C: ax + b plus inversion | 0.072 | 0.067 | 0.93 | −0.028 | passes D1 and D2 |

- G (A reproduces KS-51): passed.
- **D1 and D2: refuted as preregistered**, because they required both B and C, and B missed: 0.796 against 0.8, and −0.092 against −0.05.
- By the protocol, the failure of B is recorded as "the tool or the reading is wrong". See below.

## Post-hoc check of arm B at larger P (not preregistered)

Median of B's gap over 5 primes just above each value:

| P ≈ | 500 | 2000 | 5000 | 20 000 | 50 000 | 100 000 |
|---|---|---|---|---|---|---|
| gap | 0.0220 | 0.0206 | 0.0200 | 0.0195 | 0.0195 | 0.0193 |

The gap flattens at about 0.019 from P ≈ 20 000 on. That is consistent with a uniform lower bound, which is the expander property. Between 100 and 5000 it is still settling. So the preregistered window was too short for B. The theorem is not in doubt; the demonstration's thresholds were set without knowing how slowly B converges.

## Reading

- **Inversion changes the decay.**
  - Without it (A), the gap falls like P^{−0.23}.
  - With it (C), the gap is nearly flat (exponent −0.03).
  - With inversion alone (B), the gap is small but levels off near 0.019 by P ≈ 20 000.
- This is what the known theory says. The ax + b group (the table's operations) does not expand. Adding x ↦ −1/x, which makes the group SL₂ and closes the line into ℙ¹, gives a gap that does not go to zero.
- The demonstration shows the contrast with our own tool. It is not new mathematics. Its preregistered form failed on arm B's slow convergence, and that failure is kept.

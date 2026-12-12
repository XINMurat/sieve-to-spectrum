# KS-40 results, 2026-12-13

The protocol `../ks40-protocol-2026-12-13.md` was committed before the run. It took one run, under 1 s.

## Verdict

| N | simplices | bars | prediction matches | Theorem 3.1 gate |
|---|---|---|---|---|
| 3000 | 1824 | 1214 | **no**: one extra bar | passed |
| 20000 | 12160 | 8104 | **no**: one extra bar | passed |

**D1 refuted as preregistered.**

The only difference, at both N, is the bar [1, 2) in dimension −1. The empty simplex is born at 1 and killed by the vertex 2. The protocol's rule excluded b = 1. Nothing is missing.

## Post-hoc reading (not preregistered)

- The extra bar is exactly what the rule gives for b = 1. Here b = 1 is odd and squarefree, ω(1) = 0, so the bar is in dimension −1, and it lies on [b, 2b).
- With "b ≥ 1" in place of "b > 1", the barcode matches the rule exactly at both N: 8104 of 8104 bars at N = 20000.
- So the structure D1 described holds. The preregistered statement failed on its boundary case, and that failure is recorded as such.
- What it means in log n: every hole lives exactly log 2. The holes are the odd squarefree numbers, and multiplying by 2 kills each one. D2's premise, the interval decomposition [b, 2b), now has its data. D2 itself is still a derivation to be written out.

# KS-22 results, 2026-12-12

The protocol, `../ks22-protocol-2026-12-12.md`, was committed before the run. The raw output is in `results.json`.

- Data: 12 349 zeros with 10⁴ ≤ γ ≤ 2·10⁴, taken from KS-17.
- Berry's scale: L_max = 11.2.

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate | Poisson Σ²(10) ∈ [9, 11]; GUE quadrature within 2 % of the asymptotic | 9.64; 0.742 against 0.742 | passed |
| P1 | D_GUE < D_GOE/2 | 0.023 against 0.089 | passed |
| P2 | mean Σ²_ζ/Σ²_GUE on L ∈ [0.5, 3] lies in [0.9, 1.1] | 0.903 | passed, at the edge |
| P3 | mean ratio on L ∈ [25, 50] ≤ 0.9 | **0.499** | passed |

## Descriptive

The ratio first drops below 0.95 already at L = 0.75. It is 0.78 at L = 5, and from L ≈ 13 on it stays between about 0.43 and 0.70. Over L = 25–50, Σ²_ζ lies between about 0.30 and 0.38, while Σ²_GUE rises from 0.67 to 0.74. In other words, the number variance stops growing and the GUE log curve keeps going.

The windows overlap, and only about 12 000 zeros are used. At large L there are only a few hundred independent windows, so single points scatter by roughly ±10 %.

**Post hoc, not preregistered.** The plateau level of about 0.35 is close to Berry's saturation value at this height, which is of order (1/π²)(log log(T/2π) + constant). The constant was taken from memory and has not been checked against Berry 1988. Before any claim is made, it should be checked against the source.

## Reading

- **Short range: GUE.** At short range the zeros behave like GUE, and clearly not like GOE (P1). This is the place where the analogy with uranium resonances, which follow GOE, breaks. For the "operator" rung it means that a Hilbert–Pólya operator would have no time-reversal symmetry.
- **Long range: saturation.** At long range the variance saturates. Its scale is set by the shortest prime, log 2. On the ladder, the universal part of the statistics belongs to random matrices, and the part where universality fails belongs to the primes, that is, to the multiplicative fiber.

This is a replication of Odlyzko 1987 and Berry 1985 and 1988. No novelty is claimed.

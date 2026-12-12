# KS-26 results, 2026-12-12

The protocol, `../ks26-protocol-2026-12-12.md`, was committed before the run.

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate | S(0) = ψ; FFT matches the direct sum | exact | passed |
| P1 | at least 17 of the top 20 lie within 1/N of a/q with q ≤ 30 | **20 of 20** | passed |
| P2 | \|S\|/P ∈ [0.95, 1.05] | every ratio lies in **0.9995–1.0005** | passed |

The top 20 are 0, 1/2, 1/3, 2/3, 1/6, 5/6, 1/5, 4/5, 3/10, 7/10, 2/5, 3/5, 1/10, 9/10, 1/7 and 6/7. Several of these fractions occupy two adjacent bins, because Nδ is not an integer and their weight is split between the two. The Dirichlet-kernel factor accounts for that split exactly.

The major arcs (q ≤ 30, |δ| ≤ 1/N) cover 834 of 16.8 million bins and carry 28.8 % of Σ|S|².

**Reading.** The operator rung has a concrete additive counterpart. Convolution by Λ on ℤ/N is diagonalised by the additive characters, and its spectrum sits at fractions with small denominators. The weight there is μ(q)/φ(q), which is the singular series, and it matches the measurement to 0.05 %. The multiplicative side runs the same Λ through Dirichlet convolution, where the singularities sit at the zeros. This is classical (Hardy–Littlewood, Ramanujan, Vinogradov). What is new is only its place in the table: the additive cell is filled, and the cell that stays empty is the multiplicative one (Hilbert–Pólya). The counterpart has a limit. T is not self-adjoint, and its spectrum is not a set of zeros.

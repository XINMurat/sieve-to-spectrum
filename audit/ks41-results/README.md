# KS-41 results, 2026-12-13

The protocol `../ks41-protocol-2026-12-13.md` was committed before the run.

## Run log

- **Run 1** crashed before any output. The code lacked the rank of the empty simplex (KeyError −1).
- The fix was committed separately. **Run 2** took 63 s.

## Gates

| Curve | D range | G1 (χ = Möbius from 1/Z) | G2 (Betti = shifted count) |
|---|---|---|---|
| A¹ | 1–15 | held | held |
| E1 (a = −2) | 1–14 | held | held |
| E2 (a = 0) | 1–14 | held | held |

The complex over a curve is shifted under degree order. Every β_k(D) equals the number of squarefree divisors of degree exactly D that avoid a fixed rational point and have k + 1 points. This is the exact analogue of Björner's Theorem 3.1. Here the window (n/2, n] becomes "degree exactly D", and the vertex 2 becomes a rational point.

## Prediction

**P1 held for both curves. D3's "only through χ" is refuted, as the protocol expected.**

β_0(D) compared with the α-free count:

| D | E1 | E2 | α-free (that is, ℙ¹) |
|---|---|---|---|
| 12 | 345 | 324 | 335 |
| 13 | 620 | 630 | 630 |
| 14 | 1160 | 1179 | 1161 |

The difference follows the term −(1/D) Σ μ(D/e) Re(2α^e). For E1, α = −1 + i, so α^D has period 8 in phase.

## Reading

- **Each Betti number carries α.** The α-free reference is the genus-0 curve, so the comparison says exactly this: an elliptic curve's Björner holes differ from the projective line's holes, and α is the whole difference.
- **For higher k the α share is large at these small D,** for example β_3(14) = 2380 for E1 against 1070 for the α-free count. The reason is that α already enters N₁ (5 points against 3). Over ℤ this has no analogue, because there is no "a" at degree 1.
- **This matches T1 over ℤ:** the zeros enter each β_k through the counts.
- **The D2 conclusion stands.** The holes are counted, and nothing acts on them.
  - Over a curve, Frobenius acts on the closed points, but it fixes each one, since a closed point is a Frobenius orbit. So it acts trivially on Δ_D.
  - α appears only through the point counts, never as an eigenvalue on H̃(Δ_D).
- **Weil's holes (H¹ of the curve, dimension 2) and Björner's holes (growing like 2^D) stay different objects.** The first is acted on by Frobenius. The second only counts what the first produces.

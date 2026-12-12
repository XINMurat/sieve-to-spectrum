# KS-17 results — 2026-12-12

Protocol: [`../ks17-protocol-2026-12-12.md`](../ks17-protocol-2026-12-12.md) (two amendments, both recorded before execution).
Script: `code/tohum17_cift_korelasyon.py`. Run log with versions, UTC times and SHA-256 hashes: [`log.json`](log.json).

**Gates: all passed.**

| Gate | Result | Threshold |
|---|---|---|
| G0 Riemann–Siegel vs `mpmath.siegelz`, 200 points | max error 7.9·10⁻⁶ | < 10⁻⁴ |
| G1 zeros found vs N(T), T = 20 000 | 22 491 = 22 491 | exact |
| G2 zeros 1–20 / 9 990–10 000 vs `mpmath.zetazero` | 0 / 2.3·10⁻⁷ | 10⁻⁶ / 10⁻⁴ |
| G3 GUE control (10 matrices) | PC dev 0.017, Poisson dev 0.169, FF dev 0.024, plateau 0.994 | P1, P2 tolerances |

**Predictions: both held (expected; both are known results).**

| | Zeros of ζ | Threshold |
|---|---|---|
| P1 pair correlation, mean abs. deviation from GUE | 0.029 | < 0.06 |
| P1 deviation from Poisson | 0.176 | ≥ 0.15 |
| P2 form factor, mean abs. deviation from min(τ, 1) | 0.040 | < 0.08 |
| P2 plateau mean, 1.2 ≤ τ ≤ 2.5 | 1.009 | [0.85, 1.15] |

**Descriptive.** The largest form-factor deviations sit just above τ = 1 (1.29 at τ ≈ 1.08, 0.83 at τ ≈ 1.03); the GUE control
shows none there. Finite-height arithmetic corrections near τ = 1 are known (Bogomolny–Keating), but this run did not test them.
The pair-correlation bins at u < 0.5 lie slightly below the GUE curve; also a known low-height effect, not tested here.

Scope: zeros at low height only. Nothing here is new; the run is a reproducible demonstration for Section 8 of the paper.

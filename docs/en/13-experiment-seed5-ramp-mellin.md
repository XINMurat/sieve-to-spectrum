# Experiment — KS-05: Mellin transform of a finite ramp sum

> **Current status (29 November):** the KS-05–08 series is complete; the four-experiment summary is in [piece 16](16-experiment-seed8-window-blindness.md). "Pending" statements below record the moment this report was written.

2026-11-29 · **Result: the recorded finite-computation and control criteria passed.**

> [Türkçe](../tr/13-deney-tohum5-ramp-mellin.md)

This is [K] **numerical internal consistency** within the stated scope. The historical Kıyas [S] seed is preserved. This is not a new theorem, RH/GRH verification or independent Lean kernel replay. No external prior-art search was conducted and no originality is claimed.

## Protocol, calibration, then targets

The [protocol](../../audit/ks05-protocol-2026-11-29.md) was written before calibration and target execution. Calibration used n=3, s=3 and 3+i at 40/60 digits. Its maximum error was 8.97×10⁻⁴⁴; the predetermined rule locked the tolerance at 10⁻³⁰. Criteria were not changed after seeing targets.

Targets: N=32; modulus 1 and all four modulus-5 characters; s=2,2+i. Modulus 5 uses generator 2 and exact fourth roots of unity. Ten combinations ran at both 40 and 60 digits. The trivial modulus-5 character tests only the **raw ramp**, without claiming that it meets CharFamily.adm.

## What was computed?

    I_N(s,χ) = ∫₁∞ [Σ_{n≤N} Λ(n)χ(n)max(y/n−1,0)] y^(−s−1)dy
    D_N(s,χ) = [Σ_{n≤N} Λ(n)χ(n)n^(−s)] / [s(s−1)]

Quadrature uses t=1/y on [0,1], split at t=1/n. The integrator evaluates the ramp sum itself, not the single-ramp closed transform. The reference evaluates the finite Dirichlet sum through a separate calculation path. Both paths share mathematical coefficients and mpmath arithmetic; this is not fully independent software verification.

Additional checks cover Λ(1)=0, Λ(4)=Λ(8)=log 2, Λ(6)=0 and multiplicativity of the modulus-5 characters. n=0 is explicitly excluded.

## Results

| Check | Outcome |
|---|---|
| Finite integral versus closed sum | 10/10 combinations at both precisions passed |
| Maximum absolute difference | 1.6043×10⁻⁴² |
| Change from 40 to 60 digits | At most 1.0903×10⁻⁴² |
| Single ramps (n=1,2,4; s=2,2+i) | 6/6 at both precisions passed |
| Replace Λ with log n on integral side only | 10/10 faulty controls distinguished |
| Replace χ with χ², modulus 5 j=1,2,3 | 6/6 faulty controls distinguished |
| Trivial-character cases invariant under χ² | 4/4 equality controls passed |
| Minimum faulty-control discrepancy | 0.0033774, above the locked 10⁻⁸ discrimination threshold |

Mutations were not applied to both sides: doing so would preserve the linear identity with different coefficients and conceal the error. These controls test sensitivity to the intended target coefficients.

## Truncation error is separate

For modulus 1 the finite sum was also compared with −ζ′(s)/(ζ(s)s(s−1)). Since Re s=2, Λ(n)≤log n and N≥3:

    |tail| ≤ (log N+1)/(N |s(s−1)|).

This follows by integrating the decreasing function log x/x² from N to infinity; the infinite series is not treated as finite.

| s | N | Observed error | Bound |
|---|---|---|---|
| 2 | 32 | 0.01443774 | 0.06977712 |
| 2 | 64 | 0.00779117 | 0.04030377 |
| 2 | 128 | 0.003880566 | 0.02285949 |
| 2+i | 32 | 0.006473579 | 0.04413093 |
| 2+i | 64 | 0.003484889 | 0.02549034 |
| 2+i | 128 | 0.00173592 | 0.01445761 |


All six errors lie below their analytic bounds. Observed decrease describes these six computations; monotonicity was not an acceptance criterion. Agreement around 10⁻⁴² in quadrature does not apply to series truncation errors around 10⁻²–10⁻³.

## Contribution and limits

The passage from Seed 3 to a smoothed Λχ sum and its Mellin kernel is numerically consistent on these finite examples. Prime-power weights and character selection materially affect the measurement. This exposes an analytic-transform route alongside frequency reading; no reader-learning outcome was measured.

Gchi correction terms, infinite L-series tails for modulus 5, continuation into the critical strip, Landau's criterion, VWin/Host and RH were not tested. KS-06's synthetic frequency–growth control is the next recommendation, not executed in this run. KS-07/08 also remain pending.

## Reproduction and records

- [Code](../../code/tohum5_ramp_mellin.py)
- [Calibration and locked tolerance](../../audit/ks05-results/calibration.json)
- [All raw results and source/code/protocol SHA-256 hashes](../../audit/ks05-results/results.json)

In a separate working copy with an empty audit/ks05-results directory, run:

```powershell
python code/tohum5_ramp_mellin.py calibrate
python code/tohum5_ramp_mellin.py run
```

The script refuses to overwrite existing records; preserve earlier results. It also hashes local riemann-lean sources, so those sources must be present. The script hard-codes the path as `C:/TRAE/riemann-lean/lean/src/...`; on another machine, change that line to your own copy. Changing it changes the script's SHA-256, so a new run regenerates its own calibration; the recorded results belong to the original script. Runtime: mpmath 1.3.0. Local date: 29 November 2026; raw timestamps are UTC.

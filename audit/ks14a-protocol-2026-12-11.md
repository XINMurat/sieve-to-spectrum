# KS-14a prospective protocol — 2026-12-11

Recorded before execution. Object: S(x) = Σ_{n≤x} rad(n), rad from the multiplication-table sieve, x ≤ 10⁷.

**Derivation used for the prediction (done by hand before running, not checked against literature).** rad is multiplicative and
Σ rad(n) n⁻ˢ = ζ(s−1)·G(s), G(s) = ∏_p (1 − u + p u² − p² u²)/(1 − u), u = p⁻ˢ. G(2) = C = ∏_p (1 − 1/(p(p+1))). Writing
G(s) = H(s)/ζ(2s−2), with H converging for Re s > 1, the poles of 1/ζ(2s−2) sit at s = 1 + ρ/2. Under RH these have real part 5/4,
so E(x) = S(x) − C x²/2 should carry oscillations x^{5/4}·cos((γ/2) log x + φ). First zero γ₁ = 14.1347 → angular frequency 7.067
in u = log x.

**Instrument gate (stop on failure).**
- G1: sieve rad equals trial-division rad for n ≤ 10⁴.
- G2: the pipeline below, applied to the synthetic signal x^{5/4}·cos(7.067 log x) + 3x, recovers its peak within ±0.2 of 7.067.

**Pipeline.** u on a uniform grid of 2¹⁴ points in [log 10³, log 10⁷]; x = ⌊eᵘ⌋; y(u) = E(x)/x^{5/4}. Detrend by least squares on
{1, e^{−u/4}, u·e^{−u/4}} (the O(x^{1+ε}) part). Hann window, zero-pad to 2¹⁸, angular frequency ω = 2π·f in u. Peak search in ω ∈ [2, 20].

**Targets.**
- A1: |S(x)/(C x²/2) − 1| < 10⁻³ at x = 10⁷ (C as a product over p ≤ 10⁷).
- A2 (preregistered spectral claim): the largest peak in ω ∈ [2, 20] lies within ±0.5 of γ₁/2 = 7.067. Refuted otherwise.
- Control A3 (must fail): the same pipeline where rad values are randomly permuted **within consecutive blocks of 1000** (numpy seed 0)
  must **not** put its largest peak within ±0.5 of 7.067. (One random control; reported as is.)
  *Amended before the first run:* the first draft permuted over all of [1, 10⁷], which would destroy the x² growth itself and make the
  control fail for the wrong reason. Block permutation keeps the local mean and removes only the arithmetic.

**Descriptive only:** the five largest peaks in [2, 20], compared with γ_k/2 for k = 1…5 (7.067, 10.511, 12.505, 15.212, 16.468).

Scope: finite x ≤ 10⁷; a spectral observation, not a test of RH. Preserve failures, hashes, versions and UTC timestamp.

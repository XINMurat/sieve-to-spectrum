# Experiment — KS-06: separating frequency from growth

> **Current status (29 November):** the KS-05–08 series is complete; the four-experiment summary is in [piece 16](16-experiment-seed8-window-blindness.md). "Pending" statements below record the moment this report was written.

2026-11-29 · **48/48 target cases and 16/16 group checks passed.**

> [Türkçe](../tr/14-deney-tohum6-frekans-buyume.md)

[K] This is numerical consistency within the recorded synthetic signal family. The historical Kıyas [S] seed is preserved. No result about actual prime data, multiple frequencies, L-functions or RH follows. External prior art was not searched; no novelty is claimed.

## Question and prospective protocol

Can signals sharing a frequency but having different growth exponents be distinguished by a separate envelope measurement? The [protocol](../../audit/ks06-protocol-2026-11-29.md) was written before calibration and target execution. Calibration used β=0.2/0.6, γ=12/18, u∈[0,6], eight cases. Targets differed: β=0.3/0.5/0.7, γ=14/21; u∈[2,8] and [8,14], with 2048 equally spaced samples per window, excluding the right endpoint.

The generated signal is exp(β(u−midpoint))cos(γu). Centering changes only overall amplitude, treated as unknown by the estimators. Twelve clean cases were supplemented by 36 noisy cases: additive Gaussian noise at 1% of signal RMS, using three fixed seeds (1729,1730,1731). Shared seeds create paired comparisons, not independent repetitions of every case.

## Three measurements

1. **FFT peak:** mean subtraction, Hann window, eightfold zero padding and log-amplitude parabolic interpolation, searching γ∈[8,28]. Padding adds no observations.
2. **Envelope growth:** fit cosine/sine/offset in eight equal blocks using the FFT frequency, then regress log block amplitude against block center. This is a separate growth statistic, not an independent frequency instrument.
3. **Full-signal fit:** nonlinear least squares in β,γ with amplitude, phase and offset solved linearly at every step. Initialization comes from FFT/envelope estimates. True β/γ are not supplied to the estimator. It uses the same 2048 observations but more computation and model structure; no capacity or efficiency superiority is claimed.

## Results and fixed thresholds

| Measurement | Acceptance threshold | Maximum error: 12 clean cases | Maximum error: 36 noisy cases |
|---|---:|---:|---:|
| FFT γ | 0.10 | 0.00010894 | 0.00146325 |
| Envelope β | 0.03 | 0.00178569 | 0.00376407 |
| Full-fit β | 0.01 | 1.11×10⁻¹⁶ | 0.00040979 |
| Full-fit γ | 0.02 | 3.55×10⁻¹⁵ | 0.00059724 |

All optimizations returned success. All eight calibration cases passed the same thresholds before targets; thresholds were not relaxed after seeing results.

Within each γ/window/noise group, β swept through 0.3,0.5,0.7. All 16 groups passed:

- FFT peak spread≤0.10: largest observed spread **0.00082576**.
- Ordered envelope estimates with adjacent gaps≥0.10: smallest observed gap **0.19824711**.

## Instrument controls

On the calibration signal β=0.6,γ=18:

- Multiply amplitude by 7: largest β/γ estimate change 3.33×10⁻¹⁶, below 10⁻⁷.
- Change β from 0.6 to 0.2: envelope estimate changes by 0.39994395; FFT peak changes by only 0.00003188.
- Change γ from 18 to 12: FFT peak changes by 6.00018266.
- Deliberately faulty constant β=0 estimator: rejected on all eight calibration cases.

These controls test sensitivity to relevant variables. A model matching the generating family fitting noiseless observations almost exactly is an expected self-check, not an independent scientific discovery.

![All 48 target cases](../../audit/ks06-results/frequency-growth.png)

The left panel shows FFT frequency errors at fixed γ; the right shows separate envelope estimates of β. Points can overlap; no target case was excluded.

## Connection to the ladder and Lean

[H] This sharpens the earlier theta-blindness observation: **peak location alone is not the operation measuring the growth exponent here.** It does not establish that the entire FFT spectrum carries no information about β; envelope, width and other spectral features are outside that claim.

The model illustrates why a Gm growth bound and an FFT peak carry different information. The envelope estimator does not prove an actual one-sided bound on Gm or its unbounded-scale growth. Multiple modes, phase cancellation, short windows and higher noise require separate prospective protocols. Actual prime data was not tested in this run.

KS-05 and KS-06 are complete; KS-07 (positivity/cancellation) and KS-08 (blindness outside windows) remain pending.

## Records and reproduction

- [Code](../../code/tohum6_frekans_buyume.py)
- [Calibration](../../audit/ks06-results/calibration.json)
- [48 cases, 16 groups and SHA-256 records](../../audit/ks06-results/results.json)

In a separate working copy with an empty audit/ks06-results directory:

```powershell
python code/tohum6_frekans_buyume.py calibrate
python code/tohum6_frekans_buyume.py run
```

Existing records are not overwritten. NumPy 2.4.4, SciPy 1.18.0; raw timestamps use UTC. Code/protocol hashes were checked against the result. The plot uses all target records and was visually inspected; it was not used for acceptance decisions.

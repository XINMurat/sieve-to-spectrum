# OK-01 results, 2026-12-12

Protocol: `../ok01-protocol-2026-12-12.md`, SHA-256 807478ee…a314b, written before the readers ran.

Frozen material:
- `paper/en/two-fibers.md`, c870c157…d9742
- `paper/en/explainer.md`, 66f50d38…373b8

The two readers, R1 and R2, were separate model sessions with no history. They read only these two files.

Scoring: the author of the paper scored the answers. This is a reference measurement, not a human result.

## Part A scores

| | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | T |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | right |
| R2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | right |

Q3 is the only explanation gap. Both readers wrote that the documents do not say why the zeros survive in the average but not pointwise, and both had to supply the mechanism from their own knowledge.

## Errors found in the text (both readers or checked against the text)

1. §5: "an unconditional version is now known" has no citation. Checked: none.
2. §8 table: the abstract and the explainer say seven rungs, but the table has six rows; there is no product row. Checked (R1).
3. The paper does not give the range of KS-09; only the explainer does (n ≤ 2000).
4. The paper does not say that KS-17 was preregistered or what its thresholds were (R2). The protocol exists in `audit/`.
5. Explainer badges:
   - the moiré-band identity is badged "theorem"; it should be badged as an elementary identity plus computation (KS-16);
   - Montgomery's ramp is badged "theorem" without "on RH";
   - "Nothing here is proved" contradicts the theorem badges; it should read "nothing new is proved".
6. §8 calls the difference fibers j − i = h "the additive fiber". This is a third family, not A_s from §1; the paper only notes that it shares the singular series.

## Open points (named by both readers, checked against the text)

| # | Open point | Kind |
|---|---|---|
| A1 | Mechanism: why averaging over s exposes the zeros (convolution, (ζ′/ζ)²) while G(s) − HL(s) does not | explanation, then a computation |
| A2 | Power analysis for the pointwise null: how large are the zero terms against the noise at 2·10⁶? Was the test able to see them? | computation |
| A3 | Amplitudes of the γ/2 peaks of Σ rad(n), including why γ₄/2 is weak: compute them from residues and compare | computation plus proof sketch |
| A4 | A rigorous (on RH) explicit formula for the error term of Σ rad(n), with a variance-matched null for KS-14c | theorem candidate |
| A5 | The source of the 4 % Hardy–Littlewood shortfall; the counting convention for G(s) | computation |
| A6 | Quantify "the defect is concentrated in high-quality triples" (Δ against q) | computation |
| A7 | The same spectral pipeline for the difference fibers π₂(x, h) − HL; the paper expects the zeros to enter via Goldston–Montgomery but has not measured it | preregistrable experiment |
| A8 | Operational criteria and a refutation condition for the ladder pattern ("filled", "second dimension") | design |
| A9 | Make "the missing surface and the missing derivative are the same missing base" precise (ℤ initial: Ω_{ℤ/ℤ} = 0 and ℤ ⊗ ℤ = ℤ) | statement |
| A10 | What an "additive counterpart" at the operator rung would even mean | open question |
| A11 | Fourier window, taper, resolution and peak uncertainties are not stated anywhere | reporting |

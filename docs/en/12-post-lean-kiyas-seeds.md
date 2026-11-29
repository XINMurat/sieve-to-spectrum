# Post-Lean Kıyas: new experimental seeds

> **Current status (29 November):** KS-05–08 have been run; results are in articles 13–16. The [S] and “not run” statements below preserve the original seed-generation record.

2026-11-29 · [S] Spekülatif / Speculative. Experiments have not been run.

> [Türkçe](../tr/12-lean-sonrasi-kiyas-tohumlari.md)

Goal: turn the new explanations into testable learning tasks. Four operators were used; Seeds 1–4 remain intact. New IDs are KS-05–08. All remain [S] because external prior art has not been searched; Mizan preregistration is pending. Reading local sources was not counted as a literature search.

Machine record (field values in Turkish): [YAML](../kiyas-seeds-2026-11-29.yaml).

## KS-05 — Ramp/Mellin transfer `[S]`

- **Operator:** O7
- **Claim:** Keeping Λχ coefficients in the same finite sum while changing the transform can connect direct summation to Mellin evaluation.
- **Illet:** Linearity of a finite sum and the common n^(−s)/(s(s−1)) transform kernel carry the transfer.
- **Breaking point:** Infinite tails, Re s≤1, trivial-character corrections and n=0 require separate treatment.
- **Cheapest refutation/control:** First use individual ramps n=1,2,4; then n≤32 with modulus 1 and modulus 5 characters, at s=2 and 2+i. Split quadrature at breakpoints and compare with the finite closed form. Include faulty log n weights and χ² substitutions as negative controls; not every faulty control is distinguishable at every point.
- **Prior art:** MellinRamp.lean (local release 2026); Seed 3 (2026). External literature on classical Mellin transforms and von Mangoldt/logarithmic derivatives has not been searched.

## KS-06 — Separating frequency from growth `[S]`

- **Operator:** O6
- **Claim:** Synthetic signals sharing a frequency may have distinguishable growth exponents β when measured separately from peak location.
- **Illet:** In log coordinates exp(βu)cos(γu) separates a carrier frequency and an envelope parameter.
- **Breaking point:** Multiple frequencies, cancellation, short windows and noise can defeat envelope estimation; synthetic success need not transfer to primes.
- **Cheapest refutation/control:** Use β=0.3,0.5,0.7 and γ=14,21 on u∈[2,8],[8,14], with 2048 samples per window. Start noiseless, then use fixed-seed noise. Measure FFT peak location and a separate envelope slope; compare against full signal fitting with the same sample budget. Do not supply β to the estimator.
- **Prior art:** s07_theta_korlugu.py (2026); classical amplitude modulation and exponential-signal estimation, external literature not searched.

## KS-07 — Cancellation without positivity `[S]`

- **Operator:** O3
- **Claim:** Without positive weights, two copies of the same character can cancel completely, so their aggregate cannot identify the component.
- **Illet:** Gm is linear in character contributions; coefficients +a and −a cancel copies of the same object.
- **Breaking point:** The signed family violates CharFamily.a_pos. It is neither cancellation in an admissible positive family nor a counterexample to RH.
- **Cheapest refutation/control:** Compare weights (1,1) and (1,−1) for a symbolic G and a symbolic pole c/(s−ρ), separating c≠0. Use an equal-term-count distinct-pole control: opposite weights cannot identically cancel different poles.
- **Prior art:** CharFamily.lean (2026); P01/P06 reading route (2026); external literature on logarithmic-derivative residues not searched.

## KS-08 — Blindness outside good windows `[S]`

- **Operator:** O2
- **Claim:** An instrument observing only good windows cannot distinguish functions identical there but growing differently between windows.
- **Illet:** Restriction from a global function to an observed subset loses differences supported outside that subset.
- **Breaking point:** Arbitrary functions need not satisfy L-function/Mellin/Landau assumptions; this control does not refute the window criterion.
- **Cheapest refutation/control:** Set Y_n=2^(3^n), λ=2 and W=∪[Y_n,Y_n²]. Let f=0 and g be 0 on W and x elsewhere. Choose points in the first three windows and gaps; verify equality inside and separation outside symbolically. Give the separate algebraic argument for the infinite construction rather than claiming finite sampling proves it.
- **Prior art:** WindowHypOfRpow.lean and MATEMATIKSEL-GECIS.md (2026); external literature on partial observation/identifiability not searched.

## Shared measurement contract

Planned arbiter: runtime; deterministic scripts have not been implemented. Validate instruments with known positive/negative examples before interpreting results. No model capacity is added; comparison arms use equal sample/term budgets. Numerical tolerances must be separately calibrated and locked in a Mizan preregistration; no result-driven threshold was selected here. Symbolic controls require exact equality. Failure to detect a faulty control calls for instrument/scenario repair, not immediate mathematical refutation.

Expectation: the classical structural controls work; transfer to the actual prime remainder is open. Three of the four earlier experiments were negative, one positive for internal consistency; that ratio is not a success probability for these synthetic tests. The approximately 9/9 novelty rejections in article 03 are a historical self-report, not re-audited here. No novelty or superiority is claimed. Effort is estimated as small control scripts; cost was not measured.

## All-pairs check

| A | B | Relation |
|---|---|---|
| KS-05 | KS-06 | independent |
| KS-05 | KS-07 | shared_illet |
| KS-05 | KS-08 | independent |
| KS-06 | KS-07 | independent |
| KS-06 | KS-08 | independent |
| KS-07 | KS-08 | independent |

Four seeds, three conservative structural groups: KS-05/07 share linearity; KS-06 tests parameter separation and KS-08 partial observation. This is not statistical independence. None requires another seed’s experimental result.

## Discarded ideas

- Ga=Gm=shaLen: similar names/types do not establish equality.
- VWin from a small (q,d) pair: analytic and scale conditions are missing.
- RH from FFT peaks: growth information and infinite quantifiers are missing.

Order: KS-05 → KS-06; KS-07/08 controls can be run separately. The documented kiyas_validate.py is absent from the installed skill package. YAML parsing and field/pair coverage were checked locally; no official Kıyas-validator pass is claimed. Structural validation does not establish idea quality.

## KS-05 execution result — 29 November 2026

Earlier “not run” statements record the design stage. [Result report](13-experiment-seed5-ramp-mellin.md) — Finite ramp/Mellin controls passed; KS-06–08 remain pending. No RH or Lean verification was performed.

## KS-06 — 29 November 2026

[Result report](14-experiment-seed6-frequency-growth.md) — 48 synthetic cases and 16 group checks passed. Earlier pending statuses are historical; KS-07/08 remain pending.

## KS-07 — 2026-11-29

[Result report](15-experiment-seed7-positivity-cancellation.md) — 14/14 symbolic checks passed. Positive weights alone are insufficient; residue structure matters. Earlier pending statuses are historical; KS-08 remains pending.

## KS-08 and series closure — 2026-11-29

[Result and four-experiment summary](16-experiment-seed8-window-blindness.md) — 18/18 checks passed. KS-05–08 are complete; earlier pending statements are historical. Results concern finite/synthetic/symbolic controls, not RH or Lean verification.

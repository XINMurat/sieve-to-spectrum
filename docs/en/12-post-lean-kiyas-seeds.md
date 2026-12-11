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


## After the shortened proof: KS-09–11

2026-11-29 · [S] Speculative. Experiments have not been run. Source: the six ideas common to both versions ([addendum to article 11](11-alpoge-proof-and-the-ladder.md#after-the-shortened-proof--29-november-2026)).
Machine record: [YAML](../kiyas-seeds-2026-11-29-ks09-11.yaml). No external literature search; the classical names below are knowledge from outside the documents.

### KS-09 — Chebyshev's principle: an upper bound from divisibility `[S]`

- **Operator:** O7
- **Idea:** 4 (size against divisibility), its smallest instance.
- **Claim:** An integer divisible by many primes but not large bounds the sum over those primes from above. The central binomial coefficient
  C(2n, n) is divisible by every prime in (n, 2n] and is below 4^n; hence θ(2n) − θ(n) < 2n log 2.
- **Cause:** Divisibility gives a sum in logs (Σ log p ≤ log C(2n, n)); size gives an upper bound in logs (log C(2n, n) < 2n log 2). The clash bounds the sum.
- **Breaking point:** This is an upper bound; it gives neither the prime number theorem nor an RH-type error term. Divisibility is used at the first power only.
- **Cheapest refutation/control:** For n ≤ 10⁵ check in exact integers that Π_{n<p≤2n} p divides C(2n, n) and that θ(2n) − θ(n) < 2n log 2. Broken controls: (n/2, n] instead of (n, 2n] (divisibility must fail); 3^n instead of 4^n (the bound must fail somewhere).
- **Prior art (outside the documents):** Chebyshev 1852; Erdős's proof of Bertrand's postulate. The shorter proof's literature section names Pritsker 2005 (the Gelfond–Schnirelman method) [K].

### KS-10 — Stepanov's method at toy scale `[S]`

- **Operator:** O6
- **Idea:** 3 and 4 (forced divisibility + size), over a finite field.
- **Claim:** An auxiliary polynomial of bounded degree with high-order zeros at the points of y² = f(x) over 𝔽_p gives an upper bound of the form p + O(√p) for the number of points.
- **Cause:** A zero of order ℓ at each point makes the total number of zeros ℓ·N; if the degree is D, then ℓ·N ≤ D. With degree and order tuned to p, the bound comes down to order √p.
- **Breaking point:** Showing the auxiliary polynomial exists needs a linear-algebra dimension count; at small p the constants may dominate. This toy does not test RH over ℚ.
- **Cheapest refutation/control:** First, for p ≤ 200 and a few elliptic curves, count N and check |N − (p + 1)| ≤ 2√p (Hasse). Then, for small p and fixed ℓ, D, build the linear system of conditions and check, in exact arithmetic, that a nonzero solution exists and the zero-count bound holds. Broken control: drop the order condition and watch the bound move to p.
- **Prior art (outside the documents):** Stepanov 1969; Bombieri 1973 (cited by the shorter proof [K]); Schmidt's lecture notes.

### KS-11 — Gain against cost: why ½ `[S]`

- **Operator:** O3
- **Idea:** 5 (iteration and the exponent ½).
- **Claim:** In an error model whose gain grows linearly in m and whose cost grows like m^k, the best m and the resulting exponent depend on k. For
  R(m) = (α m^k + β x) / (m x), m* ∝ x^(1/k) and R* ∝ x^(−1/k); at k = 2, m* ∝ √x and R* ∝ x^(−1/2).
- **Cause:** The m in the denominator is the linear gain; m^k in the numerator the accumulated cost, β x the error without iteration. A zero derivative gives the best balance.
- **Breaking point:** This is a cartoon. In the shorter proof m ∈ [√x, 2√x] and R ≤ φ(q₀) log⁶ b / m + … [K]; the real error terms, scales and constants are not in the model. It only points at where ½ could come from.
- **Cheapest refutation/control:** For k = 2, 3 and x = 10³…10⁹ find m* numerically; measure the slope of log R* against log x and compare with −1/k. Broken control: make the gain √m instead of m and watch the slope change.
- **Prior art:** Rubinstein's outline of the shortened proof, Step 10 ("gain linear in m, costs quadratic") [K, external source]; classical optimisation.

### Pair check

| A | B | Relation |
|---|---|---|
| KS-09 | KS-10 | shared_illet (divisibility against size) |
| KS-09 | KS-11 | independent |
| KS-10 | KS-11 | independent |

Two independent groups: KS-09/10 test the same principle in two settings (integers, a finite field); KS-11 the parameter balance. Suggested order: KS-09 → KS-11 → KS-10 (the most expensive).

## KS-09–12 — 29 November 2026

KS-09–11 and article 11's pending proposal KS-12 were run: [KS-09](17-experiment-seed9-chebyshev-principle.md) 5/5, [KS-10](18-experiment-seed10-stepanov-ingredients.md) four of four ingredients (the method itself open), [KS-11](19-experiment-seed11-gain-cost.md) 4/4, [KS-12](20-experiment-seed12-auxiliary-primes.md) 5/5. The "not run" statements above record the design moment.

## After the abc announcement: KS-13

2026-12-11 · [S] Speculative. Not run. Source: the 7 December 2026 abc announcement (Lean statements only, every proof a `sorry`; see [the 11 December addendum to article 11](11-alpoge-proof-and-the-ladder.md#update--11-december-2026-build-axioms-and-anygeometry)) and the closed-formula question from the ladder's first rung.
Machine record: [YAML](../kiyas-seeds-2026-12-11-ks13.yaml) (Turkish). Outside literature not searched. This seed does not test the announced proof.

### KS-13 — abc quality on the multiplication-table fiber `[S]`

- **Operator:** O6
- **Starting question:** The first rung hoped to find radicals through a closed sum formula and go from there to the primes and to Goldbach. Divisor sums do give such a formula (log rad n = Σ_{p|n} log p). But its cost is the sieve itself; the order-of-magnitude lesson of §5 holds here too. abc does not find the radical; it uses it. It puts a ceiling between addition (a + b = c) and multiplication (rad).
- **Illet:** The multiplication table's smallest-prime-factor sieve gives rad(n) for every n up to N, in bulk and cheaply. A multiplicative quantity can then be read on the addition fiber (a + b = c): the quality q = log c / log rad(abc). §3 and Seed 4 showed that the addition fiber cannot be read through the spectrum. KS-13 reads the same fiber through the radical.
- **Preregistered claim (written before any result):** Quality comes from multiplicative, not additive, structure. **P1:** in **at least 90 %** of triples with q > 1.2, rad(x)/x ≤ 1/10 holds for at least two of a, b, c.
- **Refutation condition:** If the P1 share falls below 90 %, the claim is refuted. The thresholds (1.2; 1/10; 90 %) are locked now and are not changed after the result.
- **Breaking point:** Finite N. The threshold rad(x)/x ≤ 1/10 is an arbitrary proxy for "powerful". It says nothing about abc, Goldbach or whether the announcement is correct.
- **Cheapest refutation/check:**
  1. *Sieve correctness:* for c ≤ 10⁴, rad from the smallest-prime-factor sieve and from trial division must agree for every n.
  2. *Known triple:* 2 + 3¹⁰·109 = 23⁵ (rad = 15042, q ≈ 1.6299) must be reproduced. This was checked by hand beforehand.
  3. *Main measurement:* all triples a < b with gcd(a, b) = 1 and c ≤ 10⁴; the q distribution, the set q > 1.2 and the P1 share.
  4. *Broken control A:* without the gcd condition, trivial triples such as 2ᵏ + 2ᵏ = 2ᵏ⁺¹ should make q unbounded. This shows why coprimality is needed.
  5. *Broken control B:* with n in place of rad, every triple should have q < 1 (c < abc). This shows that the radical carries the measurement.
- **Prior art (outside the documents, not searched):** Masser–Oesterlé 1985; the ABC@Home lists of high-quality triples; the Alpöge announcement, 2026-12-07 (statements only).

### Pair check

| A | B | Relation |
|---|---|---|
| KS-13 | Seed 4 | shared_illet (reading the addition fiber with multiplicative structure) |

KS-13 is independent of the other KS seeds. It reads the same fiber as Seed 4 with a different instrument.

## KS-13 — 11 December 2026

[Result report](21-experiment-seed13-abc-quality.md) — gates and both broken controls passed; P1 refuted (19/22 = 86.4 % < 90 %). The "not run" statement above records the design moment.

## After abc: KS-14a/b

2026-12-11 · [S] Source: the question "if numbers are shadows" and the absolute-shtuka intuition. Machine record: [YAML](../kiyas-seeds-2026-12-11-ks14.yaml) (Turkish).

- **KS-14a — The spectrum of the radical sum (O3).** E(x) = Σ rad(n) − C x²/2, C = ∏(1 − 1/(p(p+1))). Normalised by x^{5/4}, the largest peak in log x should sit at γ₁/2 ≈ 7.067. Breaking point: the derivation was done by hand; the log range is short; lower-order terms may leak. Controls: synthetic-signal gate, asymptotics, shuffled rad. [Protocol](../../audit/ks14a-protocol-2026-12-11.md).
- **KS-14b — Mason–Stothers with the multiplication-table sieve (O6).** Over 𝔽₂ (degree ≤ 10) and 𝔽₃ (degree ≤ 6), coprime triples with a nonzero derivative should never break max deg ≤ deg rad(abc) − 1; triples of p-th powers should break it. Breaking point: a finite recount of a known theorem. [Protocol](../../audit/ks14b-protocol-2026-12-11.md).

Pairs: KS-14a and KS-14b are independent; KS-14b and KS-13 read the same measure in two settings (shared_illet).

**Result (2026-12-11):** [Report](22-experiment-seed14-two-faces-of-the-shadow.md) — KS-14a: A1 and A2 passed, control A3 did not work because of a design error. KS-14b: 0 violations (2.6 million triples), the control broke as expected.

## After abc: KS-15

2026-12-11 · [S] Source: the question "can the fibers of the multiplication table replace the curve product for the derivative?" Machine record: [YAML](../kiyas-seeds-2026-12-11-ks15.yaml) (Turkish).

- **KS-15 — The table derivative and the additivity defect (O6).** With the arithmetic derivative (c_p = 1/p), Δ = c′ − a′ − b′ is almost never zero; W_ab misses most of the powerful part of c (median κ < 0.5); the relative defect is smaller in high-quality triples. Positive control: κ_F = 1 in 𝔽₂[t]. Breaking point: one derivative; T3's direction is speculative. [Protocol](../../audit/ks15-protocol-2026-12-11.md).

Pair: KS-15 and KS-14b read the same Wronskian step in two settings (shared_illet).

**Result (2026-12-11):** [Report](23-experiment-seed15-table-derivative.md) — gates and T1–T3 passed; median κ = 0 over ℤ, κ_F = 1 for every triple in 𝔽₂[t].

## After abc: KS-16

2026-12-11 · [S] Source: the question "what shape forms as r approaches 1" (01 §2 addendum). Machine record: [YAML](../kiyas-seeds-2026-12-11-ks16.yaml) (Turkish).

- **KS-16 — Moiré bands and prime indices (O6).** The bands of the r = 1 + ε deformation are addition fibers. Expected negative: the bands carry no information beyond r(s) and the Hardy–Littlewood main term. Control: 200 shifted band copies preserving parity. Breaking point: one threshold (0.02), approximate HL, five ε. [Protocol](../../audit/ks16-protocol-2026-12-11.md).

Pair: KS-16 and Seed 4 read the same addition fiber with two instruments (shared_illet).

**Result (2026-12-11):** [Report](24-experiment-seed16-moire-bands.md) — gates and P1 passed; the bands carry no information beyond r(s) (the same negative result as Seed 4).

**KS-14c (2026-12-11):** KS-14a's control was rebuilt under a new preregistration and the window extended to 10⁸: five of five peaks at γ_k/2, 0/200 null copies matched. [Result](22-experiment-seed14-two-faces-of-the-shadow.md#ks-14c--the-control-redone-properly-2026-12-11)

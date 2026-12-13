# Alpöge's Lean Proof and the Fiber Ladder

*A map of which rung of the ladder the Lean 4 RH/GRH claim of November 2026
lands on.*

> 🌐 **Dil / Language:** [Türkçe](../tr/11-alpoge-ispati-ve-merdiven.md) · **English**

> **29 November update:** The initial map below is historical. Corrections, source trails and proposed experiments appear in the update near the end.

---

## About this piece

On 20 November 2026 Levent Alpöge released a proof of the Riemann Hypothesis
and of the Generalized Riemann Hypothesis for Dirichlet L-functions **as Lean 4
code only**: 175,187 files, about 17.5 million lines, no paper in prose. This
piece relates that code to the ladder.

**This is not an assessment of the proof.** Nothing here says whether it is
correct. At the time of writing (26 November 2026) the full build and
`#print axioms` had not been run, and no independent expert review existed.

Sources and method:

- Code: the `tamnd/riemann-lean` mirror (file-by-file identical to the release,
  per the mirror owner).
- Structure: a text-level scan with [Röntgen](https://github.com/XINMurat/rontgen)
  (no build needed): import graph, declaration outline, trust inventory.
- Exposition: 5 of the 11 chapters of the community site riemann.tamnd.com
  (trunk, galois-row, vwin, weil-bound, theta-matching) and its trust page.
  The mirror owner wrote it, not the author, and it is itself unreviewed.

Evidence tiers as in the audit file: **[K]** measured/read, **[H]** plausible
hypothesis, **[S]** speculative.

---

## What is claimed [K]

`Statements.lean` builds four statements on Mathlib's
`DirichletCharacter.LFunction`; the fifth is Mathlib's own `RiemannHypothesis`:

| Lean name | Content |
|---|---|
| `riemannHypothesis` | non-trivial zeros of ζ lie on Re s = ½ |
| `LFunction_ne_zero_of_half_lt_re` | L(s, χ) ≠ 0 for every χ, Re s > ½ |
| `LFunction_eq_zero_re` | every zero in the critical strip lies on Re s = ½ |
| `LFunction_eq_zero_re_of_isPrimitive` | the same, primitive characters |

This is **the object of Seed 3** (`05-experiment-seed3-dirichlet-characters.md`):
the family the Möbius structure was carried over to. Same object, entirely
different method.

---

## The trunk: where the proof stands on the ladder

According to the community exposition [H — exposition unreviewed]:

1. RH ← zero-freeness of ζ for Re s > ½ (classical step, Mathlib only).
2. ← **EveryCharacter**: GRH for all Dirichlet characters. Imprimitive ones
   by Euler factors, primitive ones by a separate route.
3. ← **The Galois row (Row0b)**: ℓ-adic Galois representations for cuspidal
   representations of GL_a over CM fields, compatible with local Langlands.
4. Supports: **theta lifts** between unitary groups (Siegel–Weil), a **window
   bound** (VWin) on Tate–Shafarevich lengths over cyclotomic fields,
   **arithmetic positivity** on Shimura towers (WeilBound), and a Landau-type
   zero-free criterion.

The code confirms the chain [K]: `Main` → `Supplements.Kernels.MainTheoremsAll`
→ … → `Development.AutomorphicArithmetic.CharacterBoxes.MainConclusion` →
`RiemannHypothesisOfEveryCharacter`.

**On the ladder:** the proof sits entirely on **rung 7** (Langlands, automorphic
and Galois representations) and descends from there to rung 4 (zeros). Rungs
1–3, 5 and 6 do not appear on the path.

---

## Rung by rung

| Rung | Object on the ladder | In the proof | Tier |
|---|---|---|---|
| 1 | d(n), multiplication table, sieve | Absent. "Sieve" path hits are `Cosieves` (category theory) | [K] |
| 2 | phase, equidistribution | Not seen | [H] |
| 3 | GUE, Montgomery | Absent. "GUE" path hits are coincidental letter strings | [K] |
| 4 | zeros, explicit formula | The target. Not the explicit formula itself, but a Guinand–Weil-type function and a Landau-type criterion | [H] |
| 5 | operator, Hilbert–Pólya | Absent | [H] |
| 6 | family, Katz–Sarnak | Not by name. The whole Dirichlet family is handled at once, arithmetically rather than statistically | [H] |
| 7 | Langlands frame | **Main body**: `AutomorphicArithmetic`, `AutomorphicSpectrum`, `ThetaCorrespondence`, local Langlands, base change | [K] |
| §8 | Weil, function fields | **Name match, not content**: `WeilBound` is neither Weil's explicit formula nor RH for curves; `CharZeroFunctionField` is the function field of a variety | [K] |

### False friends [K]

The most dangerous trap for a reader of this work is one word naming two
objects:

- **θ:** the θ of `s07_theta_korlugu.py` is a normalisation exponent (x^θ).
  The proof's theta is **theta functions and theta lifts** (Weil
  representation, Siegel–Weil). It appears in 18,663 file names; none is our θ.
- **Weil:** the Weil of §8 is RH for curves and the positivity criterion. The
  proof's "Weil" is mostly the Weil group, Weil pairing, Weil representation.
  The community site says outright that `WeilBound` does not contain the
  explicit formula.
- **Zeta:** the "Zeta" in 564 files is mostly local zeta integrals.
- **Explicit:** "ExplicitConstants", not the explicit formula.

---

## The real question: how is the gap crossed?

The ladder's central observation was that every upper rung hits the same
**function-field / number-field gap** (§8, 09). The proof does **not** cross it
from the function-field side [H]: the chapters read contain no transfer of
Weil's curve proof to number fields, no Frobenius analogue, no Connes-type
arithmetic site.

Instead the route appears to be [S]: stay on the number-field side and build
the zero-free region directly from the parts of Langlands reciprocity that are
known or proved in this library (Galois representations, theta lifts,
automorphy in small rank) together with arithmetic-geometric positivity
(Arakelov-type volume slopes).

If so, two consequences for the ladder follow [S]:

1. **The generating rule pointed the right way:** "what generates this
   object?" climbed to rung 7, and the proof descends from there.
2. **The "missing dimension" diagnosis did not describe the route:** the
   ladder implied the crossing would come from the function-field analogy. The
   proof (as claimed) proceeds on the number-field side without that bridge.
   This can be read as a **preregistered test** of the sentence in 09, "every
   rung hits the same gap": if the proof holds, the sentence should be revised
   from "hits" to "looked uncrossable by the function-field route".

---

## What Röntgen saw and did not see

Measured [K]:

- All 175,187 files read; 753,569 file-to-file imports resolved, 156,253 into
  Mathlib, 0 unresolved.
- **Every module is in the import cone of `Main`** (longest chain 43 steps).
  So the file-level cone does not answer "which part is really used".
- The text scan finds **no** `sorry`, `admit`, `axiom`, `opaque`, `unsafe`,
  `native_decide`, `implemented_by` or `extern`. This agrees with the trust
  page's scan. It is not the final word; that comes from `#print axioms` after
  a build.
- Half the mass (`Development/AbelianVarietyTheory`, 8.2 million lines) is in
  the theory of abelian varieties.

What it cannot see:

- Which theorem depends on which lemma (tactics and type classes are invisible
  in text). That needs a build: an estimated 350–2,300 worker-hours.
- Whether the proof is correct.

---

## Addendum: from the reading rounds (26 November 2026)

The map above was drawn from file and module names. The code itself was then read with Röntgen's reading half, in four
rounds down the chain from `Main.lean`: about 1,060 lines (0.006% of the code), seven module notes in Turkish, every
sentence cited to `file:line`. A blind second reader checked round 1 only (11 of 12 sentences held); rounds 2–4 are
author-checked `[H]`. The notes and citations are on Röntgen's example page:
<https://xinmurat.github.io/rontgen/ornekler/riemann-lean.html>.

- **One intermediate claim [K]:** all five main theorems rest on `EveryCharacter`: for every Dirichlet character,
  L(s, χ) ≠ 0 for Re s > ½. The descent to RH is classical (functional equation, Gamma factor, Euler product for
  imprimitive characters). The depth of the proof sits entirely on the family of Dirichlet characters: Seed 3's object.
- **Prime pairs, but not a sieve [K]:** the window bound (VWin) is defined over prime pairs (q, d): q ≡ 3 (mod 8),
  d ≡ 7 (mod 16). The pair enters a "host" structure; the modulus is N = lcm(2^(e+2), m) · q · d (m the character's modulus) and the subgroup is cut out
  by **squares** mod q and mod d (Jacobi symbols = 1). What is counted is not primes but Galois-cohomology lengths over the
  characters of the **auxiliary abelian field** that this subgroup selects. The primes are not sifted; they pick a field
  through quadratic-residue conditions.
- **For the ladder [H]:** the rung-1 finding "no sieve" stands. But the contact with Seed 3 is closer than expected: the
  proof uses Dirichlet characters and quadratic residues to build auxiliary fields that constrain the zeros. Seed 3's
  numerical experiments (character averages, Möbius structure) could be set beside the character sets of these fields:
  how many even characters a pair (q, d) gives, how their Möbius-weighted sums behave.
  *(29 November: run as [KS-12](20-experiment-seed12-auxiliary-primes.md).)*
- **The "literature" layer [K/H]:** the window bound is assembled from dozens of published theorems by name
  (Bernstein–Zelevinsky, Jacquet–Shalika, Clozel purity, Artin reciprocity). The bodies read show they are not added as
  hypotheses but rest on terms proved in the library; those terms were not read, and the final word is `#print axioms`.

## Suggestions for this work

> This section preserves the 26 November proposals. Updated priorities and KS-05–08 appear in the 29 November addendum below.

- **Candidate next experiment [S]:** put Seed 3's numerical Dirichlet-character
  experiments beside the primitive/imprimitive split in the proof's
  `CharacterBoxes` layer. The proof's Euler-factor step may be looking at the
  same question as Seed 3's transfer of the Möbius structure.
- **Note for 09:** settle the preregistered test above once the proof's status
  is clear (build + `#print axioms` + expert review).
- **Claim to add to the audit:** "every upper rung hits the same gap" should
  drop below [H] if this proof is accepted.

---


## Update — 29 November 2026: from character sums to growth bounds

This addendum compares the 26 November map with the 28–29 November source explanations. [K] means a definition or record was directly inspected, [H] an interpretive connection, and [S] an untested experiment. No full Lean build, kernel replay or complete proof audit was performed. In the inspected local Git history, 54f24d40f → b9b67d18a adds export tooling and a plan, without changing lean/. The new development is chiefly explanatory and dependency data.

### Two corrections to the earlier map

- [K] Text scanning cannot fully recover declaration dependencies, but selected proof bodies in downloaded export data can now be inspected. P01 traces a route from the main result through classSel to family construction using source/export records. Reading that data is not independent kernel verification. Unqueried targets are not dependency-free leaves.
- [H] “Entirely on rung 7” compressed the earlier reading too far. The upper arithmetic/geometric structure relates to rung 7, while the descent now exposes character orthogonality, von Mangoldt sums, Mellin transforms, growth bounds and Landau's method. This does not establish a sieve, GUE or Hilbert–Pólya mechanism. The test of “every rung hits the same gap” remains open.

### From Seed 3 to ramps and Mellin transforms

[K] CharFamily.lean:10–46 defines

    rampχ(y) = Σ[n≤⌊y⌋] Λ(n)χ(n) max(y/n−1, 0)
    Gm(y) = Σ_i a_i Re Gchi(χ_i,y),  a_i > 0.

Gchi adds analytic corrections: −y log y+(1+γ)y for the trivial character, and y·L′(1,χ)/L(1,χ) otherwise. CharFamily also requires N_i=1 or χ_i≠1, so an arbitrary trivial character at composite modulus cannot simply be inserted into that family.

[K] MellinRamp.lean:10 states, for n≥1 and Re s>1,

    ∫₁∞ max(y/n−1,0)y^(−s−1)dy = n^(−s)/(s(s−1)).

P06 explains the route from the Λ-weighted series to a logarithmic derivative and the conditions for exchanging summation and integration. The single-ramp identity does not license an unconditional interchange of an infinite sum and an integral.

[H] This gives a concrete continuation of Seed 3's prime-zeta/log L route: prime sums → Λ sums including prime powers → ramp smoothing → Mellin/logarithmic derivative. It is a pedagogical connection among classical objects, not a new theorem claim.

### Frequency and growth answer different questions

[K] s07_theta_korlugu.py compares FFT peak locations under different normalizations of the same data. CoreGm.lean:12 instead derives Gm(x)≤x^(1/2+(eD+eL+7)ε), eventually, from EAtH and CoreAtH inputs. This is a one-sided bound on a real sum, not a bound on |Gm|.

[H] FFT peaks and a growth exponent capture different information. The source route does not refute the earlier experiment; it explains how growth information absent from that measurement enters a zero-free criterion. In the synthetic signal x^β cos(γ log x), γ is frequency and β is envelope growth. This model is neither the actual zeta remainder nor a counterexample to RH.

[K] WindowHypOfRpow.lean:27 assumes arbitrarily late windows [Y,Y^(1+δ)] on which the bound holds, not a bound at every sufficiently large x. WindowHyp in CharFamily.lean bounds a weighted integral of a nonnegative majorant. Observing finitely many good windows does not verify those quantifiers.

### Place weights and log p

[K] DataArith.lean:39–40 defines lw(w)=log N(w)/[K:ℚ]. P03 traces the normalization Σ_{w|p}lw(w)e(w)=log p under the stated conditions. [H] This connects pedagogically to this project's Λ and normalization discussion: place contributions acquire a logarithmic unit per prime. If the local contributions differ, the weight identity alone does not collapse the entire sum to one common contribution.

[K] Ga, Gm and shaLen are different objects. Ga's gain−tau structure and drop filter do not imply Ga≥0 in general. Tracing the fills transfer in P01 does not establish every geometric estimate for gain/tau or validate the main proof.

### Proposed experiments — not yet run

1. **KS-05 [S]: ramp/Mellin transfer.** Compare a finite Λχ sum by direct evaluation and piecewise integration, then assess truncation/tail errors separately. Check prime powers and y=n boundaries first. This continues Seed 3.
2. **KS-06 [S]: frequency versus growth.** Use synthetic signals with known β,γ to compare FFT and envelope estimation at equal sample budgets. Pass controls before using prime data; do not infer RH from finite observations.
3. **KS-07 [S]: positive-weight cancellation control.** Duplicate a character and compare equal positive weights with opposite signs. Test how removing positivity can erase information in the aggregate, without assuming actual L-zeros exist in a forbidden region.
4. **KS-08 [S]: blindness outside good windows.** Construct two synthetic functions identical on good windows but with different growth between them. Test whether window-only measurement distinguishes global behavior. This does not refute Landau's criterion: arbitrary functions need not satisfy its analytic assumptions.

Start with KS-05, then KS-06. KS-07 and KS-08 are inexpensive controls on the limits of transfer. Full contracts, discards and pair relations: [new Kıyas seeds](12-post-lean-kiyas-seeds.md). These are neither locked Mizan preregistrations nor experimental results.

Defer the auxiliary (q,d) experiment: residue classes alone omit q | d+1, size windows and analytic PairGood conditions. Two small primes do not construct valid Host/VWin data.

### Local source trail

Paths below are relative to riemann-lean. Röntgen outputs are local working records, not asserted to be permanent published sources:

- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean:10–46
- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/MellinRamp.lean:10–11
- lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean:27
- lean/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean:12
- lean/src/Formalism/LocalRingCardinality/DataArith.lean:39–40
- rontgen-out/okuyucu-simulasyonu/yol-plani/P01-KAPANIS.md, P03-LW-NORMALIZASYON.md, P06-ANALITIK-ALTYAPI.md, OKUMA-YOLU.md — frozen copies are published (in Turkish): [P01](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P01-KAPANIS.html#tr), [P03](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P03-LW-NORMALIZASYON.html#tr), [P06](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/P06-ANALITIK-ALTYAPI.html#tr), [reading route](https://xinmurat.github.io/lean-reader/okuyucu-simulasyonu/yol-plani/OKUMA-YOLU.html#tr); every record is on the [evidence index](https://xinmurat.github.io/lean-reader/)
- rontgen-out/lean-export/STATUS.md; P01-EXPORT-ZINCIR.json is under yol-plani.

---

## Sources

- Alpöge, *Remark* (4 pp.), alpo.ge/remark.pdf, 20 November 2026.
- Lean source: the 14 archive parts on alpo.ge; mirror github.com/tamnd/riemann-lean.
- Community exposition: riemann.tamnd.com/proof/ and /trust/ (unreviewed draft).
- Joint statement of the Lean FRO and the Mathlib Initiative, 21 November 2026
  (cited from secondary sources).

## KS-05 execution result — 29 November 2026

Earlier “not run” statements record the design stage. [Result report](13-experiment-seed5-ramp-mellin.md) — Finite ramp/Mellin controls passed; KS-06–08 remain pending. No RH or Lean verification was performed.

## KS-06 — 29 November 2026

[Result report](14-experiment-seed6-frequency-growth.md) — 48 synthetic cases and 16 group checks passed. Earlier pending statuses are historical; KS-07/08 remain pending.

## KS-07 — 2026-11-29

[Result report](15-experiment-seed7-positivity-cancellation.md) — 14/14 symbolic checks passed. Positive weights alone are insufficient; residue structure matters. Earlier pending statuses are historical; KS-08 remains pending.

## KS-08 and series closure — 2026-11-29

[Result and four-experiment summary](16-experiment-seed8-window-blindness.md) — 18/18 checks passed. KS-05–08 are complete; earlier pending statements are historical. Results concern finite/synthetic/symbolic controls, not RH or Lean verification.


## After the shortened proof — 29 November 2026

This addendum comes from reading the shortened rewrite of the same proof (lsernau/grh-lean @ 72fead10; readable edition about
477,000 lines) on a separate path, and from comparing the two. Records: <https://xinmurat.github.io/lean-reader/kisa/>; case:
<https://xinmurat.github.io/case-study-lean-reader.html>. [K] seen directly in the source, [H] interpretation, [S] not tested.
The correctness of the proof was not assessed.

### Two versions, one skeleton [K/H]

- [K] `Statements.lean` is byte for byte the same in both versions; no intermediate declaration shares a name. The shorter proof is a
  rewrite, not a renaming.
- [H] The three parts the outline says were replaced were read in both sources; in all three the principle stays and the tool gets
  simpler: lattice slopes → one Gram determinant and the product formula; all of Sha up to x^400 → odd classes only; formal-group
  estimates → an explicit normal form for θ(ϖz).
- [H] Six ideas common to both were written down (one-sided bound; auxiliary quadratic field; forced divisibility; size against
  divisibility; m ≈ √x iteration; side guarantees). Readers who saw only this nameless skeleton placed concrete steps from both proofs
  on the right idea 12/12 from summaries and 11/12 from raw declarations. One model reader per test, one run; the editor chose the steps.

### Four effects on the ladder

1. **The Weil obstruction and Stepanov–Bombieri [K + outside the documents].** [K] The shorter proof's main-inequality file cites
   Bombieri 1973 (*Counting points on curves over finite fields*, Sém. Bourbaki 430) for the size-against-divisibility method
   (`grh/src/New/Reduction/MainInequality.lean:73`). Outside the documents (standard literature): this is the proof of RH for curves over
   finite fields by Stepanov's method; it uses neither the surface C×C nor intersection theory, and plays divisibility against size through
   the high-order zeros of an auxiliary polynomial. [H] 01 §8 says the Weil route is blocked over ℚ because there is no C×C. By its own
   account this proof takes not that route but the sibling one that needs no surface. The obstruction in 01 stays true; it is just not the
   only road from Weil. The loop-closure of 09 ("the seventh rung back to §8") should be read with two branches: the intersection branch
   (Weil) and the auxiliary-polynomial branch (Stepanov–Bombieri).
2. **KS-07 has a counterpart in the proof [K/H].** [K] In the shorter proof the transform of the remainder has, at s ≠ 1, the residue
   (n(s) − n'(s)) / (φ(q) s (1 − s)): n(s) the orders of the zeros of the L(s, χ), n'(s) those of the twists
   (`grh/src/New/Reduction/Zeros/PrimeError.lean`, file head). Twisted zeros enter with the opposite sign. [H] KS-07 showed that positive
   weights alone do not prevent cancellation; this is a small-scale picture of why both versions must choose d with a box free of twisted
   zeros. In the original the zero-free boxes of `PairGood` do the same job.
3. **The role of rung 7 [H].** In the reading of the shorter proof the Galois representations and the geometry (Shimura model, ℓ-adic
   cohomology) enter only Theorem C, to control denominators, and in weakened forms. The engine of the proof (size against divisibility,
   m ≈ √x) is not on rung 7. The correction in the 29 November update above ("entirely on rung 7" was too compressed) gains a concrete basis.
4. **The prime pair belongs to the original only [K].** "Prime pairs (q, d)" above is right for the original. The shorter proof has one
   prime d ≡ q₀/2 − 1 (mod q₀), q₀ = 18480·q, and the auxiliary field E = K(ζ), K = ℚ(√−d). "Not a sieve, an auxiliary field" holds for both.

### New seeds

Three new Kıyas seeds (KS-09–11) make three of the six ideas concrete at small scale: [new seeds](12-post-lean-kiyas-seeds.md#after-the-shortened-proof-ks-0911).
None of them tests the proof.

## KS-09–12 — 29 November 2026

KS-09–11 and article 11's pending proposal KS-12 were run: [KS-09](17-experiment-seed9-chebyshev-principle.md) 5/5, [KS-10](18-experiment-seed10-stepanov-ingredients.md) four of four ingredients (the method itself open), [KS-11](19-experiment-seed11-gain-cost.md) 4/4, [KS-12](20-experiment-seed12-auxiliary-primes.md) 5/5. The "not run" statements above record the design moment.

## Update — 11 December 2026: build, axioms and `anyGeometry`

**Source caveat:** None of the findings in this section was run in this project. They are relayed from a secondary preliminary review note, which relies on an independent audit, *arXiv 2611.37492* (Independent build and dependency audit of the Alpöge RH Lean archive). The tags record how each finding is stated in that source. Until the paper itself has been read and the results confirmed, none of them counts as this project's own [K] measurement.

- **Build [K, relayed]:** The archive builds without errors under Lean 4.33.1. The "no full build" statements above are a historical record.
- **`#print axioms` [K, relayed]:** The main theorem has Mathlib's `RiemannHypothesis` type. It reaches only the three standard axioms: `propext`, `Classical.choice`, `Quot.sound`. This answers the point deferred above with "the final word is in `#print axioms`". There is no `sorryAx` and no project-specific axiom.
- **Nielsen's finding [K, relayed]:** The predicate `anyGeometry`, whose value is `True`, lies in the proof's dependency closure. The meaningful `geoOf`, which carries the geometric data, does not.
- **The audit's verdict [H]:** The kernel accepted the archive, but the archive is not understood. Nielsen's criticism does not show that the proof is invalid either. One check is still open: is the geometry certificate actually used, or does the `True` predicate make that step vacuous? This check has not been run yet. If it is run, the result bears directly on point 3 of [Four effects on the ladder](#four-effects-on-the-ladder). The load of rung 7 (Galois/geometry) in the proof was already read as light; a vacuous step would strengthen that reading.

### Effect on the ladder

- [H] The "note for 09" and "claim to add to the audit" proposals above no longer wait on the build and axiom conditions. The expert-review condition is still open. Kernel acceptance alone is not enough to downgrade the claim that "every upper rung hits the same cliff".
- [S] The same "statement fidelity" check can be applied to `Statements.lean`. The risk looks low because all five statements rest on Mathlib definitions; even so, whether the hypotheses are vacuously true should be checked separately.
- The 7 December abc announcement (41 files, every proof a `sorry`) is outside the scope of this piece. Among the announced results, the "second approach to Dirichlet GRH" is a candidate for comparison with the Seed 3 line once its statement is published.
- **Added 13 December 2026.** The statements archive was downloaded and the fidelity of the abc statement was read (nothing compiled): the statement is not vacuous, its definitions are standard, and it is stronger than the known conjecture (effective, with an explicit constant); a numerical test is uninformative, since the smallest constant is 2^2^2^90. Details and what was not read: [audit note](../../audit/alpoge-abc-statement-fidelity-2026-12-13.md).

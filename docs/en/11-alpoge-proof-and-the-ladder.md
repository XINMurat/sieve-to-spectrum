# Alpöge's Lean Proof and the Fiber Ladder

*A map of which rung of the ladder the Lean 4 RH/GRH claim of November 2026
lands on.*

> 🌐 **Dil / Language:** [Türkçe](../tr/11-alpoge-ispati-ve-merdiven.md) · **English**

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
- **The "literature" layer [K/H]:** the window bound is assembled from dozens of published theorems by name
  (Bernstein–Zelevinsky, Jacquet–Shalika, Clozel purity, Artin reciprocity). The bodies read show they are not added as
  hypotheses but rest on terms proved in the library; those terms were not read, and the final word is `#print axioms`.

## Suggestions for this work

- **Candidate next experiment [S]:** put Seed 3's numerical Dirichlet-character
  experiments beside the primitive/imprimitive split in the proof's
  `CharacterBoxes` layer. The proof's Euler-factor step may be looking at the
  same question as Seed 3's transfer of the Möbius structure.
- **Note for 09:** settle the preregistered test above once the proof's status
  is clear (build + `#print axioms` + expert review).
- **Claim to add to the audit:** "every upper rung hits the same gap" should
  drop below [H] if this proof is accepted.

---

## Sources

- Alpöge, *Remark* (4 pp.), alpo.ge/remark.pdf, 20 November 2026.
- Lean source: the 14 archive parts on alpo.ge; mirror github.com/tamnd/riemann-lean.
- Community exposition: riemann.tamnd.com/proof/ and /trust/ (unreviewed draft).
- Joint statement of the Lean FRO and the Mathlib Initiative, 21 November 2026
  (cited from secondary sources).

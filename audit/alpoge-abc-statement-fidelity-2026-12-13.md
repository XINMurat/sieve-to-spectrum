# Statement fidelity of the 7 December abc release: a reading, 2026-12-13

**What this is.** A reading of the Lean statements released on 7 December 2026, asking one question: do the statements say the known conjectures? No proofs were released, so nothing else can be checked. Nothing was compiled here. Every finding below is a reading of the text, tagged [K] where it was seen directly in the file, [H] where it is an interpretation, [S] where it was not checked.

**What this is not.** An assessment of whether the abc conjecture has been proved. The archive contains no proof.

## Source

- `https://alpo.ge/statements_only.tar.gz`, downloaded 2026-12-13, 69,913 bytes, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
- [K] 41 `.lean` files, 7,424 lines, 41 theorems, each closed by `sorry`. No `axiom`, `native_decide`, `opaque`, `unsafe` or `implemented_by` in the text.
- The files are not in this repository.

## `AbcInequalityRationals.lean` (51 lines, read in full)

[K] The statement: for every `n : ℕ`, with ε = 1/(n+1) and K = `tower 3 (12 * n + 90)` = 2^2^2^(12n+90), for all `a b c : ℕ` with `0 < a`, `0 < b`, `a.Coprime b`, `a + b = c`:

c ≤ K · rad(abc)^(1+ε), where rad(m) = ∏ p ∈ m.primeFactors, p.

| Check | Finding | |
|---|---|---|
| Are the hypotheses satisfiable? | Yes: 1 + 8 = 9 satisfies all four. The statement is not vacuous. | [K] |
| Radical | Product of the prime factors. For m > 0 this is the usual radical; m = 0 cannot occur since a, b > 0. Equivalence with Mathlib's `UniqueFactorizationMonoid.radical` was not proved here. | [K], [S] |
| Order of quantifiers | The constant depends on n (that is, on ε) only, not on the triple. | [K] |
| ε only takes the values 1/(n+1) | No loss: rad ≥ 1, so a smaller ε gives a stronger inequality, and the statement implies the conjecture for every ε > 0. | [H] |
| Type of ε | `1 / (n + 1)` is passed where a real is expected, so it should elaborate as real division, not natural-number division (which would give 0 for n ≥ 1). Not compiled here. | [H] |
| Relation to the conjecture of Masser and Oesterlé | Stronger. The conjecture asserts that some K exists for each ε; this gives K explicitly. It is an effective abc. | [H] |
| Contradiction with known lower bounds | None seen. Examples of Stewart–Tijdeman type force K to grow as ε → 0, far more slowly than this constant. | [H] |

**A numerical test is uninformative.** The smallest constant is 2^2^2^90. The Reyssat triple 2 + 3¹⁰·109 = 23⁵ needs a constant of at most c/rad ≈ 428, and none of the 15,198,742 triples with c ≤ 10⁴ counted in this repository can come near the bound. The test proposed before the download was therefore empty, and is recorded as such.

## Other files

- **`AbcInequalityFields.lean`** (89 lines, read in full). [K] For number fields: h(x) ≤ (1+ε)(rad(x) + log|disc F|/d) + C for x ≠ 0, 1, with explicit constants (triple exponential in a function of the degree d and of n), in three variants. [H] This is the usual shape of a uniform abc with the discriminant term. [S] `logHeight₁` and the valuations were not compared with their Mathlib definitions.
- **`ExtendedRiemannHypothesis.lean`** (16 lines, read in full). [K] For every number field F there is an entire Z with Z(s) = (s − 1)·ζ_F(s) for Re s > 1, all of whose zeros with Re s > 0 have Re s = ½. [H] This is a faithful statement of the Riemann hypothesis for Dedekind zeta functions: Z is the unique continuation, s = 1 is not a zero, and the trivial zeros lie in Re s ≤ 0.
- **`SzpiroConjecture.lean`** (195 lines, read in part). [K] Uses the same constant `tower 3 (12n + 90)`; conductor and minimal discriminant are defined by hand in the file. [S] Those definitions were not compared with Mathlib's.
- The remaining 37 files, among them Vojta and Bombieri–Lang, were not read.

## Related repositories found the same day (their READMEs' claims, not verified here)

- `xyross2368/ABCbridgeAudit`: states that a compiled effective abc in `openai/math` has an explicit cutoff larger than the constant above, so that it does not give this statement directly; and that the statement is equivalent to a bound on an "optimal multiplier" defined there.
- `openai/math`: by its README, manuscripts and Lean artifacts produced by an internal model, about 42% of top-line results formalised. Whether its abc proof compiles was not tested here.
- `JoseBrox/Absolute-shtukas-reverse-engineering`: works backward from the announced inequalities to a theory that could explain them; its own register says no central gate has been passed. It cites a MathOverflow answer by Scholze proposing a Weil-type incarnation of Spec ℤ with a differential theory as the relevant object.

## What follows for this repository

- [H] The paper's section on abc locates the obstruction in the absence of an additive derivation on ℤ. The third repository searches for exactly such a structure, working backward from claimed consequences, which is the method of the specification file (`kiyas-2026-12-13-sartname.md`) at a much larger scale.
- [K] None of the experiments here bears on these statements: the constants are beyond anything computable.
- [S] The knowledge of the assistant that wrote this note ends before these events; everything about them comes from the files and pages named above.

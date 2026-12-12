# Kıyas seeds: the place at infinity and the wall of the far branch (2026-12-13)

## Problem in one sentence

KS-37 showed that over 𝔽₂[t] the far branch is closed for primitive solutions. Over ℤ it is open. How much of that wall comes from the finite places, and how much from the place at infinity?

Point of departure: discussion after KS-37. Reading: the missing tool is not one prime's derivative or Frobenius, but something that binds all places, the archimedean one included.

## The observation behind the seeds

Over 𝔽₂[t], "far along the branch" means h = deg c − deg a is large. That is the order to which a/c vanishes at t = ∞. So the closeness that makes the branch "far" is the closeness at one more place, ∞.

On the projective line ∞ is a point like the others: the substitution t ↦ 1/t swaps ∞ and t. Over ℤ there is no such symmetry. The archimedean absolute value cannot be swapped with a p-adic one.

## Y5 [H-aday]: over 𝔽₂[t], ∞ is one more prime

- **Claim.** The automorphism σ: f(t) ↦ t^N f(1/t), where N is the largest degree in the triple, maps every solution of a + b = c in S-units to a solution in S*-units, with S* = {t} ∪ {reciprocal polynomials of S}. Under σ:
  - the ∞-order h becomes the t-order of a* (the far branch becomes t-adic closeness);
  - the projective quality Q = N / (Σ_{finite p | abc} deg p + [∞ | abc]) is unchanged.
  - Primitive solutions satisfy the projective Mason bound N ≤ deg_proj rad(abc) − 2, and equality occurs. So the term for ∞ is not decoration: without it, the bound would be broken.
- **Illet.** On ℙ¹ all places are equal, and Mason's inequality counts distinct places including ∞.
- **Breaking point.** The seed holds only where an automorphism moves ∞. It says nothing directly about ℤ.
- **Cheapest refutation.** Apply σ to all KS-37 solutions (S₄, degree ≤ 24) and to the solutions of S₄* computed afresh. Check the bijection on primitive solutions, the invariance of Q, the bound, and that equality occurs. Cost: seconds.
- **Prior art.** Mason 1984; Stothers 1981; the S-unit form of Mason's theorem on ℙ¹ (folklore). Every statement is classical. This is a check of our reading, not new.
- **Arbiter.** runtime (exact polynomial arithmetic).
- **Base rate.** All predictions should hold. A failure would mean a code error or a misreading.

## Y6 [S]: over ℤ, the far branch cannot be moved

- **Claim.** Over ℤ no operation swaps the archimedean place with a prime p. So the archimedean far branch (large log(y/x)) and the p-adic far branch (large v_p(x)·log p, i.e. y ≡ z modulo a high power of p) behave differently. In 𝔽₂[t] they are images of each other.
- **Illet.** Ostrowski: the places of ℚ are {∞, 2, 3, 5, …}, and its automorphism group is trivial.
- **Breaking point.** The product formula still ties the places together: Σ_v log|x/z|_v = 0. So the two branches are not independent.
- **Why only [S].** "Behave differently" is not yet a statistic with a base rate. A natural candidate is to compare, over the 63 KS-36 solutions, the archimedean and p-adic shares of the height log z. But there is no well-motivated base rate to put against it. Prior art (Vojta's local heights, the Arakelov form of abc) has not been searched in this session.

## Discards

- "Treat ∞ as a prime with p = e." This is surface resonance: the number does not play a role in any formula used here.
- "Swap ∞ and p by moving to the p-adic numbers." Completions do not move places; they localise. There is no illet.
- "Measure the wall's share by deleting ∞ from S over 𝔽₂[t]." This is the same test as Y5's equality check (same_test), so it is not counted separately.

## Pair pass

- Y5 × Y6: depends_on. Y6's contrast is meaningful only if Y5 confirms that over 𝔽₂[t] the far branch is ∞-adic closeness.

**2 seeds, 1 independent bet** (Y5); Y6 waits on it.

## Generation

seed: fresh; host: claude-opus-5-5; refuted_patterns_source: not consulted.

## Y6 update: prior-art search (2026-12-13, after KS-38)

The search turned up a close relative:
- B. de Weger, *On the approximation gain for abc-triples*, arXiv:2602.08051 (v1 Feb 2026, v2 Aug 2026), not peer reviewed.
  - It defines a real (archimedean) approximation gain and p-adic gains for every abc-triple.
  - It computes them for about 24 million triples from de Smit's tables.
  - It proves that the multiple p-adic gain is never smaller than the real gain.
  - Read via the abstract and a partly truncated full text; the last point comes from a summary of the unread part.
- Vojta's dictionary (Vojta 1987, LNM 1239) is the theoretical frame: abc is the truncated form of Roth's theorem, with archimedean and non-archimedean local heights.

**Decision.** Y6's comparison of archimedean and p-adic closeness over ℤ is already carried out, on a scale four orders of magnitude larger than our 63 triples, together with an inequality between the two sides. A run on the KS-36 solutions would add nothing. Y6 is closed as "covered by prior art"; it is not run.

**What remains open from this file.** Neither source, as read, sets the 𝔽₂[t] symmetry of KS-38 beside the ℤ asymmetry. That contrast is the only part not found in the literature. It is a remark, not a testable seed.

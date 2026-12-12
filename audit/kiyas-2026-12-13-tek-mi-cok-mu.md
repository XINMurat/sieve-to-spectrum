# Kıyas seeds: is the missing thing one, or several? (2026-12-13)

## Problem in one sentence

Our failures show different faces at different places: odd p work and p = 2 fails (KS-25); ∞ must be counted as a prime for Mason to be tight (KS-38). Is that one missing object seen at different places, or several independent parts?

## The question asked at every place

For a coprime S-unit solution x + y = z, every place v carries a local proximity:
- m_p = v_p(xyz)·log p, at a finite p (exactly one of x, y, z is divisible by p);
- m_∞ = log(z / min(x, y)), at ∞ (closeness along the far branch, Vojta's proximity at ∞).

Over 𝔽₂[t], log p becomes deg π and m_∞ = max deg − min deg (KS-38's ∞-order).

## Ç1 [H-aday]: "one object" means the places are interchangeable in distribution

- **Claim (operationalised).** If one structure treats every place alike, as ℙ¹ does over 𝔽_q, then the scale-normalised proximity m_v / mean(m_v) has the same distribution at every place. "Several parts" predicts that some places (∞, or 2) have a different shape.
- **Calibration.** Take S = {t, t+1, t²+t+1} over 𝔽₂. This S is invariant under PGL₂(𝔽₂) ≅ S₃, which permutes the three rational places 0, 1, ∞.
  - So the proximities at ∞, t and t+1 must have identical multisets. This is exact, a gate.
  - Normalisation should also make the degree-2 place t²+t+1 look like the degree-1 places. This tests the method.
- **Test over ℤ.** S = {2, 3, 5, 7, 11, 13}, z ≤ 10¹⁰ (KS-36's 545 solutions). Two-sample KS tests:
  - ∞ against the pooled finite places;
  - 2 against the pooled odd places;
  - control: 3 against p ≥ 5.
- **Illet.** On ℙ¹ every place is a point. Mason counts them alike, and the automorphisms move them into one another.
- **Breaking point.**
  - At a finite p, m_p is nonzero only when p | xyz, whereas m_∞ is always positive. The selection differs.
  - Normalising by the mean is a choice. The calibration checks it on one function field only.
- **Prior art.** Vojta 1987 (the dictionary of proximities); de Weger 2026 (arXiv:2602.08051: real approximation gains are at least the p-adic ones, proved). The latter makes "∞ differs" the expected outcome (AD6). Not searched for this exact statistic.
- **Arbiter.** runtime.

## Ç2 [S], symmetric: "several parts" is the default reading of any heterogeneity

- **Claim.** Over ℤ the places differ in size (log 2 ≠ log 3), so they differ in distribution whatever the hidden structure. A rejection would then show only that ℤ has no automorphisms moving places, which is already known. That is the absence of the S₃ of ℙ¹, not a count of missing parts.
- **Consequence.** Ç1 can count parts only if the control (3 against p ≥ 5) does **not** reject while ∞ or 2 does. If every comparison rejects, the test says "no symmetry", not "several parts".

## Discards

- **Lemma-forced faces.** The p = 2 failure of Buium's quotient (C₂ = −ab) and its absence over 𝔽_q[t] (there δ is exactly additive in characteristic p) are pen-and-paper facts. Rerunning them adds nothing.
- **Correlation of local defects across abc triples.** The sum constraints force negative correlations, and no honest null was found.

## Pair pass

Ç1 and Ç2 are the same test, read in two ways (same_test). 1 bet.

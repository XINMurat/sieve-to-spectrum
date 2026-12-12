# Kıyas seeds: why ∞ lands among the small primes (2026-12-13)

## Problem in one sentence

Across size-generic baselines, ∞ falls among the small primes (p* 2.95–3.23, KS-48). Is that a hidden cycle or symmetry, or does it follow from how closeness is measured at each place?

## U1 [H-aday]: one law at every place (Haar measure); ∞ is a continuous place offset by log 2

- **Claim.** For a random coprime triple, the probability of being within distance e^{−t} of the divisor at a place v is about e^{−t} at every place.
  - At a finite p: P(m_p ≥ k log p | p | xyz) = p^{−(k−1)}.
  - At ∞: P(log(z/min) ≥ t) = 2e^{−t} for t ≥ log 2.
  - So every place has the same exponential tail of slope −1 in m. Places differ only in their step (log p at p, continuous at ∞) and their offset (log p at p; log 2 at ∞, because min(x, y) ≤ z/2).
  - This fixes the null CVs: 1/√p at p, and 1/(1 + log 2) at ∞. These agree when p = (1 + log 2)² ≈ 2.87.
- **Consequence.** "∞ is a small prime" is the statement that a continuous place offset by log 2 has the spread of a prime near 2.87. No cycle is needed. The closing-up is the product formula: Π_v |x|_v = 1 makes all places, ∞ included, one normalised system.
- **Illet.** Haar measure on each completion ℚ_v, normalised so that |·|_v measures volume. This is Tate's adelic set-up.
- **Breaking point.** The S-unit data could break the common tail: if their slopes differ from place to place, the place-uniform law holds only for random triples.
- **Cheapest refutation.** Tail slopes of log P(m_v ≥ t) against t, for the 9 places, null (N1) and S₈ data.
- **Prior art.** Tate 1950 (thesis; local factors, Haar measure); the product formula; Vojta 1987 (proximity functions). Cited from memory. This is a known mechanism applied to our statistic, not new.
- **Arbiter.** runtime.

## U2 [H-aday], from KS-48 N5: the primes' excess is smoothness; ∞'s is not

- **Claim.** Take a baseline where c is drawn uniformly from all S₈-smooth numbers up to 10⁹ (not from the solutions' z), with a uniform below c/2. The residual excess at every prime vanishes, while ∞ keeps a clear excess. S-unit solutions are special at ∞, by lying further along the far branch, beyond what smoothness of c explains.
- **Illet.** For an S-unit solution all three terms are smooth. Smoothness of c accounts for the valuations. Only the archimedean size relation a ≪ c remains.
- **Breaking point.** If the residuals at the primes stay large, N5's pattern came from the particular z values.
- **Cheapest refutation.** Baseline N6 as above.
- **Prior art.** de Weger 2026 (arXiv:2602.08051: archimedean gains are at least the p-adic ones). The claim is in line with it; it is not new.
- **Arbiter.** runtime.
- **Symmetry.** U2 cuts against "∞ is just one more prime".

## Discards

- **"∞ is linked to π through p*."** Refuted by KS-48 (p* depends on the baseline).
- **"A cyclic coordinate".** No illet beyond ℝℙ¹ being a circle, and the measured number does not carry it.

## Pair pass

U1–U2: independent (U1 is about the null law; U2 about what S-units add at ∞). 2 bets.

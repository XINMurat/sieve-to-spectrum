# KS-49 results, 2026-12-13

The protocol `../ks49-protocol-2026-12-13.md` was committed before the run. It took one run of 3.4 min.

## Verdicts

| | Required | Result | |
|---|---|---|---|
| U1-P | null tail slopes in [−1.1, −0.9] at all 9 places | −0.957 … −1.012, ∞ −0.998 | **held** |
| U2-P | N6: \|r_p\| ≤ 0.05 at every prime, and r_∞ ≥ 0.10 | r_p from −0.06 to −0.11; r_∞ = +0.145 | **refuted** (the primes miss) |

## Reading

- **U1: one law at every place.** For random coprime triples, closeness to each place has the same exponential tail, slope −1, at 2, 3, …, 19 and at ∞ alike.
  - The places differ only in step and offset. ∞ is continuous and starts at log 2.
  - That is why ∞ looks like a small prime: the null CV of a continuous place offset by log 2 equals that of a prime near (1 + log 2)² ≈ 2.87.
  - There is no cycle. The common law is Haar measure on each completion, and the product formula ties the places into one normalised system.
- **The S-unit data also share one law, with a different slope (reported, no threshold).**
  - The slopes are −0.52 … −0.59 at the primes and −0.48 at ∞.
  - So S-unit structure halves the decay rate at every place, ∞ included, roughly uniformly.
  - "Slope ≈ −½ everywhere" is a post-hoc observation and a candidate seed. It is not explained here.
- **U2 refuted as stated.** With c drawn from all S₈-smooth numbers, the primes do not come out neutral: their residuals are −0.06 to −0.11, so this baseline overshoots.
  - The sign split does hold: every prime is negative, ∞ is +0.145.
  - Post-hoc: relative to a smoothness-matched baseline, ∞ stays special and the primes do not. This agrees with de Weger 2026 (archimedean gains dominate), but it was not the preregistered criterion.

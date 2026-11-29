# Experiment — KS-11: gain against cost

2026-11-29 · **All gates and 4/4 targets passed.**

> [Türkçe](../tr/19-deney-tohum11-kazanc-maliyet.md)

[K] mpmath, 50 digits. A cartoon: R(m) = (m^k + x)/(m x), gain linear in m, cost m^k. Not the proof's error term.

## Preregistration

[Protocol](../../audit/ks11-protocol-2026-11-29.md). Prediction: the slope of log R* against log x is −1/k; −1/2 at k = 2. Tolerances written
before running. (The seed record in article 12 first gave this exponent wrongly, x^(1/k − 1); it was corrected before publication.)

## Result

| Check | Result |
|---|---|
| Gate: k = 2, x = 100 gives m* = 10, R* = 0.2 | passed |
| Gate: numeric minimiser matches the closed form (relative error 2.9·10⁻²⁶) | passed |
| Broken control: gain √m | slope −0.25 at k = 2, −0.1667 at k = 3: away from −1/k |
| Slope, k = 2 | −0.5 |
| Slope, k = 3 | −0.3333… |
| m*/√x constant (k = 2) | relative spread 5·10⁻²⁶ |
| Integer m, k = 2 | slope −0.500003 |

## What it shows, and what it does not

In this model the exponent ½ comes from a linear gain against a quadratic cost; with cost m³ it would be −1/3, with gain √m −1/4. It points at
the "why ½" of idea 5. The proof's real scales and error terms are not in the model. Record: protocol `43383d2b8754`, script `f53da17d71ce`,
2026-11-29T20:47:41 UTC. [Code](../../code/tohum11_kazanc_maliyet.py) · [Result](../../audit/ks11-results/results.json)

# KS-56 results, 2026-12-13

The protocol `../ks56-protocol-2026-12-13.md` and the code were committed before the run (f73ba76). It took one run of 4 s. L = log 10⁶; the form has dimension 177; S (eigenvalues above 10⁻⁶) has dimension 19 and N has 158. Σλ over S is 167.15.

| | Required | Result | |
|---|---|---|---|
| G1 | shares on S add up to Σλ within 10⁻⁸ | 4·10⁻¹⁵ | passed |
| G2 | fast κ = direct matrix within 10⁻⁹ | 2·10⁻¹⁵ | passed |
| K1 | primes carry 65–95% of Σλ on S | **59.5%** | refuted |
| K2 | pole within ±5% | **+24.2%** | refuted |
| K3 | c_∞ > 0 and above every single prime | 27.2 against a largest prime share of 9.44 (p = 7) | held |
| K4 | primes above non-prime-power composites by ≥ 3 SE, n ≤ 100 | +2.57 against −0.80, z = 4.2 | held |
| K5 | on N: ∞ mean in [0.5, 1.0], primes negative, sum < 10⁻⁶ | ∞ +0.771, pole +0.060, primes −0.832 | held |

Shares on S: primes 99.46 (59.5%), pole 40.48 (24.2%), ∞ 27.22 (16.3%).

## Reading

- **K3: on this statistic ∞ is not among the primes.** Its share is about three times that of the largest prime, and it has the sign of a supplier on both subspaces. In KS-45–49 ∞ sat among the small primes; there the statistic was a proximity, here it is a share of the form. The two are different questions.
- **K5: the null directions are a balance.** Per direction of N, ∞ gives +0.77 and the pole +0.06, and the primes take away 0.83. The estimate written in advance for ∞ was 0.78.
- **K4: the share is specific to primes.** At the same lags, composites that are not prime powers give −0.80 on average and primes +2.57. This is Landau's formula read through the form. Single primes are noisy: 17 of the 25 primes below 100 have a positive share.
- **K1 and K2 failed together, and for one reason: the pole is not negligible on S.** The estimate assumed that S consists of clean zero directions. It does not (see below).

## Post-hoc (not preregistered)

- **S is 12 strong directions and 7 weak ones.** The eigenvalues are 12.6 … 14.8 for twelve directions (the six zeros below 40, both signs) and 1.29, 1.01, 0.027, 0.008, 0.001, 0.0002, 0.0000 for the rest. KS-55's "about 20" is 19, and only 12 of them are zeros inside the band.
- **The strong eigenvalues are close to L = 13.8,** not to the 0.81·L assumed in the estimate. So Σλ is 167, not 135.
- **The pole is cancelled by the primes near the edge of the window.** The cumulative share of the primes rises to 94% of Σλ at 10⁵ and falls back to 59.5% at 10⁶: the primes between 10⁵ and 10⁶ contribute −34.5%, against the pole's +24.2%. This is the prime number theorem's main term meeting the pole, and it happens at the largest lags, where the window ends. Not tested.
- **The composites' mean is −0.80, not 0.** Unexplained.

## What it does not show

- The shares depend on the basis, the band and the threshold that defines S. Only the order relation of K3 and the signs of K5 were predicted; the percentages are descriptive.
- K4 and the balance of K5 restate the explicit formula. Nothing here is new mathematics.

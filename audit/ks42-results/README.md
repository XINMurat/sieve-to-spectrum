# KS-42 results, 2026-12-13

The protocol `../ks42-protocol-2026-12-13.md` was committed before the run. It took one run of 57 s.

## Verdict: no verdict. Gate G1 failed.

| | Required | Result | |
|---|---|---|---|
| G1 | Hankel rank 4, 4, 6 | 3, 3, 5 | **failed** |
| G2 | synthetic ratio ≤ 1.25 | r99 25, 25, 26, 26 → 1.04 | passed |
| P1 | real ratio ≤ 1.25 | r99 27, 28, 28, 28 → 1.04 | held nominally |
| P2 | Cramér median ratio ≥ 1.5 | 1.516 | held nominally |

Under the protocol, a failed gate means **no verdict on H1**.

## Why G1 failed (post-hoc)

- The failure is in the gate's design, not in the mathematics. N_m grows like 2^m, so at m = 40 the constant term 1 is about 10⁻¹² of the largest entry. That is below the preregistered relative tolerance of 10⁻⁹, so one of the four exponentials was invisible.
- An exact rank computed in sympy after the run gives 4, 4 and 6, as expected. This check is post-hoc and does not rescue the verdict.

## Reading of P1 and P2 (post-hoc, not preregistered)

- **The real signal's r99 stays at 27–28** from 10⁵ to 10⁸. That is close to 2N(60) = 26 and close to the synthetic arm (25–26). The saturation looks real.
- **But the Cramér arm does not separate cleanly.**
  - The 20 ratios run from 0.84 to 2.82, and the median of 1.516 only just clears 1.5.
  - 8 of the 20 seeds also had a ratio ≤ 1.25.
  - The Cramér r99 values (14–27 for seed 0) are of the same size as the real ones.
- So r99 at this band does not distinguish a fixed line spectrum from random primes reliably. Even with a passing gate, H1 would rest on a weak instrument.

## What would make a sharper test

These are recorded only, not preregistered.

- Use a band-limited measure that counts the energy at fixed frequencies, for example how far the top singular vectors stay stable as X grows (subspace angles), rather than a rank threshold.
- Use an exact or scaled gate.

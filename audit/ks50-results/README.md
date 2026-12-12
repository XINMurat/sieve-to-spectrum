# KS-50 results, 2026-12-13

The protocol `../ks50-protocol-2026-12-13.md` was committed before the run.

## Run log

- **Run 1** crashed at the last dataset (S₈, 10⁹). The gate compared a slope that was missing under the ≥4-point rule with KS-49's slope, which used a ≥2-point rule.
- The fix (the gate uses KS-49's own rule) was committed separately. **Run 2** took 6.7 min.

## Verdicts

| | Required | Result | |
|---|---|---|---|
| G | reproduce KS-49 | yes | passed |
| P1 | every kept slope in [−0.70, −0.35] | 85 slopes, −0.65 … −0.47 | held |
| P2 | every mean in [−0.60, −0.40] | −0.595 … −0.493 | held |
| P3 | \|∞ − mean of primes\| ≤ 0.15 | 0.03 … 0.08 | held |

## Caveats that limit what this shows

- **The bounds are not independent tests.** The S-unit equation has finitely many solutions, and almost all lie below 10⁸. S₆ gives the same 545 solutions at 10⁸, 10⁹ and 10¹⁰; S₈ differs by one solution. So the 7 datasets are really 3 (S₆, S₇, S₈) × 2 windows.
- **The mean drifts as S grows.**

  | | S₆ | S₇ | S₈ |
  |---|---|---|---|
  | short window | −0.56 | −0.52 | −0.49 |
  | long window | −0.60 | −0.56 | −0.54 |

  The drift is monotone, and the data cannot tell whether it settles at −½ or passes through it.
- **∞ is always a little shallower than the primes,** by 0.03–0.08, in every configuration.

## Reading

- By the preregistered criteria, "about −½ at every place, ∞ included" survives on this range: S up to 8 primes, both windows.
- It is not shown to be a constant. Its value moves with |S|, and the bounds add nothing. The comparison with the critical line remains [NK] and is not made.
- **What is robust:** for S-unit solutions, closeness to every place has a common exponential tail, roughly half as steep as for random triples, with ∞ in the same family.

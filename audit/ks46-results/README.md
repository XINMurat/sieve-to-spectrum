# KS-46 results, 2026-12-13

The protocol `../ks46-protocol-2026-12-13.md` was committed before the run. It took one run of 4 s.

## Verdicts

| | Required | Result | |
|---|---|---|---|
| G | null CV within 10 % of 1/√p | yes, all 8 (e.g. 0.707, 0.577, 0.446) | passed |
| N | in the null alone, 2 leaves the odd line by more than 2 RMS | +0.079, **5.1 RMS** | held |
| P | after subtracting the null, 2 within 2 RMS of the odd line ("artefact") | −0.058, **−4.6 RMS** | not an artefact by the preregistered rule |

## Reading

- **Most of KS-45's departure of 2 is curvature.** Random coprime triples alone put 2 about 5 RMS above a straight line through the odd primes, because CV = 1/√p is convex in log p. So KS-45's "2 is off the line" used a test that fires even with no S-unit structure.
- **After subtracting the null, 2 sits *below* the odd line, by the preregistered rule "structural".** But the residuals themselves form a smooth concave curve, and 2 continues it without a jump:

  | p | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 |
  |---|---|---|---|---|---|---|---|---|
  | r_p | 0.079 | 0.141 | 0.191 | 0.218 | 0.235 | 0.246 | 0.241 | 0.238 |

  The steps between neighbours are 0.062, 0.050, 0.027, 0.017, 0.011, −0.005 and −0.003, with no break at 2. This reading is post-hoc. A straight-line criterion applied to a concave curve flags its end point again.
- **Conclusion.** The straight-line method of KS-45 cannot decide whether 2 is special. KS-45's P2 and KS-46's P both turn on curvature. The honest statement is: **on this statistic there is no evidence that 2 is special.** KS-25's p = 2 failure remains, as a pen-and-paper lemma.
- **∞.** KS-45's P1 used a line fitted through all eight primes, so the same curvature shifts p*. The null has no counterpart at ∞, so it cannot be corrected the same way. P1 should be read as "∞ falls inside the range of small primes", not as a precise p*.

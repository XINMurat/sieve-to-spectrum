# KS-96 results, 2026-12-16

Protocol: `../ks96-protocol-2026-12-16.md`, committed together with the statements it checks (`paper/en/gap-definition-proofs.md`, c754c82) and before the code. Code: `code/tohum96_kanit.py`. One run.

**Outcome: all ten checks passed. None of the statements was refuted at the sizes tried. This is what should happen for proved statements and adds little beyond catching errors; it caught none. One wording error in the note was found by re-reading, not by the run, and is listed below.**

| Check | Statement | Result |
|---|---|---|
| C1 | Prop. 1, the miss under stretch | exact in 10 000 rational cases |
| C2 | Prop. 2, the rule is exact in the range (H) | no disagreement in 40 cases (five sequences, eight values of η), 52448 element readings; no ties |
| C3 | Cor. 2.2 and its counterexample | M(7,42): 68 of 68 reducibles covered at 0.9 of the threshold, 0 at 1.1. M(3,3) at η = 2.5·10⁻³: of 26 reducibles exactly one is covered, 36 |
| C4 | Prop. 3, one split | six cases, all within one standard error (table) |
| C5 | Prop. 3′, a square | three cases inside the interval to within sampling error (table) |
| C6 | Remark 3.2, nearly square splits | four cases, frequency 0.4999 to 0.5002 |
| C7 | Cor. 3.1 against KS-94's measured robustness | 642 elements with one split and N ≥ 2M + 2: median of measured ÷ (2ε/N) = 1.041; 5 % and 95 % points 0.95, 1.12 |
| C8 | Prop. 5, exact reading below a size | no violation among about 13 500 misread primes (table) |
| C9 | Prop. 6, the rate through one power | k = 1 to 4, all within one standard error (table) |
| C10 | Cor. 6.1, α = √5 | within one standard error of ε/α; the only prime misread through an even power is 5 |

## C4: probability that one split covers (2·10⁶ trials, ε = 0.01)

| split | δ | observed | formula | deviation in standard errors |
|---|---|---|---|---|
| 5·33 | 0.0006 | 0.50504 | 0.50505 | -0.02 |
| 5·33 | 0.005 | 0.06049 | 0.06061 | -0.70 |
| 9·49 | 0.0004 | 0.50997 | 0.51020 | -0.67 |
| 3·1001 | 2e-05 | 0.49970 | 0.49950 | +0.57 |
| 21·45 | 0.002 | 0.11090 | 0.11111 | -0.96 |
| 2·7 | 0.02 | 0.07132 | 0.07143 | -0.60 |

## C5: squares

| | δ | observed | interval of the proposition |
|---|---|---|---|
| 21² | 0.0004 | 0.59548 | 0.59523 to 0.59525 |
| 7² | 0.002 | 0.35730 | 0.35710 to 0.35719 |
| 3² | 0.01 | 0.16613 | 0.16648 to 0.16685 |

## C6: nearly square splits at the first-order half-point

| split | δ·N/ε | observed frequency |
|---|---|---|
| 33·37 | 1.798 | 0.4999 |
| 45·57 | 1.876 | 0.5000 |
| 49·77 | 1.968 | 0.5002 |
| 61·65 | 1.759 | 0.5001 |

## C8: the inequality of Proposition 5 on the misread primes

| h | misread odd primes | smallest | smallest value of the left side (must be ≥ 0.99) |
|---|---|---|---|
| 1.05e-02 | 2823 | 191 | 7.48 |
| 1.05e-03 | 2767 | 1907 | 10.87 |
| 1.05e-04 | 2724 | 4817 | 3.09 |
| 1.05e-05 | 2644 | 38113 | 3.04 |
| 1.05e-06 | 2511 | 211457 | 1.96 |

## C9: α = e − 0.6, share of odd primes within 0.01 of α^k·(odd)

| k | observed | ε/α^k | deviation in standard errors |
|---|---|---|---|
| 1 | 0.4690 % | 0.4721 % | -0.24 |
| 2 | 0.2200 % | 0.2229 % | -0.32 |
| 3 | 0.1060 % | 0.1052 % | +0.12 |
| 4 | 0.0537 % | 0.0497 % | +0.96 |

## C10: α = √5, share of odd primes misread

| ε | observed | ε/α | deviation in standard errors |
|---|---|---|---|
| 0.003 | 0.1409 % | 0.1342 % | +0.98 |
| 0.01 | 0.4560 % | 0.4472 % | +0.70 |
| 0.03 | 1.3438 % | 1.3416 % | +0.10 |

## Notes

- **A wording error, found by re-reading.** Proposition 2's proof used "MN > X implies MN ≥ X + b", which needs X to be an element of the monoid; the note as first committed called X "a bound". Corrected in the note (X is the largest integer of the sequence), in a separate commit. The check C2 had used the largest element from the start.
- **C7's bias is as expected.** The measured robustness is 4 % above 2ε/N at the median; KS-94 interpolated on a grid with ratio 2.15 between points, and accidents add a little coverage.
- **C8 is not sharp.** The smallest value of the left side is 2.0 to 10.9 against a bound of 0.99: the proposition gives a safe size, and the first error comes well above it.
- **C6 is a first-order remark and came out very close** (0.4999 to 0.5002); the neglected term e_n has width 1 against 33 or more.

## What this does not show

- That the proofs are right. A mathematician has not read them.
- Anything about the three statements the note lists as not proved (several splits; the full rate ε/(α − 1); the model 1 − exp(−2ερ)).

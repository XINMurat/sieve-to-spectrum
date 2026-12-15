# KS-76 results, 2026-12-15

Protocol: `../ks76-protocol-2026-12-15.md` (committed before the code, 0674b77). Code: `code/tohum76_uc.py` (38e653f). One run. Window L = log 10⁶, band 40.

**Outcome: both gates passed and all seven predictions held. The form at this window does not see the primes in the last few per cent of its range.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | deleting 10 007 reproduces KS-55 to 10⁻⁹ | reproduced | passed |
| G2 | unmoved form reproduces KS-55 to 10⁻⁹ | -1.651e-12 | passed |

## Measurements

| ℓ = L − log p | p | share of the range above p | delete: cost / w | false mass at p + 1: cost / w | difference |
|---|---|---|---|---|---|
| 0.0100 | 990043 | 1.0 % | 0 (below 10⁻⁹) | 0 (below 10⁻⁹) | -2.7e-15 |
| 0.0200 | 980197 | 2.0 % | 0 (below 10⁻⁹) | 0 (below 10⁻⁹) | -3.9e-14 |
| 0.0500 | 951221 | 4.9 % | 0.000006 | 0.000364 | -3.6e-04 |
| 0.1000 | 904823 | 9.5 % | 0.033843 | 0.120816 | -8.7e-02 |
| 0.2000 | 818723 | 18.1 % | 0.744414 | 0.834048 | -9.0e-02 |
| 0.4000 | 670303 | 33.0 % | 0.988035 | 0.975565 | +1.2e-02 |
| 0.6000 | 548791 | 45.1 % | 0.996588 | 0.997566 | -9.8e-04 |
| 0.8000 | 449321 | 55.1 % | 0.999883 | 0.999966 | -8.3e-05 |
| 1.0000 | 367879 | 63.2 % | 1 (to 10⁻⁶ or better) | 0.999998 | +1.7e-06 |
| 1.4001 | 246577 | 75.3 % | 1 (to 10⁻⁶ or better) | 1 (to 10⁻⁶ or better) | +9.4e-12 |
| 2.0000 | 135329 | 86.5 % | 1 (to 10⁻⁶ or better) | 1 (to 10⁻⁶ or better) | +1.4e-12 |

**Arm E.** All 721 primes above 990000 deleted at once, total weight 9.98: λ_min = -1.6524e-12, against -1.6514e-12 unmoved. The difference is 1.0e-15.

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | at ℓ = 0.05 the deletion costs less than 0.05·w | 0.000006·w | held |
| P2 | 0.03 to 0.4 at ℓ = 0.1; 0.6 to 0.95 at ℓ = 0.2 | 0.034 and 0.744 | held (the first by a small margin) |
| P3 | at ℓ = 1.4 and 2.0, 1 − cost/w below 10⁻⁸ | below 2·10⁻¹¹ | held |
| P4 | cost/w does not fall as ℓ grows | monotone | held |
| P5 | hole and false mass differ by more than 1 % of w for some ℓ ≤ 0.4 | 8.7 %, 9.0 % and 1.3 % at ℓ = 0.1, 0.2, 0.4 | held |
| P6 | they agree to 10⁻⁸ at ℓ ≥ 1.4 | 9·10⁻¹² and 1·10⁻¹² | held |
| P7 | deleting all primes above 990 000 lowers λ_min by less than 10⁻² | by 1e-15 | held |

## Reading

- **KS-55's sentence has an edge.** "Deleting one prime is enough to lose positivity" is true for primes below about 37 % of the range (ℓ ≥ 1), where the cost is the full weight. Above that it fades: 99.99 % of the weight at 45 % of the range, 74 % at 82 %, 3 % at 90 %, six millionths at 95 %, nothing measurable at 98 % and 99 %.
- **Seven hundred primes can be removed without a trace.** All 721 primes between 990 000 and 10⁶, a total weight of 10 (the heaviest single deletion in KS-55 was 0.6), leave λ_min unchanged to 10⁻¹⁵. At this window and band the form carries no information about them.
- **So positivity at one window is a statement about the primes well inside it.** To weigh the primes near 10⁶ fully the window has to reach about e times further (ℓ ≥ 1). This is the same count as KS-75: the function that would pay for the hole has no room.
- **A hole and a false mass are not mirror images in the crossing.** At ℓ = 0.1 the hole costs 3.4 % of the weight and the false mass beside it 12 %; at 0.2, 74 % against 83 %; at 0.4 the order is reversed (98.8 against 97.6). Outside the crossing they agree to 10⁻¹¹. KS-74's "mirror images" holds where the bound is reached and not below it.

## Post-hoc observations

- **The crossing is sharp:** from 3 % to 74 % of the weight between ℓ = 0.1 and 0.2, that is between 90.5 % and 81.9 % of the range.
- **The sign of the difference changes** along ℓ (−, −, −, +, −, −, + from ℓ = 0.05 to 1.0). The argument in the protocol expected a difference and said nothing about its sign.
- **P7 held by thirteen orders of magnitude.** I gave it 45 %. Invisibility adds up: no combination of the 721 masses finds a function with room.
- **This bears on how KS-55 to KS-66 should be read.** Every λ_min in that line is a property of the primes up to roughly a third of e^L, not up to e^L. In KS-56 "the primes between 10⁵ and 10⁶ contribute −34.5 % and cancel the pole": the last part of that range is where the form stops looking. Not re-analysed here.

## What this does not show

- About the instrument: where a finite window with a finite band looks. Nothing about why the form is positive.
- One window, one band. The widths scale with 1/band by the argument of KS-75; not tested. A wider band would see closer to the end.
- The blindness is of the smallest eigenvalue. The form itself changes when these primes are deleted; what does not change is whether it is positive.

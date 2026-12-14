# KS-71 results, 2026-12-14

Protocol: `../ks71-protocol-2026-12-14.md` (committed before the code, 4ffd4e5). Code: `code/tohum71_komsuluk.py` (3d8a652). One run.

**Outcome: all three gates passed. P2, P3 and P4 held. P1 was refuted: the neighbourhood alone does say something, about a tenth of what the zeros give. Both readings of the guess are partly right; the number's own echo is the larger part.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | the zero attribute reproduces KS-70's far band, 0.1516 | 0.1516 | passed |
| G2 | the planted control reproduces KS-70's, 0.0904 | 0.0904 | passed |
| G3 | a shuffled S_20 shows no gain | net +0.0013 | passed |

## Measurements

Far band of KS-70: 3199 candidates, n from 8009 to 19999, prime rate 0.392, base 0.970 bits.

| attribute | net gain (bits) | shuffle sd | largest shuffle | fraction removed | shows a gain |
|---|---|---|---|---|---|
| Z (zeros) | +0.1516 | 0.0024 | +0.0054 | +0.156 | yes |
| planted | +0.0904 | 0.0023 | +0.0031 | +0.093 | yes |
| O_10 (others) | +0.0081 | 0.0023 | +0.0019 | +0.008 | no |
| O_20 (others) | +0.0139 | 0.0027 | +0.0025 | +0.014 | yes |
| O_40 (others) | +0.0193 | 0.0031 | +0.0033 | +0.020 | yes |
| S_10 (with n) | +0.1055 | 0.0024 | +0.0033 | +0.109 | yes |
| S_20 (with n) | +0.0275 | 0.0027 | +0.0028 | +0.028 | yes |
| S_40 (with n) | +0.0114 | 0.0037 | +0.0033 | +0.012 | yes |
| shuffled S_20 | +0.0013 | 0.0029 | +0.0045 | +0.001 | no |

O_w: primes among the other candidates within ±w of n. S_w: the same with n counted.

**The zero attribute inside each value of O_20** (values with at least 50 primes and 50 non-primes)

| O_20 | primes | non-primes | share prime | mean attribute, primes | mean attribute, non-primes |
|---|---|---|---|---|---|
| 2 | 139 | 169 | 45 % | +0.0952 | +0.0451 |
| 3 | 319 | 374 | 46 % | +0.1216 | +0.0591 |
| 4 | 389 | 591 | 40 % | +0.1453 | +0.0822 |
| 5 | 236 | 447 | 35 % | +0.1658 | +0.1065 |
| 6 | 99 | 238 | 29 % | +0.1710 | +0.1241 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | no O_w shows a gain | O_20 and O_40 do (0.0139, 0.0193); O_10 is at 0.0081, under the floor | **refuted** |
| P2 | some S_w between 0.10 and 0.23 | S_10 = 0.1055 | held |
| P3 | S_w falls with w | 0.1055, 0.0275, 0.0114 | held |
| P4 | in every listed value of O_20, primes have the higher mean attribute | true in all 5 | held |

## Reading

- **Reading B is the larger part.** With the neighbourhood held fixed, the zero attribute is higher at primes than at non-primes in every stratum, by 0.05 to 0.06. The sum at n contains n's own contribution. The neighbourhood alone gives 0.014 to 0.019 bits; the zeros give 0.152.
- **Reading A is not empty.** I predicted the neighbourhood alone would say nothing, from KS-69's 0.0016 bits for the gap before a prime. Counting the primes within 20 or 40 on both sides says ten times more than that. As the protocol required, the size is set beside KS-69's: 0.014–0.019 here against 0.0016 there, for a different quantity (a two-sided count over a width of 40 to 80, not one gap).
- **The sentence on the KS-70 page is corrected in both directions.** "The sum no longer points at one number and still points at a neighbourhood" is wrong as written: it does still point at the number, faintly, and that is most of the 15.6 %. What it says about the neighbourhood is a smaller, separate thing.
- **The zeros do better than a hard-edged count of the same width.** The blur of the sum in this band is 20 to 50 integers. A perfect count over ±20 gives 0.028 bits and over ±10 gives 0.105; the zeros give 0.152. P2 held only through the narrowest width.

## Post-hoc observations

- **The sign of the neighbourhood effect.** In the strata table the share of primes falls as O_20 rises (from 45 % at O_20 = 2 to 29 % at 6): the more primes around n, the less likely n is prime. This was not predicted. It is not the thinning of primes along the band, which would push the other way (further out there are fewer primes around n and n is less likely prime). I believe it is the known fact that primes in short intervals are spread more evenly than chance would spread them; that is from general knowledge and was not looked up.
- **S_40 gives less than O_40** (0.0114 against 0.0193). Counting n in mixes two effects of opposite sign: n's own +1 and the negative association just described. In a wide count they partly cancel.
- **The mean attribute rises with O_20** for primes and non-primes alike (from 0.05 to 0.12 for non-primes). The sum does see the neighbours; that part of the old sentence stands.
- **Why the zeros beat S_20** was not examined. A sum over zeros weights the centre of its blur more than the edges; a hard-edged count does not.

## Limits (as registered)

- One band, one set of zeros, 3199 candidates. O_w and S_w are built from the true answers.
- Whether the zero attribute carries anything beyond "own echo plus neighbourhood" was not tested.

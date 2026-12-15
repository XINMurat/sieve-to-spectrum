# KS-81 results, 2026-12-15

Protocol: `../ks81-protocol-2026-12-15.md` (committed before the code, b17e346). Code: `code/tohum81_binom.py`. One run. Elementary arithmetic; no instrument.

**Outcome: three gates passed; P1, P2 and P5 held; P3 and P4 failed. The binomial scale is close to 1 for squarefree numbers and lower where a prime is repeated, as expected. But it is more closely tied to KS-80's robustness than I predicted (rank correlation −0.69, where I said it would stay above −0.5), and the digits of n matter more than the repetition of a prime: a squarefree number is the lowest of all between 1000 and 2000.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | carries agree with exact arithmetic for every n ≤ 300 | all agree | passed |
| G2 | b = 1 for every prime, b < 1 for every composite up to 2000 | so | passed |
| G3 | b = (n − n/p)/(n − 1) for every prime power | exactly | passed |

## Measurements

b(n) is the share of k in 1 … n − 1 with n | C(n, k). Composites up to 2000.

| Group | count | median b | lowest | highest |
|---|---|---|---|---|
| squarefree, 2 primes | 563 | 0.940 | 0.400 | 0.996 |
| squarefree, 3 or more primes | 348 | 0.868 | 0.379 | 0.982 |
| p^2 exactly divides for some p (no cube) | 450 | 0.840 | 0.336 | 0.991 |
| a cube or higher divides | 335 | 0.756 | 0.360 | 0.973 |
| multiples of 4 | 500 | 0.787 | 0.360 | 0.991 |
| odd multiples of 9 | 111 | 0.831 | 0.591 | 0.982 |
| twice a prime | 167 | 0.932 | 0.400 | 0.995 |

| | value |
|---|---|
| rank correlation of b with KS-80's robustness | -0.691 |
| rank correlation of b with 1/w (KS-80's rectangle) | -0.595 |

Between 1000 and 2000, the ten largest b:

| n | factors | b | n in binary |
|---|---|---|---|
| 1461 | 3·487 | 0.9959 | 10110110101 |
| 1538 | 2·769 | 0.9954 | 11000000010 |
| 1282 | 2·641 | 0.9945 | 10100000010 |
| 1154 | 2·577 | 0.9939 | 10010000010 |
| 1255 | 5·251 | 0.9936 | 10011100111 |
| 1042 | 2·521 | 0.9933 | 10000010010 |
| 1028 | 2^2·257 | 0.9912 | 10000000100 |
| 1546 | 2·773 | 0.9903 | 11000001010 |
| 1379 | 7·197 | 0.9898 | 10101100011 |
| 1707 | 3·569 | 0.9894 | 11010101011 |

and the ten smallest:

| n | factors | b | n in binary |
|---|---|---|---|
| 1022 | 2·7·73 | 0.4231 | 1111111110 |
| 1024 | 2^10 | 0.5005 | 10000000000 |
| 1020 | 2^2·3·5·17 | 0.5525 | 1111111100 |
| 1536 | 2^9·3 | 0.5537 | 11000000000 |
| 1008 | 2^4·3^2·7 | 0.5601 | 1111110000 |
| 1920 | 2^7·3·5 | 0.5993 | 11110000000 |
| 1792 | 2^8·7 | 0.6064 | 11100000000 |
| 1944 | 2^3·3^5 | 0.6114 | 11110011000 |
| 1215 | 3^5·5 | 0.6194 | 10010111111 |
| 1404 | 2^2·3^3·13 | 0.6215 | 10101111100 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | median b over squarefree composites at least 0.9 | 0.916 | held |
| P2 | median over multiples of 4 lower by at least 0.1 | 0.787, lower by 0.129 | held |
| P3 | rank correlation with KS-80's robustness negative and above −0.5 | -0.69 | **failed** (the relation is stronger) |
| P4 | the ten largest b in 1000 to 2000 are products of exactly two primes | nine are; 1028 = 2²·257 is seventh | **failed** |
| P5 | at most two of them among KS-80's ten least robust | none | held |

## Reading

- **The two scales agree on direction and differ on the members.** Numbers that sit firmly on a disturbed grid (KS-80) are the ones for which few binomial coefficients are divisible: a rank correlation of −0.69. Both scales run from "many factorizations" to "prime-like". But the most prime-like composites are different numbers: KS-80's ten least robust are all twice a prime near 2000; none of them is among the ten largest b.
- **Squarefree numbers are close to 1, a repeated prime costs.** Median 0.94 for products of two primes, 0.87 for three or more, 0.84 where a square divides, 0.76 where a cube does.
- **Twice a prime is not at one half.** Its median is 0.93. What I told the owner before the protocol (about one half) was the lower bound, not the value; the protocol corrected it and the run agrees.

## Post-hoc observations

- **The digits of n decide the extremes, more than repetition does.** The lowest b between 1000 and 2000 belongs to 1022 = 2·7·73, a squarefree number: in binary it is 1111111110, so half of all k add to it without a carry. And 1028 = 2²·257, with a repeated prime, is among the ten highest: in binary 10000000100, almost no k avoids carries. P4 failed for this reason. The protocol named the digits as a cause and then predicted from the number of prime factors alone.
- **Why P3 failed, as far as I can see:** numbers with many divisors tend to be divisible by 4, 8, 9, and those lose a large share of coefficients. So "many rectangles" and "repeated small primes" go together in this range, and the two scales inherit a common cause. The correlation is with that cause, not between the mechanisms. Not tested separately.
- **The scale is not monotone in anything simple.** Within "twice a prime" b runs from 0.40 to 0.995, depending on the binary digits of the number.

## What this does not show

- Numbers up to 2000. b depends on digits; near powers of 2 or 3 it behaves differently from elsewhere.
- Prior art not searched; the distribution of b over composites may be known.
- Two scales that agree to 0.69 are not one scale. Whether a single quantity underlies both was not found.
- An exact scale of composites with the primes at b = 1. No formula for the primes; nothing about the zeros or the form.

## Figure

`paper/fig/sekil_ks81.py` → `sekil-ks81-tr.png`. b(n) and KS-80's robustness are read from the result files and not recomputed; only the class of each number (squarefree or not, twice a prime or not) and its binary digits are derived from n in the script. Three panels: b(n) for every composite up to 2000, coloured by whether a prime factor is repeated, with 1022 and 1028 marked; b(n) against KS-80's robustness; and, for the 167 numbers that are twice a prime, b(n) against the number of ones in the binary expansion, with n below 200 drawn hollow. In that last panel the low value 0.40 belongs to n = 6; among n ≥ 200 the upper edge falls steadily as the number of ones grows.

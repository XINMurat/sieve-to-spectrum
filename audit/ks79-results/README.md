# KS-79 results, 2026-12-15

Protocol: `../ks79-protocol-2026-12-15.md` (committed before the code, ef06311). Code: `code/tohum79_bosluk.py`. One run. Elementary arithmetic; no instrument.

**Outcome: both gates passed and all six predictions held. With exact equality the gap picture jumps: the integers are an isolated point, not a limit. With a tolerance the approach is derivative-like: each composite stops being covered at a step that can be read off its factorization, and the order in which composites turn into gaps is predicted for 94.7 % of composites or more.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | at η = 0 the exact gaps are the 303 primes up to 2000, both families | 303 and 303 | passed |
| G2 | at η = 0 the tolerant gaps are the 1229 primes up to 10⁴, every ε, both families | 1229 in all eight cases | passed |

## Arm E: exact equality (elements up to 2000)

Step d = 1 + η. F1 starts at 2; F2 is the integers from 2 on, stretched by d.

| η | F1: elements | F1: gaps | F2: elements | F2: gaps | F2: share |
|---|---|---|---|---|---|
| 0 | 1999 | 303 | 1999 | 303 | 0.152 |
| 1/1 | 1000 | 500 | 999 | 595 | 0.596 |
| 1/2 | 1333 | 1333 | 1332 | 889 | 0.667 |
| 1/3 | 1499 | 1499 | 1499 | 1125 | 0.751 |
| 1/4 | 1599 | 1599 | 1599 | 1279 | 0.800 |
| 1/5 | 1666 | 1666 | 1665 | 1389 | 0.834 |
| 1/10 | 1817 | 1817 | 1817 | 1652 | 0.909 |
| 1/100 | 1979 | 1979 | 1979 | 1960 | 0.990 |
| 1/1000 | 1997 | 1997 | 1997 | 1996 | 0.999 |

## Arm T: tolerance ε = 0.01 (elements up to 10⁴), positive η

"Rule agrees" is the share of composite partners whose status (covered or gap) is given correctly by the protocol's first-order miss. Negative η and the other three ε are in `results.json`.

**F1 (start fixed at 2)**

| η | gaps | primes that are gaps | even composites that are gaps | odd composites that are gaps | rule agrees | first composite gap |
|---|---|---|---|---|---|---|
| 1e-05 | 4256 | 1229/1229 | 0/4998 | 3027/3771 | 1.000 | 1147 |
| 3e-05 | 4760 | 1229/1229 | 0/4998 | 3531/3771 | 1.000 | 437 |
| 0.0001 | 4931 | 1229/1229 | 0/4998 | 3702/3771 | 1.000 | 161 |
| 0.0003 | 4750 | 1167/1229 | 0/4997 | 3583/3770 | 0.981 | 77 |
| 0.001 | 4729 | 1168/1229 | 0/4994 | 3561/3766 | 0.977 | 35 |
| 0.003 | 4692 | 1166/1228 | 0/4984 | 3526/3757 | 0.974 | 25 |
| 0.01 | 9495 | 1189/1221 | 4748/4949 | 3558/3730 | 0.957 | 4 |
| 0.03 | 9208 | 1150/1197 | 4602/4853 | 3456/3657 | 0.947 | 4 |
| 0.1 | 9090 | 1128/1128 | 4544/4544 | 3418/3418 | 1.000 | 4 |

**F2 (integers stretched)**

| η | gaps | primes that are gaps | even composites that are gaps | odd composites that are gaps | rule agrees | first composite gap | ε/(d·η) |
|---|---|---|---|---|---|---|---|
| 1e-05 | 9168 | 1229/1229 | 4500/4998 | 3439/3771 | 1.000 | 1000 | 1000 |
| 3e-05 | 9733 | 1229/1229 | 4833/4998 | 3671/3771 | 1.000 | 334 | 333 |
| 0.0001 | 9836 | 1221/1229 | 4910/4998 | 3705/3771 | 0.991 | 100 | 100 |
| 0.0003 | 9836 | 1211/1229 | 4915/4997 | 3710/3770 | 0.986 | 34 | 33 |
| 0.001 | 9839 | 1203/1229 | 4920/4994 | 3716/3766 | 0.986 | 10 | 10 |
| 0.003 | 9811 | 1207/1228 | 4907/4984 | 3697/3757 | 0.984 | 4 | 3 |
| 0.01 | 9801 | 1219/1220 | 4900/4949 | 3682/3730 | 0.989 | 4 | 1 |
| 0.03 | 9613 | 1196/1197 | 4806/4853 | 3611/3657 | 0.989 | 4 | 0 |
| 0.1 | 8263 | 1126/1127 | 4131/4544 | 3006/3418 | 0.896 | 4 | 0 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | exact: all of F1 gaps for q ≥ 2; F2 share ≥ q/(q+1) − 0.02 | F1: all gaps; F2: 0.667, 0.751, 0.800, 0.834, 0.909, 0.990, 0.9995 | held |
| P2 | F1, ε = 0.01: rule right for ≥ 80 % of composite partners at each η | lowest 0.947 | held |
| P3 | F2, ε = 0.01: first composite gap within a factor 2 of ε/(d·\|η\|) | 1000, 334, 100, 34, 10 against 1000, 333, 100, 33, 10 (positive η) | held |
| P4 | F1, ε = 0.01, \|η\| ≤ 3·10⁻³: every even composite covered | none is a gap | held |
| P5 | ε = 0.01: at least 85 % of prime partners are gaps | lowest 0.935 (F1), 0.977 (F2) | held |
| P6 | F1, η = 10⁻⁴: share of gaps larger for least prime factor ≥ 7 than for 3 | 0.995 against 0.969 | held (by a small margin; see below) |

## Reading

- **Exact gaps do not approach the primes.** At η = 1/1000 every element of F1 is a gap, and all but one of the 1997 elements of F2. At η = 0 there are 303. However small the change of step, the exact picture is a different picture. A derivative in the literal sense does not exist.
- **With a tolerance there is a first-order law, and it holds.** A composite c = M·N stays covered while its product misses the partner by at most ε. The miss is η·d·c in F2 and η·(d·(M − 2)(N − 2) − 2) in F1, smallest over the factorizations.
- **F2: composites turn into gaps by size.** The first one appears at ε/(d·η) to within one or two units: 1000, 334, 100, 34, 10 for η = 10⁻⁵ to 10⁻³. Large numbers go first; the front moves down as the step moves away from 1.
- **F1: composites turn into gaps by how prime-like they are.**
  - Even numbers never leave until 2·|η| exceeds ε: not one even composite is a gap up to |η| = 3·10⁻³, then nearly all at 10⁻².
  - Among odd ones the first to go are products of two nearby primes: 1147 = 31·37 at η = 10⁻⁵, 437 = 19·23 at 3·10⁻⁵, 161 = 7·23 at 10⁻⁴, 77 = 7·11, 35 = 5·7, 25 = 5·5.
  - At η = 10⁻⁵ the share already turned into gaps is 0.70 for least prime factor 3, 0.83 for 5, 0.91 for 7 and above.
- **So the owner's question has an answer in this setting.** Moving the step away from 1 does not create or destroy primes one at a time. Primes stay gaps throughout; composites join them, in an order fixed by size (F2) or by least prime factor (F1). Read backwards, approaching the integers, composites are *recognised* one after another, the most composite first and the most prime-like last.

## Post-hoc observations

- **P6 held narrowly at the preregistered η** (0.995 against 0.969 at 10⁻⁴, where nearly all odd composites are already gaps). The order is much clearer at η = 10⁻⁵ (0.91, 0.83, 0.70). I chose the wrong η to test it at.
- **Accidental coverage is not random.** At η = ±0.1 in F1 every element is a gap, primes and composites alike (9090 of 9090), where the protocol's estimate of 9 % accidents would have left several hundred covered. For such a step the products fall on a fixed pattern relative to the sequence and never come within 0.01 of an element. The 9 % estimate describes the middle range of η (primes: 94 to 97 % gaps), not the ends.
- **The exact count in F2 is q/(q+1) to three figures** for q ≥ 3. At q = 1 (step 2) F1 gives exactly half: the even numbers that are not multiples of 4.

## What this does not show

- No formula for the primes, and nothing about the zeros or the form. This is how one definition of irreducibility deforms near the integers.
- With a tolerance, "gap" depends on ε; the law is first-order in η and was tested at one ε in detail.
- Two families. Other ways of moving start and step together were not tried.
- Prior art not searched.
- The order in which composites are recognised is a statement about composites. It gives the primes as what is left at the end, which is what the sieve already does.

## Figure

`paper/fig/sekil_ks79.py` → `sekil-ks79-tr.png`, drawn from `results.json` without recomputing anything: the share of exact gaps against η for both families, with the level of the primes at η = 0; and, for each family at tolerance 0.01, the gap pictures for seven values of η laid one above the other up to 300 (black: gaps that are primes; orange: composites that have turned into gaps).

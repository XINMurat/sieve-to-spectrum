# KS-67 results, 2026-12-14

Protocol: `../ks67-protocol-2026-12-14.md` (committed before the code, 14c133c; amended before the run, e077b80). Code: `code/tohum67_nitelik_kazanc.py` (36518a8). One run.

**Outcome: gate G2 failed as registered. By the protocol's own rule no prediction is read.** The measurements are kept below; everything said about them is post-hoc.

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | sieve agrees with trial division on 2000 numbers and with the tabulated count | agrees; 1,193,280 primes | passed, with an error in the protocol (below) |
| G2 | planted gain between 0.0036 and 0.0144 bits, above its null | +0.00204 bits; above its null | **failed** (below the interval) |
| G3 | R30 over B0 exceeds its null | +0.91129 | passed |
| G4 as registered | every shuffled gain below 0.002 in absolute value | largest in absolute value 0.770 | failed, as the amendment said it would |
| G4 amended | no shuffled gain above +0.002 | largest -0.00034 | passed |

- **The protocol's count was wrong.** It wrote π(3·10⁷) − π(10⁷) = 1 857 859 − 664 579 = 1 192 280. The subtraction is 1 193 280, which is what the sieve gives. The two tabulated values were right; the arithmetic in the protocol was not.
- **Why G2 failed.** The gate read the raw gain. Adding any attribute to a count table adds cells, and the cells cost bits on held-out data whether or not the attribute carries information: the shuffled planted bit loses 0.0043 to 0.0046 bits. The amendment saw this for G4 and missed that G2 has the same flaw. The gate is not rescued after the fact.

## Measurements

Primes between 10⁷ and 3·10⁷: 1,193,280; 597,000 train, 596,280 test; 51 gap classes. Bits per prime on the test blocks.

| step | base | with attribute | gain | 20 shuffles | gain − largest shuffle | exceeds by 0.0005 |
|---|---|---|---|---|---|---|
| R30 over B0 | 4.33321 | 3.42193 | +0.91129 | -0.00058 to -0.00034 | +0.91163 | yes |
| R210 over R30 | 3.42193 | 3.17394 | +0.24799 | -0.03270 to -0.03182 | +0.27981 | yes |
| PG over R210 | 3.17394 | 3.22786 | -0.05393 | -0.11480 to -0.11342 | +0.05950 | yes |
| F2 over R210 | 3.17394 | 3.23760 | -0.06366 | -0.06459 to -0.06378 | +0.00012 | no |
| F3 over R210 | 3.17394 | 3.23791 | -0.06397 | -0.06482 to -0.06385 | -0.00012 | no |
| F2+F3 over R210 | 3.17394 | 3.94078 | -0.76684 | -0.76962 to -0.76664 | -0.00021 | no |
| planted over R210 | 3.17394 | 3.17189 | +0.00204 | -0.00456 to -0.00427 | +0.00631 | yes |

## Predictions

Not read (G2). For the record, what the script computed: P1 True, P2 True, P3 True, P4 True, P5 True.

## Post-hoc observations (not findings)

- **The columns.** Knowing p mod 30 removes 0.91 of 4.33 bits; mod 210 a further 0.25. Far above the 0.2 and 0.03 of P1 and P2: the predictions were low by a factor of four to eight.
- **The gap before p.** Raw gain -0.05393, but its shuffles lose about 0.114: net of the cell cost it carries roughly 0.059 bits. Consecutive gaps are not independent once the column is known. Whether the column of the previous prime (which p mod 210 and the previous gap determine together) accounts for all of it was not separated.
- **The Fermat quotients.** F2 sits +0.00012 from its largest shuffle, F3 -0.00012, both together -0.00021; the shuffles themselves spread over about 0.001. F2 is above all 20 of its shuffles by an amount a quarter of the registered margin. Nothing is claimed from it.
- **The planted bit.** Net of its largest shuffle it carries 0.0063 bits against a designed 0.0072 (the bit is not balanced: 47.5 % of gaps are above the median). An instrument that read gains net of the shuffles would have recovered it.

## What is owed

- A second protocol with the instrument corrected in advance: gains read net of the shuffled mean, the planted gate stated on that quantity, and a range disjoint from this one (3·10⁷ to 5·10⁷), so that nothing seen here can tune it.
- The question of Y9 is not answered by this run.

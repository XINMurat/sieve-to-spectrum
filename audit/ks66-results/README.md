# KS-66 results, 2026-12-13

Protocol: `../ks66-protocol-2026-12-13.md` (committed before the run, c7686af). Code: `code/tohum66_bant_genis.py`. One run.

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | band 150 gives KS-65's 4.54131963·10⁻⁶⁴ | 4.54131963·10⁻⁶⁴ | passed |
| G2 | band 250 same at 240 digits; band 200 same with doubled quadrature | identical to the ten digits printed | passed |
| G3 | positive, non-increasing with the band | true | passed |

## Measurements (L = log 14)

| band | dimension | λ_min | log₁₀ | above 0.5 | the rest |
|---|---|---|---|---|---|
| 150 | 65 | 4.54·10⁻⁶⁴ | −63.34 | 51 | 14 |
| 200 | 86 | 2.02·10⁻⁶⁴ | −63.69 | 72 | 14 |
| 250 | 107 | 1.58·10⁻⁶⁴ | −63.80 | 93 | 14 |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | log₁₀ λ_min at band 250 in [−67.0, −64.5] | −63.80 | **refuted** (too high) |
| P2 | change below 1 decade between bands 200 and 250 | 0.11 decade | held |
| P3 | 14 or 15 eigenvalues not above 0.5 at bands 200 and 250 | 14 and 14 | held |
| P4 | log₁₀ λ_min at band 250 below −64.5 | −63.80 | **refuted** |

## Reading

- **The value settles.** From band 200 to 250 it moves by a factor 1.28; the steps are now 0.35 and 0.11 decade. In this basis the smallest eigenvalue of the even sector at L = log 14 is about 1.6·10⁻⁶⁴. A limit is not proved; the last step is still a quarter of the value.
- **The extrapolation of the protocol was wrong.** It took the three steps of KS-65 (8.9, 5.4, 2.7 decades) as roughly halving and predicted two more decades. The fall stopped much more sharply, shortly after the band passed 150. P1 and P4, which rested on it, are refuted.
- **Against Zhu's Table 3.** The first interpolation (ln(−ln λ*) linear in L between his entries at 1.2 and 1.4) gives 2.9·10⁻⁶⁴; ours at band 250 is 0.54 of that. At log 6 the same ratio was 0.87 (KS-65). His entries are upper bounds from a sine basis, and his text puts the even floor 20 to 40% below them, so a ratio below one is the expected direction. The interpolation spans 29 decades between two entries, and the normalisations were not matched term by term; agreement within a factor of two is what can be claimed.
- **The count of eigenvalues that are not large is 14 at every band from 120 to 250** (KS-65 and this run), while the large ones grow with the dimension.

## Post-hoc observation

- The second interpolation written in the protocol (his law with c between 19.16 and 20.02) gave a range from −62.8 to −65.7; the measured −63.8 corresponds to c ≈ 19.45. With one window this says nothing about the law.

## What this does not show

- One window, one basis, an interpolated comparison. Nothing about positivity or its reason.

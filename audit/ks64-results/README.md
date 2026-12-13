# KS-64 results, 2026-12-13

The protocol `../ks64-protocol-2026-12-13.md` and the code were committed before the run (509b1a2). One run of a few minutes. The minimal eigenvector of the Weil form at two new windows, with frequencies up to 60 and the 13 zeros of ζ below 60, as in KS-57. The row for L = log 14 is KS-57's, for comparison.

| | Required | Result | |
|---|---|---|---|
| Gate | λ_min > 0, two precisions agree to 10⁻³, at both windows | positive; no difference at the printed precision | passed |
| P1 | 13 to 15 eigenvalues above 0.5 at both windows | 14 and 14 | held |
| P2 | log₁₀ of the error linear in k, R² ≥ 0.97, at both windows | 0.965 at log 6, 0.996 at log 30 | **refuted** (at log 6) |
| P3 | log₁₀ λ_min in [−22.3, −13.4] and in [−89.3, −53.6] | −21.7 and −69.7 | held |
| P4 | log₁₀ error on γ₁ within 8 of log₁₀ λ_min | 3.5 and 4.5 apart | held |
| P5 | exactly 13 sign changes, every γ_k within 10⁻³, at both windows | 13 and 13; at log 6 the errors on γ₁₂ and γ₁₃ are 3·10⁻³ and 4·10⁻² | **refuted** (at log 6) |
| P6 | the two slopes differ by more than 20% | 1.37 and 3.20 decades per zero | held |

| L | primes | dimension | large / small eigenvalues | λ_min | error on γ₁ | error on γ₁₃ | slope (decades per zero) | R² |
|---|---|---|---|---|---|---|---|---|
| log 6 | 2, 3, 5 | 19 | 14 / 5 | 2.0·10⁻²² | 7·10⁻¹⁹ | 4·10⁻² | 1.37 | 0.965 |
| log 14 (KS-57) | 2 … 13 | 27 | 14 / 13 | 3.6·10⁻⁴⁷ | 4·10⁻⁴³ | 1·10⁻¹³ | 2.33 | 0.996 |
| log 30 | 2 … 29 | 34 | 14 / 20 | 1.8·10⁻⁷⁰ | 6·10⁻⁶⁶ | 1·10⁻²⁵ | 3.20 | 0.996 |

## Reading

- **The count held exactly.** At all three windows 14 eigenvalues are above 0.5, and the number of small ones is the dimension minus 14. The small directions are the ones the 13 zeros of the band leave free. This was predicted from one window and held at two more.
- **The size of λ_min was predicted within the band, and close to its centre.** Carrying 3.57 decades per small direction over from log 14 gave −17.9 and −71.4; the run gave −21.7 and −69.7.
- **The ladder is there and its rate grows with the window.** 1.37, 2.33 and 3.20 decades per zero at log 6, log 14 and log 30. The claim of G2, that the rate is set by L, survived the test the seed named.
- **Three primes place thirteen zeros, eleven of them well.** At L = log 6 only 2, 3 and 5 enter. The transform has exactly 13 sign changes below 60; γ₁ is read to 7·10⁻¹⁹ and γ₁₁ to 3·10⁻⁴; the last two are off by 3·10⁻³ and 4·10⁻². P5 asked for 10⁻³ on all thirteen and failed on these two.
- **P2 failed narrowly, at the short window.** R² = 0.965 against 0.97. The ladder at log 6 bends: the steps are larger at the bottom (2.9 decades from γ₁ to γ₂) than at the top (about 1 from γ₁₁ to γ₁₂). By the protocol's wording P2 is refuted, and its consequence stands as written there in the weak form: the ladder is not exactly geometric at every window.

## What this does to seed G2

- The observation now stands at three windows, with two of them predicted in advance: a ladder, steeper for longer windows, with λ_min and the error on γ₁ falling together (3.5 to 4.5 decades apart throughout).
- The illet of the seed, a Poisson blur inverted at an exponential price, was not tested. What predicted the numbers was a count of free directions and one number per direction taken from the data. The prolate mechanism of the cited authors is not excluded.
- G2 is no longer untested. Its claim holds as an observation, with "geometrically" weakened to "close to geometrically, with a bend at short windows". It is not promoted to a hypothesis candidate: there is still no derivation of the 3.5 decades per direction.

## Post-hoc (not preregistered)

- **Decades per small direction:** 4.34 at log 6, 3.57 at log 14, 3.49 at log 30. Not constant, and falling slowly.
- **Slope against L:** the slope divided by L is 0.76, 0.88 and 0.94 for the three windows; the slope grows a little faster than L. Three points.
- **The small eigenvalues themselves form a ladder** at log 30: twenty of them, from 10⁻⁷⁰ to 0.23, with steps between 1.6 and 6.5 decades, larger at the bottom.
- **The error on γ₁ is larger than λ_min by 10^3.5 to 10^4.5 at all three windows.**

## Limits

- Three windows, one band, one basis. The count "14" is for the band up to 60; no other band was run.
- The comparison zeros come from mpmath at 110 digits; the errors at log 30 (down to 10⁻⁶⁶) are well above that floor.
- Nothing here is new mathematics. It extends a reproduction of Connes–Consani–Moscovici (arXiv:2511.22755) to two more windows on the same instrument.

## Added on 2026-12-13, after the results were committed: prior art, and a comparison with a published table

- **The exact count of sign changes is an instance of a theorem.** Connes and van Suijlekom (arXiv:2511.23257) prove that if the lowest spectral value of such a form is a simple, isolated eigenvalue with even eigenfunction, all zeros of the eigenfunction's Fourier transform are real. Read: abstract and statement of Theorem 1.2.
- **The fall of λ_min with the window is the subject of X. Zhu, arXiv:2608.24827.** His λ*(L) is the infimum over all even test functions supported in [−L, L], with no band limit; his L is half of ours. Read: abstract, introduction, Table 3.
- **Comparison with his Table 3** (certified upper bounds), made after the run:

| our window | his L | his bound | ours (band up to 60) | his T* = 2πe^{2L} |
|---|---|---|---|---|
| log 6 | 0.896 | 5.9·10⁻²³ at 0.9 | 2.0·10⁻²² | 38 |
| log 14 | 1.32 | between 1.0·10⁻⁴⁸ (1.2) and 1.9·10⁻⁷⁷ (1.4) | 3.6·10⁻⁴⁷ | 88 |
| log 30 | 1.70 | between 8.6·10⁻¹²¹ (1.6) and 7.9·10⁻¹⁸⁶ (1.8) | 1.8·10⁻⁷⁰ | 188 |

- **Reading.** Where our band covers his resolution limit T* (log 6), the two agree within about a factor of two, which his text allows for (he reports the even floor 20 to 40% below his sine-basis bounds, and the normalisations were not matched). Where the band stops short (log 14, log 30), our value is far above his: it is the minimum over a band-limited space. The count "14 large eigenvalues" and the "3.5 decades per small direction" are therefore properties of the band limit at 60, not of the window. P1 and P3 held as statements about this instrument; they say nothing about the window form itself.
- **Double precision.** His paper documents spurious negative eigenvalues from float64 evaluation; the four false zeros of arm F in KS-57 are the same effect.

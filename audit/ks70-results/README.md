# KS-70 results, 2026-12-14

Protocol: `../ks70-protocol-2026-12-14.md` (committed before the code, 2d64ce7). Code: `code/tohum70_sifirdan_yer.py` (761f6a0). One run. Zeros: `zeros-2000.json`, computed here with mpmath.

**Outcome: all four gates passed. Four predictions held, two failed (P3 and P5), both in the same direction: the zeros say more, further out, than I predicted.**

## Gates

| | Expected | Result | |
|---|---|---|---|
| G1 | γ₁ to 12 decimals; zero count matches Riemann–von Mangoldt within 1 | formula gives 1999.38 at γ₂₀₀₀ = 2515.2865 | passed |
| G2 | planted control in the largest band shows a gain, net within 0.03 of 0.1133 | +0.0904 | passed |
| G3 | false zeros show a gain in no band | none (largest net +0.0798, inside its shuffle spread) | passed |
| G4 | sieve agrees with trial division on every candidate | agrees (5292 candidates) | passed |

## Measurements

Candidates: n coprime to 30, 160 ≤ n < 20 000. Target: n is prime. Bits per candidate on the test blocks.

**First 2000 zeros (T = 2515.3)**

| r = T/(πn) | n | candidates | base (bits) | net gain ± shuffle sd | fraction removed | shows a gain |
|---|---|---|---|---|---|---|
| 2–5 | 161–397 | 64 | 0.933 | +0.7586 ± 0.0959 | +0.813 | yes |
| 1–2 | 401–799 | 108 | 0.991 | +0.8391 ± 0.0759 | +0.847 | yes |
| 0.5–1 | 803–1601 | 213 | 1.026 | +0.8026 ± 0.0404 | +0.782 | yes |
| 0.2–0.5 | 1603–4003 | 641 | 1.004 | +0.7530 ± 0.0119 | +0.750 | yes |
| 0.1–0.2 | 4007–8003 | 1067 | 0.985 | +0.4018 ± 0.0071 | +0.408 | yes |
| 0.04–0.1 | 8009–19999 | 3199 | 0.970 | +0.1516 ± 0.0024 | +0.156 | yes |

**First 1000 zeros (T = 1419.4)**

| r = T/(πn) | n | candidates | base (bits) | net gain ± shuffle sd | fraction removed | shows a gain |
|---|---|---|---|---|---|---|
| 2–5 | | 18 | | | | too few, skipped |
| 1–2 | 227–451 | 61 | 0.960 | +0.8095 ± 0.0988 | +0.843 | yes |
| 0.5–1 | 457–901 | 120 | 0.987 | +0.8911 ± 0.0660 | +0.903 | yes |
| 0.2–0.5 | 907–2257 | 361 | 1.003 | +0.5755 ± 0.0225 | +0.574 | yes |
| 0.1–0.2 | 2261–4517 | 603 | 1.010 | +0.3125 ± 0.0118 | +0.309 | yes |
| 0.04–0.1 | 4519–11293 | 1807 | 0.983 | +0.1036 ± 0.0045 | +0.105 | yes |

**False zeros (2000 uniform frequencies)**

| r = T/(πn) | n | candidates | base (bits) | net gain ± shuffle sd | fraction removed | shows a gain |
|---|---|---|---|---|---|---|
| 2–5 | 161–397 | 64 | 0.933 | -0.0723 ± 0.0890 | -0.078 | no |
| 1–2 | 401–799 | 108 | 0.991 | +0.0798 ± 0.0604 | +0.080 | no |
| 0.5–1 | 803–1601 | 213 | 1.026 | +0.0043 ± 0.0361 | +0.004 | no |
| 0.2–0.5 | 1603–4003 | 641 | 1.004 | -0.0139 ± 0.0119 | -0.014 | no |
| 0.1–0.2 | 4007–8003 | 1067 | 0.985 | +0.0004 ± 0.0072 | +0.000 | no |
| 0.04–0.1 | 8009–19999 | 3199 | 0.970 | +0.0003 ± 0.0022 | +0.000 | no |

## Predictions

| | Expected | Result | |
|---|---|---|---|
| P1 | r 2–5: fraction at least 0.7 | 0.813 | held |
| P2 | r 1–2: fraction at least 0.4 | 0.847 | held |
| P3 | r 0.04–0.1: fraction below 0.05 | 0.156 | **refuted** |
| P4 | fraction does not fall by more than 0.05 towards higher r | largest fall 0.034 | held |
| P5 | fraction first exceeds 0.5 in band 0.5–1 or 1–2 | it already does in 0.2–0.5 (0.750) | **refuted** |
| P6 | N = 1000 within 0.2 of N = 2000 in bands with at least 100 candidates each | differences 0.120, 0.176, 0.099, 0.051 | held |

## Reading

- **Position is in the spectrum, in the same bits.** With the zeros up to height T, about four fifths of "is this candidate prime" is removed for n up to roughly T/(0.2π), and 15 % is still removed at n forty times further out. KS-69, with the same ruler, found nothing above 0.0005 bits in four attributes of the prime itself.
- **My scale was wrong by a factor of about four.** I predicted that half the information appears when r is between 0.5 and 2 and that almost nothing is left below r = 0.1. Half is already passed at r 0.2–0.5, and r 0.04–0.1 keeps 0.156. As the protocol required for a failure of P3, this was checked against the false zeros: they show nothing in any band, so the gain far out is carried by the zeros and not by the instrument.
- **The top is flat and noisy.** The three highest bands give 0.78 to 0.85 with shuffle spreads of 0.04 to 0.10 bits on 64 to 213 candidates. They do not distinguish 0.8 from 0.9, and they do not show the fraction approaching 1.

## What this run cannot say (written after the owner asked how the zeros are obtained)

- **The zeros are not an independent source.** They are computed from zeta, and zeta is built from the integers, so from the primes. The explicit formula is a change of representation, like a signal and its frequency content. The run measures how many frequencies are needed to read a position; it does not explain the position.
- The protocol's limits say "the run measures; it cannot discover" and "nothing here bears on why the zeros are where they are". The circle was not spelled out there; it is spelled out here.
- So the sentence for the project is: the place of a prime is not in the prime's own attributes (KS-69); it is in the zeros (KS-70); and the zeros are the primes written another way. Question 3 of seed Y8 moves down one level and stays open.

## Post-hoc observations

- **Why the far band keeps 15 %.** Not established. The argument in the protocol asked the sum to separate a candidate from its neighbours. A blurred sum does less and still helps: it says whether the stretch around n holds more or fewer primes than average. Whether that accounts for 0.15 bits was not computed.
- **r is not the whole scale.** In band 0.2–0.5 the two curves give 0.750 (N = 2000) and 0.574 (N = 1000): inside P6's tolerance of 0.2, but 8 shuffle spreads apart. Something besides r matters.
- **Bases above 1 bit.** A binary target cannot have more than 1 bit; bases of 1.00 to 1.03 appear because the base is the training rate scored on the test blocks, and the two rates differ in small bands.
- **The planted control** carries 30 % noise by design and gives 0.09 to 0.18 bits; the real zeros give far more in every band.
- **Ringing** was not smoothed. A smoothed sum might push the top bands nearer to 1; that would be a new protocol.

## Illustration added after the run (not preregistered, not a test)

The owner asked what p − 1 and p + 1 do at the zeros where the sum cancels. `paper/fig/sekil_sifir_yonu.py` → `sekil-sifir-yonu-tr.png` shows, for a number x, the mean of cos(γ·log x) over the 2000 zeros stored here.

- At a prime the mean is negative (−0.089 at 101, −0.085 at 127, −0.071 at 241); at p − 1 and p + 1 it lies inside the noise of random directions (about ±0.016). Prime powers show a smaller dip (128 = 2⁷: −0.015).
- The depth follows −(T/2πN)·Λ(x)/√x, a formula of Landau written here from memory and not looked up. Over the 278 primes between 100 and 2000 the correlation of measured with predicted is 0.965; the measured dips are a little shallower than predicted, for a reason not examined.
- Near 4000 the dips are broad and spill over the neighbours (4000 and 4002 read −0.024 and −0.037 beside 4001 at −0.033). The angle between the arrows of p and p + 1 at the highest zero is 24.8 radians at 101 and 0.6 at 4001.
- This is the attribute of KS-70 seen at single points, not a second signal. It makes visible the guess recorded above for the 15 % kept far out: the sum no longer points at one number and still points at a neighbourhood. That remains a guess.

## Correction, 2026-12-14, after KS-71

Two lines above say that in the far band the sum "no longer points at one number and still points at a neighbourhood". KS-71 tested this. With the neighbourhood held fixed the attribute is higher at primes than at non-primes, so the sum does still point at the number, faintly, and that is most of the 15.6 %. The neighbourhood alone carries 0.014 to 0.019 bits against the zeros' 0.152. The earlier lines are left as written.


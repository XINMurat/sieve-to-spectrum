# KS-24 results, 2026-12-12

The protocol is `../ks24-protocol-2026-12-12.md`, committed before the run. Raw output is in `results.json`.

| | Prediction | Result | Verdict |
|---|---|---|---|
| G1 | 4·10⁶ truncation reproduces KS-18 A1 | 3 of 5 near; peak/median 4.880 | passed |
| P1 | peak/median ≥ 4.9 at 4·10⁷ | **3.42** | **refuted** |
| P2 | ≥ 3 of 5 near zeros at 4·10⁷ | **2** (21.16, 30.44; 13.93 is 0.20 from γ₁) | **refuted** |

T4 is refuted: pointwise visibility does not grow from 4·10⁶ to 4·10⁷. It falls.

## Why the mechanism stated in advance was wrong

It assumed the noise scales like √n. The measured std(r)/√n is 12.9 up to 4·10⁶ and 17.1 on [2·10⁷, 4·10⁷], so the noise grows faster than √n. The ratio 1.32 lies between that of log n (1.19) and log² n (1.41). The signal 4(ψ − n) does scale like √n.

There is also an instrument effect. The pointwise pipeline samples 40 000 grid points rather than averaging, so on the longer range each sample stands for more integers and nothing averages them out.

## Descriptive

- **KS-19 holds at ten times the range.** The fitted coefficient of ψ(n) − n is **ĉ = 4.0015**, against 4.0097 at 4·10⁶ and the predicted 4.
- **After subtracting ĉ(ψ − n):** no peak is near a zero; peak/median is 2.87.

## Reading

The additive fiber's zero signal is still exactly 4(ψ − n), even more precisely so at the larger range. In a single count, however, it sinks relative to a noise that grows faster than √n. The average (KS-18 P1a) is the stable way to see the zeros; the pointwise view is not. This sharpens §5, where an earlier version had overcorrected toward "pointwise visible".

# Kıyas seeds: Moitra separation and the KS-28 miss (2026-12-13)

## Problem in one sentence

In KS-28 the matrix pencil recovered γ₁, γ₂, γ₃, γ₅ to within 0.01 but missed γ₄ by 0.025 (threshold 0.02). Was that a resolution limit of the instrument, or something else?

Source of the tool: the DortYon papers (read only) cite Moitra's bound for Vandermonde conditioning. DortYon is not evidence here. Only the tool is borrowed.

## Pre-computation (done before writing the seeds)

- Δu = (log 10⁷ − log 100)/2047 = 0.005624. Pencil window L + 1 = 683 samples.
- Moitra (2015): if m ≥ 1/Δ + 1 samples, with Δ the minimum separation in cycles per sample, then σ_min(V)² ≥ m − 1/Δ − 1. In γ units, the pencil window separates pairs with Δγ ≥ 2π/((L+1)Δu) = **1.636**.
- γ₅ − γ₄ = 2.510 → 1/Δ = 445 < 683, so σ_min² ≥ 237. **By Moitra, γ₄ and γ₅ are resolvable.**
- Among the first 20 zeros, gaps of 1.485 and 1.440 fall below 1.636.

## M1 [H-aday]: Moitra predicts which pairs the pencil splits

- **Claim.** For a synthetic signal with exact explicit-formula amplitudes, the ratio r = Δγ·(L+1)·Δu/2π orders the outcome. Pairs with r ≥ 1.2 are recovered. Pairs with r < 0.8 mostly fail.
- **Illet.** The pencil is a Vandermonde fit. Its noise gain is 1/σ_min(V), and Moitra bounds σ_min by separation × window.
- **Breaking point.** Moitra's bound is sufficient, not necessary. At high SNR super-resolution works below r = 1. So the second half can fail and the first still hold.
- **Cheapest refutation.** Synthetic first 30 zeros, noise 0.02, five values of L. Seconds.
- **Prior art.** Moitra, STOC 2015 (super-resolution and the condition number of Vandermonde matrices); Hua & Sarkar 1990 (matrix pencil). Searched from memory, not online. No originality claim: this checks the tool on our signal.
- **Arbiter.** runtime.
- **Tier.** [H-aday].

## M2 [H-aday], against the "resolution" reading: the miss is truncation

- **Claim.** The γ₄ miss is not resolution (margin 683 vs 445). It comes from zeros beyond what M = 40 singular vectors model (about 20 conjugate pairs, up to γ ≈ 77): the unmodelled tail leaks into the modelled modes. Raising M fixes γ₄. Changing L at M = 40 does not.
- **Illet.** Truncated SVD treats the tail as structured noise, which biases nearby modes.
- **Breaking point.** If the error is intrinsic to the data (the step function ψ, the size of the window), neither M nor L will fix it.
- **Cheapest refutation.** Real signal from KS-28: M ∈ {40, 80, 120} and L ∈ {N/4, N/3, N/2}.
- **Capacity control (A2).** Raising M adds capacity. Control arm: a synthetic signal with **no tail** (first 20 zeros only) gets the same M increase. If extra M also helps there, the gain is generic, not tail modelling. The positive arm is a synthetic signal with a tail (first 200 zeros).
- **Prior art.** The bias of truncated ESPRIT/pencil under model-order underestimation is standard signal-processing knowledge. No specific reference was verified; flagged.
- **Arbiter.** runtime.
- **Tier.** [H-aday].

## Discards

- **The DortYon guard-band "law" (L* ≈ 11/g).** I could not find it defined in DortYon's papers; makale.md gives a guard band ≈ ln N/κ in a different setting. Not transferred. A discard, not a seed.
- **DortYon masks, norm, "Dirichlet kernel".** Name collisions; no illet.
- **Log-prime frequencies in the kernel.** [GB]: DortYon M253 refuted it.

## Pair pass

- M1 and M2: **depends_on.** M2's "not resolution" premise rests on Moitra being the right yardstick (M1). If M1's first half fails, M2 loses its premise.
- 2 seeds, about 1.5 independent bets.

## Base rate (AD6)

KS-28 already hit three of its four predictions. A miss of 0.005 above the threshold is small. Honest expectation: M1's first half holds; M2 is a coin flip.

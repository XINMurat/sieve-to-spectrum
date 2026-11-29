# Experiment — KS-08: blindness outside good windows

2026-11-29 · **18/18 exact checks passed. The KS-05–08 series is complete.**

> [Türkçe](../tr/16-deney-tohum8-pencere-korlugu.md)

[K] Finite checks used exact integer/rational computation and symbolic simplification. The infinite-family result is justified separately below, not extrapolated from 18 checks. These synthetic functions are not counterexamples to actual L-function results, Landau or RH. No novelty or external literature-search claim is made; the historical Kıyas [S] seed is preserved.

## Prospective protocol and objects

The [protocol](../../audit/ks08-protocol-2026-11-29.md) was written before execution. For n≥1 and x>0:

    Y_n = 2^(3^n)
    W = union_n [Y_n, Y_n²]  (closed intervals)
    f(x) = 0
    g(x) = 0 on W; x otherwise.

Observing only the restriction to W cannot distinguish f from g: both are zero there. They differ outside.

## Finite checks

| Check | Outcome |
|---|---|
| Left endpoint, midpoint, right endpoint of first three windows | 9/9: correct window, f=g=0 |
| X_n=2Y_n², n=1,2,3 | 3/3: in gaps, g−f=X_n>0 |
| Y_(n+1)=Y_n³>Y_n² | 3/3 exact integer checks |
| Fourth window start Y₄ | Infinite-family search finds membership; three-window truncation misses it |
| X/sqrt(X) for X=2Y² | Exactly sqrt(2)Y for Y>0 |
| Weighted integral of zero majorant in a good window | Exactly zero on [8,64] |

The first window is [8,64]; at x=36, f=g=0. The next begins at 512; in the gap, x=128 gives f=0 and g=128. The second and third gap samples were x=524288 and x=36028797018963968; large integers were not converted to floating point.

Membership is not truncated to three windows: start at y=8 and repeatedly cube y until x belongs to an interval or the next lower endpoint exceeds x. This terminates for every fixed finite x without storing an infinite list. The fourth-window test explicitly detects premature truncation.

## Instrument controls

Before targets, known-inside x=16 and known-outside x=128 passed. Deliberately using open intervals instead of closed ones was detected at all six endpoints. A faulty g=x implementation was distinguished at all nine inside samples. No numerical tolerance or post-result threshold adjustment was used.

## Separate algebraic argument for the infinite family

1. Y_n→∞ and Y_(n+1)=Y_n³. Since Y_n≥8, Y_n²<Y_n³, leaving gaps.
2. For every Y₀ there exists n with Y_n≥Y₀. Throughout that window f=g=0. Thus arbitrarily late good windows genuinely exist.
3. X_n=2Y_n² satisfies Y_n²<X_n<Y_n³=Y_(n+1), since Y_n>2. Therefore X_n is outside W and g(X_n)=X_n.
4. For every fixed θ<1, g(X_n)/X_n^θ=X_n^(1−θ)→∞. Hence no fixed C>0 gives g(x)≤Cx^θ for every sufficiently large x, whereas f satisfies that bound.

Identical window observations coexist with different global behavior. At θ=1/2 the gap ratio is sqrt(2)Y_n and grows without bound. The infinite conclusion follows from explicit sequences and exponent inequalities, not the finite table; it was not formalized in Lean.

## Implication for reading Lean

“For every Y₀ there is a later good window” cannot be replaced by “beyond some X₀ every x is good.” The synthetic model blocks inferring a global power bound from window observations alone.

It does not refute Lean's zero-free criterion: this arbitrary g has not been identified with Gm from a character family, nor shown to satisfy the Mellin/logarithmic-derivative relationship and other analytic hypotheses. A zero majorant can suffice on good windows without making g an object satisfying every input of the criterion. Its discontinuities also remind us that no identity with the actual analytic object was established.

## Closing the four experiments

| Experiment | Observed result | Conclusion not established |
|---|---|---|
| KS-05 | Finite ramp/Mellin computations and controls passed | No infinite-series truncation error; RH holds |
| KS-06 | Frequency and growth separately measured in 48 synthetic cases | A growth bound for the actual prime remainder |
| KS-07 | 14 symbolic checks separated cancellation and residue conditions | Positive weights alone prevent all cancellation |
| KS-08 | 18 checks and separate algebraic argument distinguish window/global behavior | Landau's criterion is false |

Four passes do not solve four open mathematical problems. They validate educational controls on classical mechanisms and invalid transfers. No superiority of Kıyas over free brainstorming or human-learning effect was measured. Historical protocols and [S] seeds remain unchanged, with results linked separately.

A possible next research task is to trace the actual Gm → Mellin/logarithmic derivative → poleData/Landau route with its conditions. That is neither an automatic consequence of these experiments nor verification performed here.

## Records and reproduction

- [Code](../../code/tohum8_pencere_korlugu.py)
- [18 checks, instrument controls and hashes](../../audit/ks08-results/results.json)

SymPy 1.14.0; raw timestamps are UTC. Code/protocol hashes were checked again. In a separate working copy without the result file:

```powershell
python code/tohum8_pencere_korlugu.py
```

The script refuses to overwrite an existing record. The full test list is in the protocol and all outputs are in JSON.

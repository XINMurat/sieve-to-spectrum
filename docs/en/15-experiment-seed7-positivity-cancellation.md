# Experiment — KS-07: positivity and cancellation

> **Current status (29 November):** the KS-05–08 series is complete; the four-experiment summary is in [piece 16](16-experiment-seed8-window-blindness.md). "Pending" statements below record the moment this report was written.

2026-11-29 · **14/14 exact symbolic checks and four instrument controls passed.**

> [Türkçe](../tr/15-deney-tohum7-pozitiflik-iptal.md)

[K] This verifies the stated algebraic expressions under their conditions using SymPy. The historical Kıyas [S] seed is preserved. No Lean kernel replay, actual L-function zero analysis or RH verification was performed. No new theorem is claimed; external prior art was not searched.

## Protocol before execution

The [protocol](../../audit/ks07-protocol-2026-11-29.md) was recorded before execution. Acceptance required all 14 exact equalities or nonzero-factor certificates, with no floating-point tolerance. Known zero/nonzero expressions and a deliberately wrong sign were tested first. Substituting P+P for P−P was detected as nonzero, with residue 2c. All four instrument checks passed before target execution.

## Duplicate contributions: why weights matter

For an arbitrary real-valued contribution G:

    1·G + 1·G = 2G
    1·G − 1·G = 0.

The second aggregate hides its component entirely. The first need not be nonzero everywhere: G itself may vanish.

For P(s)=c/(s−ρ), c≠0, away from the pole:

    P+P = 2c/(s−ρ),       P−P = 0.

Positive weights a,b and the same nonzero residue c give residue (a+b)c≠0. If c is also positive real, the residue is positive. Complete cancellation permits a removable extension to zero; it does not mean the original expression was defined at s=ρ.

## Distinct poles: the contrasting control

For c≠0 and ρ₁≠ρ₂:

    c/(s−ρ₁) − c/(s−ρ₂)
      = c(ρ₁−ρ₂)/((s−ρ₁)(s−ρ₂)).

Substituting ρ₁=ρ₂+d gives numerator c·d, nonzero when c,d≠0. The expression therefore cannot vanish identically. Its two residues are c and −c. A separate rational spot check c=3,ρ₁=1,ρ₂=2,s=4 returned −1/2.

Boundary checks were retained: c=0 or ρ₁=ρ₂ produces zero away from the poles. These violate the stated assumptions and are not counterexamples.

## Control against an overstrong interpretation

**Positive weights alone are insufficient.** Two contributions with weights 1,1 but opposite residues c,−c satisfy:

    1·c/(s−ρ) + 1·(−c/(s−ρ)) = 0.

The coefficients are positive, yet the component residues oppose each other. Thus “every positively weighted sum retains a pole” is false. Shared residues or appropriate sign/multiplicity structure is also required. This is a classical algebraic control against overgeneralizing the source, not a novel result.

## Limits of the Lean connection

CharFamily.a_pos excludes negative weights. The signed KS-07 example deliberately removes that condition and is not a counterexample within an admissible CharFamily. How positivity and multiplicities interact in the actual analytic chain requires separate source tracing. This experiment does not audit residues of actual logarithmic derivatives or the poleData/Landau proof. The abstract P terms are not asserted to be actual L-functions.

KS-05–07 are complete. KS-08, blindness outside windows, is next and was not run in this turn.

## Records

- [Code](../../code/tohum7_pozitiflik_iptal.py)
- [All 14 results, conditions, instrument checks and hashes](../../audit/ks07-results/results.json)

SymPy 1.14.0; the raw timestamp is UTC. Code/protocol hashes were checked after execution. In a separate working copy without the result file:

```powershell
python code/tohum7_pozitiflik_iptal.py
```

The script refuses to overwrite an existing result. Nonzero-factor arguments are written above in addition to software simplification output. No second algebra system or Lean replay was used.

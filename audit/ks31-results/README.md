# KS-31 results, 2026-12-12

The protocol (`../ks31-protocol-2026-12-12.md`) was committed before the run.

| | Prediction | Result | Verdict |
|---|---|---|---|
| Gate | The generic code reproduces KS-29 (0.50346, 1469 degeneracies) | exact | passed |
| P1 (blindness) | The real value lies within the range of 20 Beurling tables | real 0.503; Beurling 0.409–0.518 | **held** |

## Descriptive

- The 20 Beurling tables have mean ⟨r̃⟩ 0.478, standard deviation 0.026, and z = 0.97 for the real table.
- Mean degeneracies: 1600 for the Beurling tables, 1469 for the real table.
- Largest eigenvalue: 76.2 on average for the Beurling tables, 84.9 for the real table.

## Post-hoc observation (not tested)

The number of pseudo-primes among the 4000 generalized integers varies widely, from 305 to 686. The real table has 550 (π(4000)). This count correlates with ⟨r̃⟩ at −0.52.

A linear fit on that count predicts 0.468 for a table with 550 pseudo-primes. The real value sits 1.5 residual standard deviations above this. That is not significant, and the comparison was not preregistered.

A sharper follow-up would fix the pseudo-prime density to match the primes, for example by drawing one pseudo-prime in each interval where a prime falls. That would remove the density spread, which is the dominant source of variance here.

## Reading

At this resolution the statistic is **blind** to where the true primes are. Any table built from multiplication alone (unique factorization over some set of "primes") gives comparable level repulsion. What sets the spread is mainly how many primes the table has, not which ones they are.

So the spectral imprint seen in KS-29 belongs to the *multiplicative structure as such*. It does not belong to the particular primes of ℤ. Understanding that structure is understanding the class of all Beurling systems. Picking out ℤ's primes inside that class needs a finer instrument.

Scope: one size n, one statistic.

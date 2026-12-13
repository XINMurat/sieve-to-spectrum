# Kıyas distillation: a specification for the missing structure (2026-12-13)

## Problem in one sentence

Suppose a structure exists that makes the Weil form positive for a reason, and suppose we do not know it: what must it satisfy, clause by clause, and can those clauses be used to rule candidates out cheaply?

This is a distillation, not a generation. It turns the table of shadows (`kiyas-2026-12-13-golgeler.md`) and the runs after it (KS-60 to KS-64) into a checklist. Nothing was computed for it. Every reading is [S]. The move itself, working backward from the wanted object, is not new: it is how Weil's criterion, Grothendieck's standard conjectures and the programmes of Deninger and Connes are set up (known to me from abstracts and from memory; see the prior art of the shadows file).

## What positivity means here

- The Weil form sends a test function g to a number computed from the primes, the pole and the archimedean place. The Riemann hypothesis holds exactly when that number is never negative [Weil 1952; Bombieri 2000, as cited in the paper].
- Measuring that it is not negative (KS-55) gives no reason. A reason would be a map T from test functions into a space with a length, with form(g) = ‖T g‖². A squared length cannot be negative.
- For a curve over a finite field the reason is known: the form is an intersection number on the surface C × C, and the Hodge index theorem fixes its sign (from memory). Over ℤ no such surface is known.

## The specification

Each clause says what a candidate structure must do, where the clause comes from, and how a candidate is tested against it on the instruments of this repository.

| | A candidate must… | Source | Test on a candidate |
|---|---|---|---|
| S1 | reproduce the explicit formula: primes entering by log p, the two pole terms, the archimedean term | theorem (explicit formula) | its prime side agrees with the form of KS-55 to that run's accuracy |
| S2 | give the form as a squared length, for a reason that does not use the zeros | Weil's criterion | none on these instruments; this is the clause no run has touched (seed G1) |
| S3 | use the Euler product: a functional equation and the right density are not enough | KS-60, KS-61, KS-62 | applied to the series of x² + 5y² it must fail to give positivity |
| S4 | break when one prime is removed, at any size | KS-55 (deleting 2, 101 or 10 007 makes the form negative) | its reason cannot live at one place, or at ∞ alone |
| S5 | treat ∞ on the same footing as the primes, while ∞ supplies what the primes take away | KS-45 to KS-50, KS-56 | the shares by place match KS-56 |
| S6 | carry an operator, not only a count | KS-40, KS-41 | something acts on its objects and the zeros are that action's spectrum |
| S7 | not be the modular surface closed at a height | KS-53, KS-54, KS-58, KS-59 | its zeros do not move with a cut-off parameter |
| S8 | restricted to a window L and a band, have as many large directions as the band has zeros, plus one, and small directions of the measured sizes | KS-57, KS-64 | the counts 14 / 5, 14 / 13, 14 / 20 at L = log 6, log 14, log 30 in the band up to 60 |
| S9 | reduce, for a curve over a finite field, to the intersection pairing on C × C | theorem there (from memory) | not testable here |

## Candidates already tried, against the clauses

| Candidate | Fails | Run |
|---|---|---|
| A functional equation alone (Epstein series with two classes) | S3 | KS-60 |
| A sequence near the integers (Hurwitz zeta, a ≠ 1) | S3 | KS-62 |
| A grid near an arithmetic one (x² + c·y², c not in {1, 2, 3, 4, 7}) | S3 | KS-61 |
| The affine group ax + b of the table | no clause above; it showed that the symmetry must be larger than the two operations | KS-51, KS-52 |
| The modular surface with the cusp cut off | S7 (positive, wrong zeros) | KS-58, KS-59 |
| Björner's complex of squarefree numbers | S6 | KS-40, KS-41 |
| Random primes with the right density (Cramér) | S4 turned round: the form is negative | KS-55 |

## What the specification cannot do

- **It does not construct anything.** A list of properties does not show that something has them.
- **Every clause but S2 follows from "the zeros are on the line" together with known theorems.** A candidate that passes S1 and S3 to S8 has shown nothing about S2. This is seed G3 of the shadows file, and it applies to this whole table.
- **S8 is the only clause with numbers predicted in advance** (KS-64), and it too is a consequence of the zeros being on the line. It is a fingerprint for recognising a candidate, not evidence for one.
- **The clauses are not independent.** S3 and S4 both say the reason is global and multiplicative; S6 and S7 both say the spectrum must belong to the structure.

## Seeds

### Ş1 [S]: the form without primes is a test bed for S2

- **Claim.** For test functions supported in a window shorter than log 2 no prime enters, and the form is the pole and the archimedean term alone. There, positivity has a reason that does not use zeros or primes, and that reason is the smallest known instance of S2.
- **Illet.** S2 asks for a reason at all places at once. The one-place case is the place to see what a reason looks like.
- **Breaking point.** A reason at ∞ alone cannot extend by itself: S4 says each prime matters, and KS-56 says ∞ gives what the primes take away. The one-place reason may say nothing about the mechanism for all places.
- **Cheapest refutation.** On the instrument of KS-55, λ_min for L < log 2 is positive and bounded away from zero, and falls to zero as L passes log 2. If it is already zero below log 2 the claim is wrong.
- **Prior art.** I recall that positivity for small support is known (Yoshida, and Connes–Consani for the archimedean place through Sonin's space). Not searched; titles and years not given because I cannot vouch for them.
- **Tier.** [S]: prior art not searched.

### Ş2 [S]: the free directions of KS-64 as a candidate for T

- **Claim.** The map g ↦ (ĝ(γ))_γ is the T of S2.
- **Tier.** Discarded, see below; listed because it is the first thing the count of KS-64 suggests.

### Ş3 [S], against: nothing may satisfy the specification

- **Claim.** The clauses may be jointly satisfiable only by the tautology "the zeros of ζ are on the line". Then there is no structure to find, and the specification describes a wish.
- **Illet.** G3, extended.
- **Test.** None.
- **Tier.** [S].

## Discards

- **Ş2, the map g ↦ (ĝ(γ)).** It makes the form a sum of squares only if the γ are real, which is the statement to be proved. Circular.
- **Scoring candidates by how many clauses they pass.** The clauses are not independent and S2 outweighs the rest; a count would be numerology.
- **Reading the constant of KS-64 (about 3.5 decades per direction) as a clue to the structure.** It has no derivation and changes from 4.3 to 3.5 across the three windows. [NK].
- **A drawing of the wanted surface.** Discarded in the shadows file for the same reason: nothing shows the structure is a surface.

## Symmetry

Ş3 cuts against the whole file. The table of failed candidates is also a negative statement: every candidate this project has built fails a clause, and none was close on S2.

## Pair pass

| Pair | Relation |
|---|---|
| Ş1–Ş3 | independent |
| Ş1–G1 (shadows file) | depends_on: Ş1 is a first step towards lighting the clause G1 calls unlit |
| Ş3–G3 (shadows file) | shared_illet |

Two live seeds, one independent bet (Ş1). None is [H-aday]: Ş1 needs a prior-art search before anything is preregistered from it.

## How to use it

- A new candidate is put against S3, S4, S6 and S7 first; those are the cheap ones and have removed every candidate so far.
- S8 is used to recognise a candidate that reaches the window: its restriction must show the counts above.
- S2 is not tested by any of this. Ş1 is the only seed here that points at it.

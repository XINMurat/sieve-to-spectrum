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

## Addendum (2026-12-13, later): prior art for Ş1, and a generation of candidates

### Prior art (searched 2026-12-13; from abstracts and search summaries, papers not read)

- H. Yoshida, *On Hermitian forms attached to zeta functions*, Adv. Stud. Pure Math. 21 (1992), 281–325. Reported by a later paper (Suzuki, arXiv:2206.03682) to show, with no hypothesis, that the form is positive definite on functions supported in a small interval. A second secondary source (arXiv:2608.24827) gives the range as support length up to log 2; I did not confirm the constant in the original, and conventions for the length differ.
- A. Connes, C. Consani, *Weil positivity and trace formula, the archimedean place*, arXiv:2006.13771 (2020). Positivity for the single archimedean place, with a reason: the scaling action on Sonin's space, the difference to the Weil distribution expressed through prolate spheroidal functions.
- A. Connes, C. Consani, H. Moscovici, *Zeta zeros and prolate wave operators*, arXiv:2310.18423 (2023). A semi-local analogue (finitely many places); stability of the semi-local Sonin space as places are added.
- A. Connes, W. D. van Suijlekom, *Quadratic forms, real zeros and echoes of the spectral action*, arXiv:2511.23257 (2025). If the lowest eigenvalue of such a form is simple and isolated with an even eigenfunction, all zeros of the eigenfunction's Fourier transform are real.
- arXiv:2608.24827, *Weil positivity in compact windows: a finite reduction, certified two-sided bounds, and a Landau–Widom decay law* (2026); author not retrieved. From its related-work section: it studies the smallest value of the form over a window, certifies it, and gives its law in the window length through the Landau–Widom constant of prolate theory.
- Connes–Consani, the arithmetic site and its square (arXiv:1502.05580 and later). As summarised: a Riemann–Roch formula on the square is the open step, and the lemma behind positivity is reported to hold only up to an infinitesimal.

**What this does to Ş1.** Its claim is a theorem, with a reason attached (Sonin's space). Ş1 is no longer a seed of ours; it is a reproduction to run, and the reason it would exhibit is Connes and Consani's.

**What this does to KS-64 and G2.** The decay of the smallest eigenvalue with the window is studied in arXiv:2608.24827 with a prolate (Landau–Widom) law. That is the mechanism the breaking point of G2 named as the likely true one. The 3.5 decades per direction of KS-64 should be compared with that law before anything more is said about it; I have not read the paper and do not know whether its window and normalisation match ours.

**What this does to the exact count of sign changes in KS-57 and KS-64.** That the transform of the minimal eigenvector has only real zeros is the theorem of Connes and van Suijlekom, under its hypotheses. Our "exactly 13" is an instance, not a finding.

### How many candidates can there be

No finite number. The specification is a list of necessary conditions, and a necessary condition can be met in many ways. What is small is the number that these instruments can test: they measure finite windows of the form and zeros of explicit series, so they test S1, S3, S4, S7 and S8 and never S2. Below, seven were weighed and four kept.

### Candidates (operators O1 to O7 of the Kıyas method; all [S] unless marked)

**A1, the window without primes (O4, limit).** Formerly Ş1.
- Claim: below the first prime the form is positive for a known reason.
- Illet: the smallest case in which S2 has an answer.
- Breaking point: S4. The reason at one place does not see the primes.
- Cheapest test: on the KS-55 instrument, λ_min for windows below log 2, and how it falls as the window passes log 2, log 3, log 4.
- Prior art: Yoshida 1992; Connes–Consani 2020. A reproduction.
- Tier: [H-aday] as a reproduction; arbiter: runtime.

**A2, the minimal eigenvectors as approximants (O7, substrate swap).**
- Claim: S2 can be traded for a statement about convergence. For each finite window the transform of the minimal eigenvector has only real zeros, by a theorem; if these transforms converge to ξ on the line, the zeros of ξ are real.
- Illet: positivity is needed only to make zeros real, and a finite window makes them real for another reason.
- Breaking point: convergence is the whole difficulty; the theorem needs the lowest eigenvalue simple and isolated, and KS-64 shows it sinking to 10⁻⁷⁰ beside a neighbour at 10⁻⁶⁴.
- Cheapest test: the ratio of the two lowest eigenvalues along a ladder of windows (KS-57, KS-64 give 3·10⁶, 10⁶, 4·10⁶ at log 14, log 6, log 30: computed from the stored lists). A ratio that tends to 1 would break the hypothesis.
- Prior art: this is the strategy of Connes–Consani–Moscovici (arXiv:2511.22755) and Connes–van Suijlekom, as far as their abstracts say. Not ours.
- Tier: [S]. The strongest candidate on the list, and the one least ours.

**A3, most zeros stay (O2, inversion; against the reading).**
- Claim: removing the Euler product does not scatter the zeros; it lets a minority leave. For a sum of two Euler products with one functional equation, the share of zeros on the line grows towards 1 with height.
- Illet: KS-60 found 72% on the line and its prediction of 80% failed in the wrong direction for the reading "the product is what holds them".
- Breaking point: the share was 72% with no trend up to height 200.
- Cheapest test: the share on the line in windows at heights 200 to 400 and 400 to 600, on the KS-60 instrument.
- Prior art: I recall a theorem of Bombieri and Hejhal that such combinations have almost all zeros on the line under hypotheses. Not searched; no reference given.
- Tier: [S]: prior art not searched. It cuts against sentence S3 as the pages now put it.

**A4, the semi-local ladder (O5, scale transfer).**
- Claim: with the primes up to P and ∞, there is a subspace of each window on which the truncated form is positive, and its codimension is counted by the prime powers left out.
- Illet: KS-55 showed that leaving a prime out makes the form negative; the semi-local theory says positivity survives on a smaller space.
- Breaking point: the semi-local space is defined through Sonin's space, not through windows, and the two may not correspond.
- Cheapest test: the number of negative eigenvalues of the form with primes up to P, against the number of prime powers between P and e^L.
- Prior art: Connes–Consani–Moscovici 2023. Scope caveat: finite windows only.
- Tier: [S].

### Discards

- **The twin with a known answer: the form for an elliptic curve over a finite field.** It was weighed and refused earlier (`kiyas-2026-12-13-pozitiflik.md`): the point counts come from the Frobenius eigenvalue itself, so the check is circular. [GB].
- **A Frobenius from Fermat quotients.** KS-34 and KS-35 found the quotients independent across primes; there is no single function behind them. [GB].
- **The map g ↦ (ĝ(γ)).** Circular (already above).

### Symmetry

A3 cuts against the reading of KS-60 to KS-62. A2 says the clause this file calls untouched may not be the one to aim at.

### Pair pass

| Pair | Relation |
|---|---|
| A1–A4 | depends_on: A4 is A1 with primes added one at a time |
| A1–A2 | independent |
| A1–A3 | independent |
| A2–A3 | independent |
| A2–A4 | shared_illet: both replace global positivity by a finite or semi-local statement |
| A3–A4 | independent |

Four candidates, three independent bets (A1 with A4; A2; A3). One [H-aday], and it is a reproduction.

## Addendum 2 (2026-12-13, later): the five sources, now read in part

The user supplied the five papers. Read: abstracts and introductions of all five, Theorem 1 of Yoshida, Theorem 1.2 of Connes–van Suijlekom, Table 3 and Conjecture 12.1 of Zhu. Proofs not read.

- **Yoshida 1992** confirms positive definiteness for a ≤ log 2 / 2 (his Theorem 1), which in this repository's convention is a window shorter than log 2.
- **Connes–Consani 2020** call what they give "a potential conceptual reason" for positivity, for the single archimedean place. The wording "the reason is known" in this file was too strong and is corrected on the pages.
- **The author of arXiv:2608.24827 is Xuefeng Zhu.** His abstract says the positivity route cannot reach RH unassisted, because the frequency a certificate must resolve grows doubly exponentially in the window. If that is right, S2 cannot be approached by widening windows on any instrument of this kind, and A1 and A4 are bounded in what they can show.
- **A2 has a hypothesis that Zhu certifies at one window:** that the ground state is simple and even (at support 1.6). His text says the second step, convergence of the approximate zeros, is untouched.
- **S8 must be reworded.** Compared with Zhu's Table 3, the count "zeros in the band plus one" and the sizes of the small eigenvalues are properties of the band limit of our instrument (see the note in `ks64-results/README.md`). S8 is a fingerprint of this instrument, not of the structure. It stays in the list only as a calibration.

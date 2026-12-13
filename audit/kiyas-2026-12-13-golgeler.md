# Kıyas distillation: describing the object by its shadows (2026-12-13)

## Problem in one sentence

KS-28 to KS-59 never touch the object that Section 7 of the paper calls the missing dimension; each run lights it from outside and records a trace. Put together, what do the traces say the object must be, and which of its properties did no light reach?

This file is a distillation, not a generation: it sorts results already in the repository. Nothing in it was computed for it. Every reading is [S].

## Where the metaphor is exact

- KS-59 measured F_a(τ) = Re ξ(½ + a + iτ). If the zeros are on the critical line, the Hadamard product gives the derivative of the phase of ξ(½ + a + iτ) as Σ_γ a / (a² + (τ − γ)²) plus a smooth term. That is the set of zeros convolved with a Poisson kernel of width a. Looking from a distance a is a blur of width a. This is a derivation, not a citation.
- The Euler product converges only for Re s > 1, that is at distance a ≥ ½. Every prime-side instrument of this project looks from at least that far.
- Two consequences, both already measured:
  - **The information is not lost, it is exponentially small.** KS-57 reads the first zero to 4·10⁻⁴³ from six primes, through an eigenvalue of 3.6·10⁻⁴⁷. Each further zero costs about three orders of magnitude (post-hoc there).
  - **Positivity is where the shadow is least sensitive.** A zero moved off the line by 10⁻³ changes the smallest eigenvalue by 4·10⁻⁴ at L = log 10⁶ (KS-55). "On the line" and "almost on the line" differ by δ².

## The table of shadows

| Where the light was held | The shadow | What it fixes about the object |
|---|---|---|
| The log axis (KS-28, KS-43) | Zeros in the spectrum of ψ; a zero subspace that stays fixed from 10⁵ to 10⁸ | It carries a flow. The primes are closed orbits of length log p, and the zeros are frequencies of the flow. |
| The places (KS-38, KS-45 to KS-50) | ∞ falls among the small primes in a proximity statistic | It is seen from every prime and from ∞ in the same way. |
| The shares of the form (KS-56) | ∞ supplies, the primes take away, the pole closes the balance | It has three layers: a smooth density, the orbits, and two one-dimensional pieces (the two terms of the pole). |
| The group (KS-51, KS-52) | ax + b does not expand; with the inversion it does | Its symmetry is more than the two operations. The line closes into ℙ¹. |
| The modular surface (KS-53, KS-54) | Zeros of ζ as resonances on Re s = ¼; cusp forms on Re s = ½ | It is not inside that surface. The surface sees it through its open end, as scattering. |
| The cut-off cusp (KS-58, KS-59) | At y = 1 a blurred shadow from distance ½ | Closing the surface does not capture it. It only looks at it from a fixed distance. |
| The holes (KS-40, KS-41) | Counted; nothing acts on them | Something to count is not enough. An operator has to act. |
| The minimal eigenvector (KS-57) | 13 zeros from the primes up to 13 | It is rigid: a few primes and ∞ fix its low frequencies. |

**In one sentence.** A space with a flow whose closed orbits are the primes; with three layers, two one-dimensional ends and a middle layer that carries the zeros; that counts ∞ on the same footing as the primes; and with an inner product on the middle layer that forces the frequencies of the flow to be real.

## Prior art (searched 2026-12-13; from abstracts and search summaries only, papers not read)

- C. Deninger, *Some analogies between number theory and dynamical systems on foliated spaces*, Doc. Math. Extra Vol. ICM I (1998), 163–186. The abstract describes a cohomology theory related to zeta functions and compares it with the leafwise cohomology of foliated dynamical systems.
- C. Deninger, *Number theory and dynamical systems on foliated spaces*, arXiv:math/0204110 (Jber. DMV 103, 2001). Compares the explicit formulas of analytic number theory with dynamical Lefschetz trace formulas.
- A. Connes, *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*, arXiv:math/9811068. Critical zeros as an absorption spectrum; the explicit formulas as a trace formula on the space of adele classes. The journal reference (Selecta Math. 1999) is from memory.
- A. Connes, C. Consani, M. Marcolli, *The Weil proof and the geometry of the adèles class space*, arXiv:math/0703392. The Riemann hypothesis as the positivity of a trace pairing.
- **What this means for the table.** The first, third and last clauses of the one-sentence description are the stated content of these programmes: a flow with a trace formula, a cohomology in which the zeros sit, a positivity that would give RH. The description is theirs. The sentence "the primes are the closed orbits, of length log p" is how I remember Deninger's dictionary; the search did not confirm it.
- **What the repository adds** is a measured number next to each row, and the rows on the group, the modular surface and the cut-off cusp, which are this project's own detours.
- Not searched: whether the Poisson reading of KS-59 and the "deblurring" reading of KS-57 appear in the literature in this form.

## Seeds

### G1 [S]: the shadows fix the outline and not the inner product

- **Claim.** Seven of the eight rows fix the first three clauses of the description (flow, layers, places). No row bears on the fourth, the inner product.
- **Illet.** Every instrument reads either positions of zeros or a sign that is forced once the positions are on the line. In the function-field case the fourth clause comes from intersection numbers on C × C (the Hodge index theorem), and no measurement here stands in for an intersection number.
- **Breaking point.** KS-55 does measure the sign of the Weil form. But by W4 that sign is the same for any system of zeros on the line, so it lights the consequence of the inner product and not its source.
- **Cheapest refutation.** Exhibit one run in the repository whose outcome would differ between "zeros on the line because of a pairing" and "zeros on the line, no pairing". None is known to me.
- **Tier.** [S]. No test.

### G2 [S]: reading zeros from primes is a deblurring problem with an exponential price

- **Claim.** The accuracy with which the k-th zero can be read from the primes up to e^L falls geometrically in k, at a rate set by L, and the smallest eigenvalue of the form falls with it.
- **Illet.** The primes look from distance ≥ ½; inverting a Poisson blur amplifies noise exponentially in frequency.
- **Breaking point.** The geometric ladder in KS-57 (about 10³ per zero, 10⁵ per eigenvalue) was seen after the run. The cited authors explain small eigenvalues by prolate functions, which is a different mechanism from the Poisson one and may be the true one.
- **Cheapest refutation.** A second configuration (for example L = log 30) with the ladder predicted in advance from the first.
- **Prior art.** Connes–Consani–Moscovici (arXiv:2511.22755) for the phenomenon. Not searched for the rate.
- **Tier.** [S]: the rate was not derived, so there is no number to preregister yet.

### G3 [S], against the reading: there may be no object

- **Claim.** Every shadow in the table would be the same for any function with an Euler product, a functional equation and zeros on a line. The table does not show that an object exists; it says what it would look like if it did.
- **Illet.** W4, extended from the form to the whole table. Each row uses only the explicit formula, the product formula over the places, or known theorems about SL₂(ℤ).
- **Test.** None. It limits what G1 and the one-sentence description can mean.
- **Tier.** [S].

## Discards

- **Reading the distance ½ as a dimension or a weight.** Over a finite field the Frobenius eigenvalues have absolute value q^{1/2} because H¹ has weight 1, and it is tempting to read "the primes look from distance ½" as that weight. This is the definition of the critical line said twice. [NK]; discarded, after e, π, −½ and the exponent 3.
- **Tomography in the literal sense.** A body is recovered from projections in many independent directions. The rows of the table are not independent directions: most of them are the explicit formula seen through different instruments. No reconstruction is claimed.
- **Plato's cave as an argument.** The image is kept as an image for the explainer. It carries no inference.
- **A figure of the "object".** Any drawing would show a surface, and nothing here shows that the object is one.

## Symmetry

G3 cuts against the reading. G1 is itself a negative statement about the project: by its own instruments it has not reached the property it set out to find.

## Pair pass

| Pair | Relation |
|---|---|
| G1–G2 | independent (what is unlit; how dim the lit part is) |
| G1–G3 | shared_illet (both rest on W4) |
| G2–G3 | independent |

3 seeds, 2 independent bets, none [H-aday]. Nothing is preregistered from this file.

## Addendum (2026-12-13, later the same day): three kinds of light

**The question.** An everyday shadow is cast by visible light and shows only the outer boundary of a body. An X-ray or an MR scan casts a different kind of shadow, one that carries the inner structure. Which of the project's shadows are of which kind?

This is a sort of the rows above by the kind of light. Nothing was computed for it and no seed is added. Every reading is [S].

| Kind of light | What it gives | Rows | Why (illet) | Where it stops |
|---|---|---|---|---|
| Visible light: a silhouette | The outer boundary only | The sign of the form (KS-55); the shares (KS-56); the counts of primes and of zeros | The outcome is the same for every system of zeros on the line (W4). It says where the object lies, not what it is made of. | KS-55 also responds to a zero moved off the line, but only at order δ². A silhouette that moves a little when the inside moves. |
| X-ray: projections through the inside | Points of the interior, from many directions | The minimal eigenvector (KS-57) | The explicit formula sends one test function through and returns a sum over the zeros. Each test function is one direction; the form holds all of them; KS-57 recovers 13 individual zeros and uses none. | See the note on the earlier discard, below. The directions are limited: the primes look from distance ≥ ½, and the price of inverting that is the 120 digits of KS-57 and the four false zeros of its double-precision arm (artefacts, in this reading). |
| MR: resonance | The frequencies at which the body rings when it is excited | The log axis (KS-28, KS-43); the modular surface (KS-53, KS-54) | Here the reading is close to literal. ψ(x) − x taken as a signal in log x has its spectral peaks at the zeros. On the modular surface a wave sent into the cusp returns with the zeros of ζ as scattering resonances on Re s = ¼. | A resonance experiment gives the frequencies. It does not say why they are real. |

**Note on the earlier discard.** "Tomography in the literal sense" is discarded above, and that stands: the rows of the table are not independent directions. The X-ray reading here is narrower. The directions are the test functions inside one instrument, the explicit formula, and the reconstruction is the one KS-57 actually carried out. No reconstruction of the object from the rows is claimed.

**Where the whole analogy breaks.** Two places.

- **The image is already complete in principle.** X-ray and MR both end in an image: what is where. The primes determine the zeros exactly, since the explicit formula loses nothing. So what is missing is not a sharper image. An X-ray shows where the bone is and not why it is there; seeing every zero on the line is not a proof. What is sought is the structure that forces the positivity, which is G1 again: the medical counterpart is anatomy, not imaging. In the function-field case the body has been opened (a curve, the surface C × C, intersection numbers); this is stated from memory, as in G1.
- **The light is not independent of the body.** In real imaging the ray exists apart from the object. Here the primes and the zeros are two writings of the same thing. This is G3 from another side: the sort above does not show that an object exists.

**Prior art.** Not searched for this three-way sort. The zeros as a spectrum is the language of the Connes entry above (an absorption spectrum). Zeros as scattering resonances of the modular surface is classical; no reference was checked for this addendum. The use of "artefact" for the false zeros of KS-57 is mine.

**Effect on the seeds.** None. G1, G2 and G3 keep their tiers, and the pair pass is unchanged: 3 seeds, 2 independent bets, none [H-aday].

## Addendum 2 (2026-12-13): irreducibles as a separate light

**The question.** The second break above says the light is not independent of the body: primes and zeros are two writings of one function. Irreducible numbers are a different set from the primes in general (every prime is irreducible, not conversely). Can they supply the separation?

Everything below is from memory or derived here. Nothing was searched and nothing was computed.

**In ℤ: no.** There irreducible and prime coincide (Euclid's lemma), so there is no second set.

**Where they differ.** In ℤ[√−5], 6 = 2·3 = (1 + √−5)(1 − √−5), and 2 is irreducible but not prime. The gap is measured by the class group, here of order 2. Three remarks:

- Irreducible elements are built from prime ideals (a shortest product of prime ideals whose classes sum to zero). They stand in front of the primes, not behind them.
- The zeta function of the ring is an Euler product over prime ideals, not over irreducibles.
- Historically the gap was closed by putting new objects behind the numbers (ideals). That is the same move the project is looking for, and in ℤ there is no gap to prompt it.

### G4 [S]: where irreducible ≠ prime, the element-level table loses its Euler product, and its zeros leave the line

- **Claim.** Build the multiplication table of ℤ[√−5] on elements, not ideals. A fiber {(a, b) : ab = n} is a factorization of a principal ideal into two principal ideals, so the table's counting function is the square of Z_P(s) = Σ N(a)^{−s} over nonzero elements up to sign, that is ½ Σ' (x² + 5y²)^{−s}. With ψ the non-trivial character of the class group, Z_P = ½(ζ_K + L(s, ψ)). This is a sum of two Euler products and is not one itself. It still has a functional equation. The claim: Z_P has zeros off the critical line, while ζ_K and L(s, ψ) separately are not known to.
- **Illet.** An Euler product is what unique factorization looks like in a Dirichlet series. Unique factorization fails for elements exactly when irreducible ≠ prime, and a sum of two L-functions with the same functional equation is the standard way to get zeros off the line.
- **Why it matters here.** It is a body with the same silhouette (pole, functional equation, density of zeros) and a broken interior, obtained from a multiplication table and not planted by hand. It bears on G3: among functions with a functional equation, the Euler product is what the shadows need.
- **Breaking point.** Without an Euler product there is no prime side, so the instrument of KS-55 cannot be pointed at Z_P as it stands. And this does not separate light from body in ℤ, which was the question: it shows what the failure of the separation costs elsewhere.
- **Cheapest refutation.** Compute Z_P from its two L-functions (ζ_K = ζ·L(χ₋₂₀); I recall L(s, ψ) = L(χ₋₄)·L(χ₅) by genus theory, not checked) and look for a zero with real part ≠ ½ at small height. If none is found up to a height fixed in advance, the claim fails at that height.
- **Prior art.** Not searched. I recall a theorem of Davenport and Heilbronn (1936) that Epstein zeta functions of forms with class number greater than one have zeros with Re s > 1; if that is right, the claim is theirs and a run would be a reproduction, as KS-57 was. Unverified, including the date.
- **Sweep.** AD1 (notation): the factor ½ and the choice of units do not move zeros. AD5: scope is one ring with class number 2.
- **Tier.** [S]: prior art not searched, no threshold.

**A correction to what was said in conversation.** The first expectation was that the fibers of this table would simply be organised by prime ideals. The derivation above says otherwise: at the level of elements a second L-function enters, and that is where the gap between irreducibles and primes shows.

### Discard

- **Irreducibles of ℤ as an independent light.** They are the primes. Nothing to test.

### Pair pass, replacing the one above

| Pair | Relation |
|---|---|
| G1–G2 | independent |
| G1–G3 | shared_illet (W4) |
| G1–G4 | independent |
| G2–G3 | independent |
| G2–G4 | independent |
| G3–G4 | shared_illet (the instruments see what the Euler product sees) |

4 seeds, 2 independent bets, none [H-aday]. Nothing is preregistered from this file.

## Addendum 3 (2026-12-13): G4 after KS-60, KS-61 and KS-62

- **Prior art, now searched.** The claim of G4 is known: Potter and Titchmarsh (1935) for the form x² + 5y², Davenport and Heilbronn (1936) in general (from later papers that cite them; the originals were not read). G4 was run as a reproduction.
- **KS-60.** Held: 70 of the 253 zeros of the element-level series below height 200 are off the line, and all zeros of its two Euler-product halves are on it.
- **The sentence of G4 was too strong, and KS-61 shows it.** "Where irreducible ≠ prime the zeros leave the line" is false as written: ℤ[√−3], ℤ[√−4] and ℤ[√−7] do not factor uniquely and keep every zero on the line (to height 40). The dividing line is whether the form is alone in its class, that is whether the series is still an Euler product up to a finite factor at one prime.
- **The question that started this (reals to integers) has two measured answers.** Changing the shape of the lattice (KS-61): zeros leave in pairs between the arithmetic values and return at 1, 2, 3, 4, 7. Sliding the start of the progression (KS-62): every zero leaves at once and linearly, and a = 1 is an isolated point reached with non-zero speed.
- **Tier.** G4 is no longer a seed of this file: it has been run. Its corrected statement and the numbers are in `ks60-results`, `ks61-results` and `ks62-results`.

Sources: https://www.maths.tcd.ie/EMIS/journals/DMJDMV/xvol-icm/00/Deninger.MAN.html · https://arxiv.org/abs/math/0204110 · https://arxiv.org/abs/math/9811068 · https://arxiv.org/abs/math/0703392

## Addendum 4 (2026-12-13): G2 after KS-64 and a prior-art search; the open point of KS-61 after KS-63

**G2.** KS-64 ran the test the seed named, at L = log 6 and L = log 30.

- Held: the number of large eigenvalues is 14 at all three windows; λ_min was predicted within its band (10⁻²² and 10⁻⁷⁰); the error on γ₁ stays 3.5 to 4.5 decades above λ_min; the slope of the ladder grows with L (1.37, 2.33, 3.20 decades per zero).
- Refuted: the ladder is not geometric at log 6 (R² = 0.965 against 0.97), and with the primes 2, 3, 5 alone the last two of thirteen zeros are off by more than 10⁻³.
- The illet of the seed (a Poisson blur inverted) was not what predicted the numbers; a count of free directions was.
- Prior art, searched after the run and recorded in `kiyas-2026-12-13-sartname.md`: the decay of the smallest value of the form with the window is studied in arXiv:2608.24827 through the Landau–Widom constant of prolate theory, and the reality of the zeros of the minimal eigenvector's transform is a theorem of Connes and van Suijlekom (arXiv:2511.23257). Neither paper was read.
- **Status.** G2 is closed as a seed. Its observation stands at three windows. Its mechanism is most likely the prolate one that its own breaking point named, and belongs to the cited authors. Nothing is promoted.

**The open point of KS-61.** KS-63 looked 0.001 to 0.1 on each side of c = 1, 2, 3, 4, 7. On seven of nine sides the quiet set is an interval in the window, of half-width between 0.001 and 0.03. Above 3 and above 4 a pair is already off the line at 0.001. Two of five predictions failed. The sentence in the paper that the run "does not settle whether the quiet set is a point or a short interval" can now be replaced by these numbers.

**Pair pass.** G1 and G3 remain, with shared illet; one independent bet, [S]. G2 and G4 are closed.

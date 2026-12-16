# Contents and Reading Map

*sieve-to-spectrum — a map of what a multiplication table can say about the
primes, from the sieve of Eratosthenes to the Langlands program.*

> 🌐 **Language / Dil:** **English** · [Türkçe](../tr/00-icindekiler.md)

---

## What this repository is

Starting from a single elementary object — the multiplication table of the set
A = {1..N} — and verifying every step in code, this is the record of a project
that re-derives the three-century main line of number theory. Five hypotheses
were refuted and kept; a dozen-odd classical results were rediscovered; and a
single criterion held everything together: **are you reading the sum, or the
fiber?**

There is no claim of a new theorem here — and that absence is the work's
greatest strength. The value lies in how deep a multiplication table reaches,
and in how an honest investigation advances through its own refutations.

---

## Where to start

Your reading path depends on your interest:

**If you want to follow the mathematics end to end:**
`01` → `02` → `08` → `09`. Start with the main article, then read the fiber
ladder and its extensions. This is the full arc from the multiplication table
to Langlands.

**If you care about the methodology (how the work was done):**
`03` (Kıyas ideation) → `04`–`07` (four experiments) →
`audit/en/mizan-audit.md`. This path shows the preregister-first discipline,
the refutations, and the confound controls.

**If you just want to see the single most striking result:**
§7 of `01` — a sum derived from a multiplication table reproducing the first
six Riemann zeta zeros to within a deviation < 0.05. The code:
`code/s07_zeta_sifir_spektrum.py`.

---

## The writings

### Main line

**`01-from-multiplication-table-to-riemann-zeros.md`** — The main article, 9
sections. Multiplication table → Sundaram sieve → Dirichlet divisor problem →
Möbius inversion → zeta zeros → Weil → Connes. Contains two refutation sections
(§3: the "2" is not Goldbach but transpose; §5: a single difference is not
enough). The criterion: sum, or fiber.

**`02-the-fiber-ladder.md`** — The four faces of primality. The product fiber
(individual, d(n)), the phase fiber (positional), the torus (relational, GUE),
the zero set (spectral). Each rung reads a different property of primality.

### The ladder series (rungs of abstraction)

**`08-extending-the-ladder.md`** — The generating rule of the fiber ladder:
"what generates this object?" The fifth rung (operator, Hilbert–Pólya) and the
sixth (family, Katz–Sarnak) are derived by this categorification rule.

**`09-seventh-rung-langlands.md`** — The seventh rung: the framework that
generates the families — motives and the Langlands program. The ladder closes
its loop with §8 (Weil, function fields). The full sequence of rungs:
product → phase → torus → zero → operator → family → Langlands.

**`11-alpoge-proof-and-the-ladder.md`** — A map of Alpöge's November 2026 Lean
proof claim (RH and Dirichlet GRH) onto the ladder. The proof sits on rung 7;
rungs 1–3, 5, 6 are absent from its path; false friends such as "θ" and
"Weil". A preregistered test for the "gap" sentence of 09. The proof's
correctness is not assessed.

**`12-post-lean-kiyas-seeds.md`** — Four seeds (KS-05–08) turned from the Lean
reading into small, preregistered checks. The seed record stays [S]; results
are in 13–16. Addenda: KS-09–11 and, after the abc announcement, KS-13.

### Methodology and experiments

**`03-kiyas-ideation-report.md`** — A new-idea scan by the Kıyas method. Four
seeds, each with cause + breaking point + cheapest refutation + prior art.

**`04-experiment-seed4-goldbach-spectrum.md`** — The Goldbach fiber (i+j)
spectrum. Preregistered: carries no zeta. Result: confirmed (peak/floor 1.89 vs
the product fiber's 11.09).

**`05-experiment-seed3-dirichlet-characters.md`** — Do the (a,d) generalization
and the Möbius structure carry over to Dirichlet characters? Result: yes (7/7
classes, including non-cyclic groups). The one positive experiment — evidence of
internal consistency.

**`06-experiment-seed2-farey-orthogonal-fiber.md`** — Does the orthogonal fiber
/ Farey see the primes? Result: no (gcd structure, not primality). Isolating a
confound (the q-distribution) with a control run.

**`07-experiment-seed1-erdos-kac-gue.md`** — Is there a bridge between Erdős–Kac
and GUE? Result: no (different probability classes). Eliminating the
integer-lattice artifact.

**`13-experiment-seed5-ramp-mellin.md`** — KS-05. The finite Λχ ramp sum and
its Mellin transform agree (10 cases, max difference 1.6×10⁻⁴²); corrupted
controls are caught; truncation error is a separate result.

**`14-experiment-seed6-frequency-growth.md`** — KS-06. An FFT peak recovers the
frequency of a synthetic signal but not its growth exponent; a separate
envelope measure does (48/48 cases).

**`15-experiment-seed7-positivity-cancellation.md`** — KS-07. Signed weights can
erase a contribution; positive weights alone do not prevent cancellation of
opposite residues (14/14 exact checks).

**`16-experiment-seed8-window-blindness.md`** — KS-08. Equality on every good
window does not fix behaviour between windows (18/18 exact checks). Closes the
series with a four-experiment summary.

**`17-experiment-seed9-chebyshev-principle.md`** — KS-09. When divisibility meets size, the prime sum is bounded above (5/5, exact integers).

**`18-experiment-seed10-stepanov-ingredients.md`** — KS-10. The four ingredients of Stepanov's method over 𝔽_p (4/4); the method itself open.

**`19-experiment-seed11-gain-cost.md`** — KS-11. Linear gain, quadratic cost: the exponent ½ (4/4, cartoon model).

**`20-experiment-seed12-auxiliary-primes.md`** — KS-12. The original's prime pairs come down to Seed 3's four characters; the shortened proof's splitting claim checked for 256 primes (5/5).

**`21-experiment-seed13-abc-quality.md`** — KS-13. The multiplication-table sieve reads abc quality up to c ≤ 10⁴; controls passed, the preregistered claim P1 was refuted (19/22 = 86.4 % < 90 %).

**`22-experiment-seed14-two-faces-of-the-shadow.md`** — KS-14a/b. The radical sum's error term shows peaks at γ/2 (the KS-14a control failed; confirmed in KS-14c with a proper control and new data up to 10⁸); Mason–Stothers over 𝔽_p[t] holds without exception in 2.6 million triples.

**`23-experiment-seed15-table-derivative.md`** — KS-15. The table's Leibniz derivative captures the powerful parts of a and b but misses c's (median κ = 0); the gap is exactly the additivity defect a·Δ. κ_F = 1 in 𝔽₂[t].

**`24-experiment-seed16-moire-bands.md`** — KS-16. The moiré bands of the r → 1 limit are addition fibers; they carry no information about prime pairs beyond r(s) and Hardy–Littlewood (the same negative result as Seed 4).

**[Paper: Two Fibers of the Multiplication Table](../../paper/en/two-fibers.md)** — Collects the repository's results into one expository article (Turkish reading version: [`paper/tr/iki-lif.md`](../../paper/tr/iki-lif.md)).

**[Note: Primality as a gap in a table of products](../../paper/en/gap-definition.md)** — Collects KS-79, 80, 94 and 95: the gap definition on integers, congruence monoids and real multiplicative systems, exact and with a tolerance; what is known and what was not found (Turkish: [`paper/tr/bosluk-tanimi.md`](../../paper/tr/bosluk-tanimi.md)). Its companion, [statements and proofs](../../paper/en/gap-definition-proofs.md), says what of this can be proved and where proof stops; not checked by a mathematician (Turkish: [`paper/tr/bosluk-tanimi-kanitlar.md`](../../paper/tr/bosluk-tanimi-kanitlar.md)).

**`25-method-case-study.md`** — Draft. The methodological contribution: preregistration in exploratory mathematics, six incidents on the record (a refuted claim, a failed control, a gate error, a hash problem, claims the literature corrected).

---

## Summary of experiment results

| seed | question | result |
|---|---|---|
| 3 | (a,d) → Dirichlet characters | **positive** — internal consistency |
| 4 | does the Goldbach fiber carry zeta | negative — not the additive fiber |
| 2 | does Farey see the primes | negative — gcd only |
| 1 | Erdős–Kac ↔ GUE bridge | negative — different class |
| KS-05 | finite ramp sum ↔ Mellin transform | passed — finite numerical consistency |
| KS-06 | frequency vs growth on synthetic signals | passed — synthetic only |
| KS-07 | positivity and cancellation | passed — exact symbolic |
| KS-08 | good windows vs global bound | passed — exact, synthetic |
| KS-09 | Chebyshev's principle: divisibility ↔ size | passed — exact integers |
| KS-10 | ingredients of Stepanov's method | ingredients passed — method open |
| KS-11 | gain/cost balance and ½ | passed — cartoon model |
| KS-12 | auxiliary primes and characters | passed — residue arithmetic only |

The three negatives together draw the boundary of the construction: **a map
that sees the primes must be multiplicative** (addition i+j and ratio i/j do not
see them), and the statistical rungs do not reduce to a single object. The one
positive confirms internal consistency.

KS-05–12 are teaching checks of classical mechanisms behind the Lean reading,
not tests of RH or of the Lean proof: each states what it cannot show.

---

## Code

Each script maps to a section (`sNN_` prefix) or to an experiment (`tohumN_`,
i.e. "seedN"). Required: `numpy`, `sympy`, `mpmath`, `scipy`. For the full list
and descriptions, see the main `README.md`.

Fastest start:
```bash
pip install numpy sympy mpmath scipy
python code/s07_zeta_sifir_spektrum.py    # reads the zeros (most striking)
python code/tohum4_goldbach_spektrum.py   # negative result, preregistered
```

---

## Audit

**`audit/en/mizan-audit.md`** — A claim audit by the Mizan method. 14 claims
with evidence tiers (Proven / Plausible Hypothesis / Speculative). Four
self-corrections appended — the correction of claims stated too strongly during
the process.

**`audit/ks05-…ks08-protocol-2026-11-29.md`** and **`audit/ks0N-results/`** — The
protocols of KS-05–08, written before each run, and the raw results with
SHA-256 of code and protocol.

---

## Honesty record

- 5 hypotheses refuted, none defended (§3, §5, and Seeds 1, 2, 4)
- 4 times the author's own too-strong claim was corrected (in the audit file)
- 2 confounds caught (Seed 1 integer-lattice, Seed 2 q-distribution)
- Every prior-art claim verified by web search; every "new" finding tied back to
  the literature
- Every experiment under a preregister-first, experiment-after discipline
  (against HARKing)

This repository shows the refuted hypotheses and the corrections as much as the
winning lines. Seeing what was tried and eliminated is part of the work's
credibility.

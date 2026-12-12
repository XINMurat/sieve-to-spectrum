# sieve-to-spectrum

> 🌐 **Language / Dil:** **English** · [Türkçe](README.tr.md)

## The paper

**[Two Fibers of the Multiplication Table: A Map of Classical Prime Number Theory](https://xinmurat.github.io/sieve-to-spectrum/paper/en/two-fibers.html)** · [reader's explainer](https://xinmurat.github.io/sieve-to-spectrum/paper/en/explainer.html) ([Markdown](paper/en/two-fibers.md) · [Turkish reading version](paper/tr/iki-lif.md)). The results of this repository, written up as one expository article: eight sections, six figures, every figure produced by a script in `paper/fig/`. Draft; no new theorem is claimed.

## From a Multiplication Table to Riemann's Zeros

*From the sieve of Eratosthenes to the zeta spectrum: a map of what a
multiplication table can say about the primes.*

The record of a project that, starting from a multiplication table, re-derives
by elementary steps the three-century main line of number theory — from
Eratosthenes to Connes. Every step is verified in code; the hypotheses refuted
along the way are kept.

**This is not a claim of discovery.** All of the results recounted are known;
the oldest is 1737 (Euler), the newest 2023 (Connes–Consani). The value is not
in the results but in the **road**: how a single object produces so many
different classical results, and how an honest investigation advances together
with its refutations.

## Bilingual structure

This repository is bilingual, in Turkish and English. All narrative texts exist
in both languages; the link at the top of each file switches to the other
language.

```
docs/tr/   Turkish articles       docs/en/   English translations
audit/tr/  Turkish audit          audit/en/  English translation
code/      verification scripts (language-independent; comments in Turkish)
```

- **English:** this file · [`docs/en/00-contents.md`](docs/en/00-contents.md) — **start here**
- **Türkçe:** [README.tr.md](README.tr.md) · [`docs/tr/00-icindekiler.md`](docs/tr/00-icindekiler.md) — **buradan başlayın**

## What is here

### `docs/en/` — Main texts (Turkish in `docs/tr/`)

| file | content |
|---|---|
| `00-contents.md` | Reading map and a summary of all writings. **Start here.** |
| `01-from-multiplication-table-to-riemann-zeros.md` | The main article, 9 sections. Multiplication table → Sundaram → Dirichlet → Möbius → zeta zeros → Weil → Connes. Contains two refutation sections. |
| `02-the-fiber-ladder.md` | Side article. The four faces of primality: individual (d(n)), positional (phase), relational (GUE), spectral (zeros). |
| `03-kiyas-ideation-report.md` | A new-idea scan by the Kıyas method. Four seeds, each with cause + breaking point + cheapest refutation + prior art. |
| `04-experiment-seed4-goldbach-spectrum.md` | The preregistration and result of Kıyas Seed 4. Preregistration held (the additive fiber carries no zeta). |
| `05-experiment-seed3-dirichlet-characters.md` | The preregistration and result of Kıyas Seed 3. The §2 (a,d) generalization + §6 Möbius structure carry over to Dirichlet characters; including non-cyclic groups. |
| `06-experiment-seed2-farey-orthogonal-fiber.md` | The preregistration and result of Kıyas Seed 2. The orthogonal fiber / Farey does not see the primes (gcd structure, not primality); isolating a confound with a control run. |
| `07-experiment-seed1-erdos-kac-gue.md` | The preregistration and result of Kıyas Seed 1. No structural bridge between Erdős–Kac and GUE (different probability classes); eliminating the integer-lattice artifact. |
| `08-extending-the-ladder.md` | The generating rule of the fiber ladder. The fifth rung (operator, Hilbert–Pólya) and the sixth (family, Katz–Sarnak) derived by a single categorification rule. |
| `09-seventh-rung-langlands.md` | The seventh rung: the unifying framework generating the families — motives and the Langlands program. The ladder's loop-closure with §8 (Weil). |
| `10-understanding-and-solution.md` | Closing. An understanding tool's contribution to open problems (direct/indirect/methodological) and the ladder's own prior art (Korzybski, Bret Victor, the L-function hierarchy). |
| `11-alpoge-proof-and-the-ladder.md` | A map of Alpöge's Lean proof claim onto the ladder: rung 7, false friends, a preregistered test for the gap sentence of 09. Not an assessment of correctness. |
| `12-post-lean-kiyas-seeds.md` | Four new Kıyas seeds (KS-05–08) drawn from the Lean reading: ramp/Mellin, frequency vs growth, positivity and cancellation, blindness outside good windows. The seed record stays [S]. Addenda: KS-09–11 and, after the abc announcement, KS-13. |
| `13-experiment-seed5-ramp-mellin.md` | KS-05: the finite Λχ ramp sum and its Mellin transform agree to 1.6×10⁻⁴² in 10 cases; corrupted controls are caught; the series truncation error is reported separately. |
| `14-experiment-seed6-frequency-growth.md` | KS-06: on synthetic signals an FFT peak recovers the frequency but not the growth exponent; a separate envelope measure does. 48/48 cases, 16/16 groups. |
| `15-experiment-seed7-positivity-cancellation.md` | KS-07: signed weights can erase a contribution; positive weights alone do not prevent cancellation when residues are opposite. 14/14 exact symbolic checks. |
| `16-experiment-seed8-window-blindness.md` | KS-08: two functions equal on every good window can grow differently between them; a window condition is not a global bound. 18/18 exact checks. Closes the KS-05–08 series. |
| `17-experiment-seed9-chebyshev-principle.md` | KS-09: primes in (n, 2n] divide C(2n, n) and C(2n, n) < 4^n; divisibility against size bounds the prime sum. 5/5. |
| `18-experiment-seed10-stepanov-ingredients.md` | KS-10: the four ingredients of Stepanov's method over 𝔽_p; Hasse bound on 173 curves. The method itself not run. |
| `19-experiment-seed11-gain-cost.md` | KS-11: linear gain against quadratic cost gives the exponent ½; cost m³ gives −1/3. A cartoon model. |
| `20-experiment-seed12-auxiliary-primes.md` | KS-12: the original's 43 prime pairs come down to Seed 3's four characters; the shortened proof's splitting claim held for 256 primes. |
| `21-experiment-seed13-abc-quality.md` | KS-13: the sieve reads abc quality up to c ≤ 10⁴; controls passed, preregistered P1 refuted (86.4 % < 90 %). |
| `22-experiment-seed14-two-faces-of-the-shadow.md` | KS-14a/b/c: the radical sum's spectrum peaks at γ/2 (controlled in KS-14c, up to 10⁸); Mason–Stothers over 𝔽_p[t] without exception. |
| `23-experiment-seed15-table-derivative.md` | KS-15: the table derivative misses Mason's step over ℤ at c's powerful part (median κ = 0); the gap is the additivity defect a·Δ. |
| `24-experiment-seed16-moire-bands.md` | KS-16: the r → 1 moiré bands are addition fibers; no information beyond r(s) (negative result). |
| `25-method-case-study.md` | Draft: preregistration in AI-assisted exploratory mathematics, a case study. |

**The ladder series (02, 08, 09):** The seven abstraction rungs of primality, by
a single generating rule — "what generates this object?" — from d(n) to
Langlands. The rungs: product → phase → torus/GUE → zero set → operator
(Hilbert–Pólya) → family (Katz–Sarnak) → the Langlands framework. Each coincides
with an established mathematical program; none solves RH; all hit the same
function-field/number-field chasm.

### `audit/en/` — Audit (Turkish in `audit/tr/`)

| file | content |
|---|---|
| `mizan-audit.md` | A claim audit by the Mizan method. 14 claims with evidence tiers; four self-corrections appended. |

### `code/` — Verification scripts

Each script maps to a section (`sNN_` prefix) or to a side article. All run
independently; required: `numpy`, `sympy`, `mpmath`, `scipy`. (Code comments are
in Turkish; the file names are shared across both languages' texts. The prefix
`tohum` means "seed.")

```
s01_carpim_tablosu_asallik.py    K(n)=0 <=> n prime, n<5000
s01_rank1_teshis.py              table has rank 1, sums are polynomials
s02_aritmetik_dizi_genelleme.py  m = a(a-1)/d + a(u+v) + duv, Sundaram
s03_seri_toplam_transpoze.py     S-1 = 2P, the "2" is transpose symmetry
s03_teleskopik_fark.py           F(M)-F(M-1) = M <=> M prime
s04_hiperbol_erdos_denklik.py    hyperbola criterion = Erdős multiplication table
s05_mertebe_argumani.py          N^2 ln N vs N^2/ln N, a single difference fails
s06_mobius_tersi.py              Λ = μ*log verification
s06_asal_zeta.py                 P(s) = Σ μ(k)/k log ζ(ks)
s06_normalizasyon_uc_yol.py      log n / log n·d / Λ, three normalizations
s07_zeta_sifir_spektrum.py       spectrum of F(x) → first 6 zeta zeros
s07_theta_korlugu.py             spectrum is blind to Re(ρ)
lifmerdiveni_dort_basamak.py     four fiber types, the property each reads
lifmerdiveni_faz_torus_sifir.py  fiber types in the trigonometric setting
lifmerdiveni_dogrulamalar.py     Erdős-Kac, Weyl, GUE spacing statistics
erdos_mtable_hesap.py            M(N) exact + Monte Carlo, the Ford ratio
tohum4_goldbach_spektrum.py      spectrum of the Goldbach fiber (negative result)
tohum4_carpim_karsilastirma.py   product vs additive fiber, peak/floor ratio
tohum3_mobius_karakter.py        does the Möbius formula carry to characters
tohum3_ad_karakter_ortalamasi.py (a,d) class zeta = character average
tohum2_farey_asal_imza.py        Farey/orthogonal fiber does not see primes (confound-controlled)
tohum1_erdoskac_gue.py           Erdős–Kac vs GUE, different probability classes
```

## Process: how it advanced

This work developed as a conversation. Its methodological backbone was two tools:

- **[Mizan](https://github.com/XINMurat/Mizan)** (audit): split each claim into
  evidence tiers, search for prior art, make it refutable.
  `audit/en/mizan-audit.md`.
- **[Kıyas](https://github.com/XINMurat/Kiyas)** (ideation): produce new ideas
  with cause + breaking point + cheapest refutation + prior art.
  `docs/en/03-...`.

Both are open-source Claude skills. This repository is the closest thing they
have to a **field test**: the seeds were preregistered before they were run,
three of the four came back negative, and the negatives are still here. A
methodology that only ever appears in its own examples has not been tested —
so what this repo mainly demonstrates is the discipline surviving contact with
a real problem, including the part where it says no.

### Refuted hypotheses (half the road)

The hypotheses were refuted by data and kept — because these are what really
teach:

1. Division by frequency → collapsed to a Gauss sum (carries no prime info)
2. "Coprimality" → 14 rejections in 14 tests
3. The Goldbach "2" coefficient → transpose symmetry, not additive
4. The single-difference test → order mismatch (N² ln N vs N²/ln N)
5. The Goldbach fiber spectrum → the additive fiber carries no zeta (Kıyas Seed
   4, preregistered)
6. The orthogonal fiber / Farey → does not see the primes, only gcd structure
   (Kıyas Seed 2)

All four Kıyas seeds were tested: Seed 3 positive (carries over to characters —
internal consistency), Seeds 1, 2, 4 negative. The three negatives together draw
the boundary of the construction: a map that sees the primes must be
multiplicative (addition i+j and ratio i/j do not see them), and the
distribution class of ω(n) is distinct from GUE. Each under a preregister-first
discipline; the experiment files are `docs/en/04–07`.

### Re-derived classical results

The Sundaram sieve (1934), the Dirichlet divisor problem (1849), Landau
k-almost-prime (1900), the Euler product (1737), Möbius inversion, Riemann's
explicit formula (1859), the Erdős multiplication-table problem (1955, Ford
2008), Montgomery–GUE (1973), and the Connes–Consani arithmetic site (2014) — all
from a single multiplication table.

### The main criterion

Throughout, a single question held everything together:

> **Are you reading the sum, or the fiber?**

The table has rank 1; every linear functional of it (row, column, diagonal, sum)
is a polynomial in N and carries no prime information. Arithmetic hides in the
*fibers* of the map (i,j) ↦ i·j. Every attempt reading a sum collapsed; the
attempts reading a fiber worked.

## Contribution and limits

**There is no new theorem.** Every mathematical result in this repository is either classical or a numerical reproduction of a classical result. The "Prior literature" sections of articles 21–24 show where each result comes from.

**What can be defended as a contribution:**

- **Synthesis.** The sieve of Sundaram, the Erdős–Ford multiplication-table problem, the Euler product and the zeta zeros, the sum–product phenomenon, Mason–Stothers and Pasten's arithmetic derivatives are derived from one object (the multiplication table) and one tension (multiplication and addition living in different coordinates). Every step with working code.
- **Method.** Preregistration in exploratory number theory: thresholds and refutation conditions locked before any result, refutations kept, [K]/[H]/[S] evidence tiers, protocols and scripts bound by hash (`python -I code/hash_dogrula.py`). An auditable record of AI-assisted research.
- **Small observations (no published counterpart found; not worth a paper on their own):** peaks at γ/2 in the error term of the radical sum (KS-14a; [K] in KS-14c with a proper control and new data up to 10⁸); a measurement of how Mason's step breaks over ℤ with a fixed arithmetic derivative (KS-15, κ); irreducible vs prime in the shifted semigroup {N, N+1, …} and the addition table appearing as r → 1 (01 §2 addendum).

**Claims the literature corrected.** Before the search, two things were overstated: KS-15's question is a naive, fixed-derivative version of Pasten's (2022) programme; and Pasten derivatives have been computed for five triples by Laniewski–Müller (arXiv 2610.26490, 2026, not peer reviewed). We reproduced all five independently (`code/pasten_turev.py`).

**Known limits.** All experiments run over finite ranges (mostly c ≤ 10⁴ or x ≤ 10⁷). None says anything about RH, abc, Goldbach or whether the Alpöge announcements are correct. The literature search is web-based, and for most sources only the abstract was read.

## Honesty record

There is **no** claim of a new theorem in this work — and that absence is its
greatest strength. Throughout the process:

- 5 hypotheses refuted, none defended
- 4 times the author's own too-strong claim was corrected (recorded as appends in
  the audit file)
- 7 separate prior-art searches; every "new" finding tied back to the literature

## Running

```bash
pip install numpy sympy mpmath scipy
python code/s07_zeta_sifir_spektrum.py    # most striking: reads the zeros
python code/tohum4_goldbach_spektrum.py   # negative result, preregistered
```

## License

The content and code are open; attribution suffices. See [LICENSE](LICENSE) for
details.

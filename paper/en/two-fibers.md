---
layout: paper
lang: en
other: ../tr/iki-lif.html
title: "Two Fibers of the Multiplication Table"
description: "A map of classical prime number theory built from one multiplication table."
---

# Two Fibers of the Multiplication Table: A Map of Classical Prime Number Theory

*Draft, 2026-12-11, revised 2026-12-13; references checked against web sources on 2026-12-12 (nine entries added and checked on 2026-12-13). Turkish reading version: [`paper/tr/iki-lif.md`](../tr/iki-lif.md). Reader's explainer: [explainer.html](explainer.html).*

**Author:** M. Çağlıyan

## Abstract (draft)

The multiplication table carries two families of level sets: the *multiplicative fibers* {(i, j) : ij = n} and the *additive fibers* {(i, j) : i + j = s}. We show how a large part of classical prime number theory can be organized as questions about these two fibers. The primes are the gaps of the multiplicative fibers; counting those fibers leads to the divisor function, the Erdős multiplication-table problem, Möbius inversion, the Euler product and the zeros of the zeta function, which reappear at half height in the average of the radical. The additive fibers lead to Goldbach and the Hardy–Littlewood singular series, and the zeros reappear in the average of the Goldbach count (Fujii). The hard problems sit where the two fibers meet: the abc conjecture, its polynomial analogue Mason–Stothers, and Pasten's arithmetic derivatives. We explain why the proofs exist only over function fields: there the multiplication table is a surface, and over ℤ it is not. The same pattern recurs up a ladder of seven rungs, from the divisor function to the Langlands program; in the pair correlation of the zeros, the primes give the ramp and the Hardy–Littlewood prime pairs the plateau. A last section follows where the difficulty goes: every chart we tried straightens one operation at the cost of the other, and where multiplication is a grid, addition is a single curve that meets the grid only finitely often (the S-unit equation); the positivity that Weil's criterion asks for can be measured from the primes, but its reason is not in sight; with the Euler product removed, the zeros leave the line. **No result in this article is new.** What we offer is a single object from which these results can be derived, with short computations that the reader can run.

## Plan of the paper

| § | Title | Main classical results | Figure | Repository source |
|---|---|---|---|---|
| 1 | The table and its two fibers | d(n), primes as gaps, squares on the diagonal, the hyperbola ij = N and Dirichlet's divisor problem, logarithms, Erdős–Ford | Figs. 1, 1b: the table in two coordinates | 01 §1, §4 |
| 2 | Multiplicative fibers, elementary | Sundaram's sieve; only the ratio a/d matters; irreducible ≠ prime (Hilbert monoid) | — | 01 §2 and addendum |
| 3 | Multiplicative fibers, analytic | Möbius inversion; Euler product; the explicit formula; zeros of ζ in the spectrum of ψ(x) − x | Fig. 2: spectrum with γ_k | 01 §5–7 |
| 4 | The radical | Σ rad(n) ~ C x²/2; error term carries γ/2 | Fig. 3: spectrum with γ_k/2 and null copies | 22 (KS-14a/c) |
| 5 | Additive fibers | Goldbach fiber; Hardy–Littlewood; the zeros in the average and, with the right weights, in the pointwise remainder; moiré bands; Erdős–Szemerédi | Fig. 4: comet, comet / HL, moiré bands | 04, 24 |
| 6 | Where the fibers meet | abc and quality; Mason–Stothers over 𝔽₂[t]; the arithmetic derivative and the additivity defect; Pasten | Fig. 5: quality, ℤ vs 𝔽₂[t] | 21–23 |
| 7 | Why: the missing dimension | Weil and C × C; Spec ℤ × Spec ℤ; 𝔽₁ and blueprints; shtukas | — | 01 §8–9, 09 |
| 8 | The two fibers up the ladder | Montgomery, Bogomolny–Keating, Goldston–Montgomery; Deligne; Kuznetsov | Fig. 6: pair correlation and form factor of 22 491 zeros | 02, 08, 09; KS-17 |
| 9 | Where the bending goes | Fermat's little theorem; Fermat quotients; S-unit equation; Beurling generalized primes; Weil's criterion; Mayer's transfer operator; the Epstein and Hurwitz zeta functions; positivity for small support | Figs. 7–22: three charts, Fermat quotients, S-units, the common factor, the two axes, both axes logarithmic, the far branch, ℤ beside 𝔽₂[t], Björner's holes, the Weil form, its minimal eigenvector, the cut-off cusp, series without a product, a real parameter, quiet intervals and the ladder, the specification | KS-27–66 |
| — | A note on method | Computations preregistered and kept with their refutations; AI assistance disclosed | — | 25, README |

Every section follows one pattern: **a question asked on the table → the known answer (with citation) → a short computation or figure.**

---

## 1. The table and its two fibers

Write the positive integers along the top and down the side of a square, and fill cell (i, j) with the product ij. Every schoolchild has seen this table (Figure 1). It is less often noticed that it carries, at once, both operations of arithmetic: each cell has a *value* ij, and each cell lies on an *anti-diagonal* i + j. We call the set of cells with a given value a **multiplicative fiber**, and the set of cells on a given anti-diagonal an **additive fiber**:

$$M_n = \{(i,j) : ij = n\}, \qquad A_s = \{(i,j) : i + j = s\}.$$

The two families behave very differently. The additive fibers are as regular as possible: A_s has exactly s − 1 cells, one in each row up to s − 1. The multiplicative fibers are not: M_n has d(n) cells, where d is the number of divisors of n, and d(n) jumps from 2 at a prime to 240 at n = 720720 = 2⁴·3²·5·7·11·13 and back to 2 at the next prime. Almost everything that follows is an attempt to understand the irregular family, and then to understand how it sits against the regular one.

**Primes are the gaps.** Remove the first row and the first column, so that the factor 1 is no longer allowed. A number n ≥ 2 now appears d(n) − 2 times, since the two writings 1·n and n·1 are gone. It does not appear at all exactly when d(n) = 2, that is, when n is prime:

$$\{2, \dots, N\} \setminus \{ij : 2 \le i, j \le N\} = \{\text{primes} \le N\}.$$

This is, of course, only the definition of a prime in another language, and computing the count is no cheaper than trial division. It is also, in effect, the sieve of Eratosthenes: crossing out the multiples of each i is crossing out row i of the reduced table. Its value is the point of view it gives. A prime is not a number with a special property; it is a *place where the table leaves a gap*.

**Squares sit on the diagonal.** The table is symmetric: cells (i, j) and (j, i) carry the same value. So divisors of n pair off into two cells, except for a divisor i with i² = n, whose cell lies on the diagonal and pairs with itself. Hence d(n) is odd exactly when n is a perfect square, which is read directly off the picture.

![Figure 1](../fig/figure1-en.png)

*Figure 1.* The table with the first row and column removed (rows and columns 2…16). Red: the four cells of the fiber M₁₂. Blue: the cells of the anti-diagonal A₁₄. Green: the hyperbola ij = 30; the cells inside it hold every value up to 30. Bottom strip: the numbers 2…30, with the primes in orange; none of them is a cell value. Produced by `paper/fig/sekil1_tablo.py`.

**The hyperbola.** Fix N and look at which cells hold a value at most N. They are the cells with ij ≤ N, and the boundary between them and the larger values is the hyperbola ij = N. Every number up to N appears below it, and every value above it is too large to matter. Counting the cells below the hyperbola counts every multiplicative fiber M_n with n ≤ N at once:

$$\sum_{n \le N} d(n) = \#\{(i,j) : ij \le N\} = \sum_{i \le N} \Big\lfloor \frac{N}{i} \Big\rfloor.$$

The hyperbola is symmetric about the diagonal and meets it at i = j = √N. So the region below it is two copies of the strip i ≤ √N, overlapping in a √N × √N square:

$$\sum_{n \le N} d(n) = 2\sum_{i \le \sqrt N} \Big\lfloor \frac{N}{i} \Big\rfloor - \lfloor \sqrt N \rfloor^2 = N \log N + (2\gamma_E - 1)N + O(\sqrt N).$$

Here γ_E ≈ 0.5772 is Euler's constant. This is Dirichlet's hyperbola method [Dirichlet 1849], and the size of the error term (Dirichlet's √N, improved since but still not known to be N^{1/4+ε}) is the Dirichlet divisor problem. The same square explains a fact every reader knows from the sieve: to find the gaps up to N it is enough to cross out rows i ≤ √N, because every cell below the hyperbola with i, j ≥ 2 has its smaller coordinate at most √N. Section 3 starts from this count.

**Logarithms: one fiber turned into the other.** Place the columns not at j but at u = log j, and the rows not at i but at v = log i (Figure 1b). Then ij = n becomes u + v = log n: every multiplicative fiber becomes an additive fiber, and the hyperbola ij = N becomes the straight line u + v = log N. The multiplication table has become an addition table. This is the idea behind logarithm tables and the slide rule, and it is the reason the analytic sections below work in the variable u = log x. Section 5 meets a local version of the same idea, near the number 1.

It would seem that the two fibers are the same thing seen in two coordinate systems. They are not, and the reason is the thread of the whole paper. In the new coordinates the rows sit at log 1, log 2, log 3, …, which are not equally spaced: the gaps log(n + 1) − log n shrink like 1/n. The irregularity of the multiplicative fibers has not gone away; it has moved into the positions of the rows. The integers are evenly spaced for addition, and their logarithms are not; no change of coordinates makes one set of points evenly spaced for both operations at once. So one may straighten either the additive fibers or the multiplicative ones, but not both, in the sense that matters here: with the operation itself becoming a translation of the coordinate. As curves, both families can be straightened at once, by taking the fibers themselves as coordinates, (s, n) = (i + j, ij). There every additive fiber is a vertical line and every multiplicative fiber a horizontal one. The price is paid elsewhere. The map folds the table along the diagonal, where its Jacobian i − j vanishes. The cells no longer form a lattice: (s, n) is a cell exactly when s² − 4n is a perfect square, that is, when t² − st + n splits over ℤ. A step along an additive fiber, (i, j) → (i + 1, j − 1), changes n by j − i − 1, which depends on where one stands. The bending has not disappeared; it has moved into which points exist and how one moves between them. A coordinate in which both operations are translations would be a map that respects both addition and multiplication, and ℤ has none besides the identity. Every question in which both operations appear together, Goldbach and abc above all, sits exactly in this mismatch.

The mismatch is also where the zeros of the zeta function enter. Functions of the positions log n are naturally studied by Fourier analysis in the variable u, and Dirichlet series such as Σ Λ(n) n^{−s} = −ζ′(s)/ζ(s) are exactly such transforms. Sections 3 and 4 measure spectra in u = log x for this reason.

![Figure 1b](../fig/figure1b-en.png)

*Figure 1b.* The table of Figure 1 with each row placed at v = log i and each column at u = log j. The fiber M₁₂ and the hyperbola ij = 30 are now straight lines of slope −1; the anti-diagonal A₁₄, straight in Figure 1, is now a curve; and the rows and columns crowd together as they grow. Produced by `paper/fig/sekil1b_log_tablo.py`.

**How many values does the table hold?** The N × N table has N² cells, but far fewer distinct values. Erdős asked how many, and showed that the proportion of distinct values tends to 0 [Erdős 1955, 1960]. The exact order was found by Ford [Ford 2008]:

$$|\{ij : 1 \le i, j \le N\}| \asymp \frac{N^2}{(\log N)^{\delta}(\log\log N)^{3/2}}, \qquad \delta = 1 - \frac{1 + \log\log 2}{\log 2} \approx 0.086.$$

So almost every value in the table is repeated: the multiplicative fibers are not only irregular but heavily concentrated. Behind Ford's exponent is the Erdős–Kac picture of how many prime factors a typical integer has.

**Two questions.** The rest of the paper asks two kinds of questions of the table.

- *Along the multiplicative fibers:* how are the gaps (the primes) distributed, and how large are the fibers on average? This leads, through Möbius inversion and the Euler product, to the zeros of the zeta function (Sections 3–4).
- *Along the additive fibers:* how do the gaps meet a given anti-diagonal? The number of cells of A_s with both coordinates prime is the Goldbach count of s (Section 5).

The deepest open problems sit where the two kinds of question meet: how the multiplicative structure of a, b and c = a + b can look when a and b lie on one additive fiber. That is the abc conjecture, and it is the subject of Section 6.

**Reproducing Section 1.** The prime-gap statement and the diagonal statement can be checked in a few lines; see `code/s01_carpim_tablosu_asallik.py` in the accompanying repository.

---

## 2. Multiplicative fibers, elementary

The first question one can ask of the multiplicative fibers is what happens when the rows and columns are not 1, 2, 3, … but another arithmetic progression. The answers in this section are all elementary, and one of them is old. Together they show that the "gaps" of Section 1 are a property of *position* in a multiplicative structure, and they give a first glimpse of why that is not the whole story.

**Arithmetic progressions and Sundaram's sieve.** Put the progression a_n = a + (n − 1)d on both edges of the table. When is the product of two terms again a term of the same progression, and which one? Writing u = i − 1, v = j − 1,

$$(a + ud)(a + vd) = a + md \iff m = \frac{a(a-1)}{d} + a(u+v) + duv,$$

so the table closes on itself exactly when **d divides a(a − 1)**, and then the composite terms are the products of two terms other than the first (when a = 1 the first term is the unit, and is removed as in Section 1), that is, the terms with index m + 1 for some u, v ≥ 1. For a = 1, d = 2, the progression is the odd numbers and the condition reads m = u + v + 2uv. Throwing away every index of this form leaves exactly the indices of the odd primes. This is the sieve of Sundaram [Aiyar 1934]. The general formula is a closed-form version of the well-known extension of Sundaram's construction to other moduli.

**Only the ratio matters.** Now let the step d be any real number, say 0.001, and measure products in units of d, that is, use x ⋆ y = xy/d. Every term can be written d·(r + n − 1) with r = a/d, and d cancels:

$$\frac{d(r+u)\cdot d(r+v)}{d} = d\,(r+m) \iff m = r(r-1) + r(u+v) + uv.$$

For every u and v this is an integer exactly when r is an integer. So whatever d is, the table is the multiplication table of the integers from r on, written in another unit. With r = 1 the gaps sit at the prime indices for d = 0.001, for d = √2 or for d = π. For r = 2 they sit at the indices n with n + 1 prime. For r = 3/2 no product lands in the progression at all. The condition d \| a(a − 1) above is this statement written in integer units. A gap, then, is a property of the place a number occupies in the multiplicative structure, not of the number's size or of the units it is written in.

**Irreducible is not prime.** The same computation gives a less familiar table. Take r = 10: the rows and columns are 10, 11, 12, …, and the product of two entries is again an entry. The gaps of this table are the entries that are not a product of two entries. Every entry from 10 to 99 is a gap, because the smallest product is 100. Many composites beyond 100 are gaps too: 102 = 6 · 17, but 6 is not in the table. And factorization into gaps is not unique:

$$180 = 10 \cdot 18 = 12 \cdot 15,$$

with all four factors gaps of the table. This is the phenomenon of Hilbert's monoid {1, 5, 9, 13, …} of numbers ≡ 1 (mod 4), where 441 = 9 · 49 = 21 · 21 with 9, 21 and 49 all irreducible. Such failures of unique factorization are the subject of a whole theory [Geroldinger–Halter-Koch 2006].

The word "prime" has quietly split in two. An element is **irreducible** if it is not a product of two other elements: this is the gap of the table, and every such table has gaps. It is **prime** if whenever it divides a product it divides one of the factors: this is what makes factorization unique. In the full table of positive integers the two notions coincide, and the standard proof of that fact is Euclid's lemma, which runs through the Euclidean algorithm, that is, through **subtraction**. In the table starting at 10, subtraction leaves the set and the proof has nowhere to run.

This is a first concrete instance of the theme of the whole paper. The multiplicative fibers on their own determine *where* the gaps are. That the gaps behave as primes, with unique factorization, already needs the additive structure of the integers. Section 6 will meet the same dependence in a much sharper form.

**Reproducing Section 2.** The closure condition and the composite-index formula are checked against brute force for eight pairs (a, d) in `code/s02_aritmetik_dizi_genelleme.py`. The real-step and shifted-table statements are worked out with exact fractions in the addendum to §2 of article 01 in the repository.

---

## 3. Multiplicative fibers, analytic

Section 1 counted the multiplicative fibers *with multiplicity*: the cells under the hyperbola. That count is smooth and well understood. The primes, however, are the fibers with exactly two cells, and the question of this section is how to read them out of counts of this kind. The answer is classical and runs from Möbius to Riemann. Seen from the table it has a simple shape: a sum of fiber sizes cannot see the primes, a signed combination of fibers can, and the signed combination leads to the zeros of the zeta function.

**Sums do not see fibers.** The following is a heuristic about orders of growth, not a theorem. A natural first attempt is to subtract one easily computed sum from another and hope that the primes are what remains. It cannot work, and the reason is a matter of orders of growth. Sums over the table, such as Σ_{n≤N} n·d(n) ~ ½N² log N, or polynomials in N, grow like N^a (log N)^b with b ≥ 0. The sum of the primes up to N grows like N²/(2 log N): it carries a factor 1/log N that none of the inputs carries, and no linear combination of them can create it. The size of each fiber is visible in a sum; *which* fibers have exactly two cells is not.

**Signed combinations do: Möbius inversion.** The operation that turns "count with multiplicity" into "count once" is Möbius inversion. On the divisors of n it is the identity

$$\sum_{d \mid n} \mu(d) = [n = 1],$$

which reduces the whole fiber of n to a single bit. Applied to the logarithm, which weights every cell of the fiber, it produces the von Mangoldt function:

$$\Lambda(n) = \sum_{d \mid n} \mu(n/d)\log d, \qquad \sum_{d \mid n}\Lambda(d) = \log n.$$

Λ(n) is log p when n is a power of a prime p and 0 otherwise. The input log n contains no information about primes at all; the information is extracted by the signs μ, which run along the divisibility structure of the table. Its partial sum, Chebyshev's function ψ(N) = Σ_{n≤N} Λ(n), grows like N; this is the prime number theorem [Hadamard 1896, de la Vallée Poussin 1896].

**The Euler product.** The same operation has a multiplicative form. Writing the table's sum over all n as a product over its gaps,

$$\zeta(s) = \sum_{n \ge 1} n^{-s} = \prod_p \frac{1}{1 - p^{-s}} \qquad (\operatorname{Re} s > 1),$$

is a restatement of unique factorization, and so, by Section 2, of the fact that the gaps of this particular table are primes. Taking logarithms gives the primes together with their powers, Σ_p Σ_k p^{−ks}/k. Removing the powers is again a Möbius inversion, and it gives the primes counted once:

$$P(s) = \sum_p p^{-s} = \sum_{k \ge 1}\frac{\mu(k)}{k}\log\zeta(ks).$$

This formula goes back to Glaisher [Glaisher 1891]. In the language of the table, it is the analytic form of the set difference of Section 1: all numbers minus those that appear in the reduced table.

**Where the information sits: the error term.** That ψ(N) ~ N says how many primes there are on average, and nothing about where they are. Their positions are in the error term ψ(x) − x, and Riemann's explicit formula [Riemann 1859; von Mangoldt 1895] says what it is made of:

$$\psi(x) = x - \sum_{\rho} \frac{x^{\rho}}{\rho} - \log 2\pi - \tfrac12 \log\!\left(1 - x^{-2}\right),$$

the sum running over the nontrivial zeros ρ = β + iγ of ζ. Each pair of zeros ρ, ρ̄ contributes a wave 2x^β cos(γ log x − φ)/\|ρ\|. In the variable u = log x of Section 1 this is a sum of cosines with frequencies γ. So the irregularity of the primes is, exactly, a superposition of waves whose frequencies are the heights of the zeta zeros.

**Reading the zeros off the table.** The formula can be run backwards. Compute ψ(x) from a sieve up to 10⁷, subtract x, divide by √x, and take the Fourier transform in u = log x. Figure 2 shows the result: the spectrum has peaks at the first ten zeros γ₁ = 14.13, …, γ₁₀ = 49.77, with no complex analysis used anywhere. That a computation starting from a multiplication table carries the zeros of ζ is not a discovery; it is the explicit formula made visible. It is, however, the clearest picture we know of the claim in the title of this paper: the spectrum is already in the table.

![Figure 2](../fig/figure2-en.png)

*Figure 2.* Top: (ψ(x) − x)/√x for 100 ≤ x ≤ 10⁷, plotted against u = log x. Bottom: the amplitude of its Fourier transform in u; dashed lines are the first ten zeros of ζ. Produced by `paper/fig/sekil2_psi_spektrum.py`.

**What the picture does not show.** The Riemann hypothesis says β = ½ for every zero. The spectrum is blind to this. Dividing the same data by x^θ instead of √x, for any θ between 0.3 and 0.99, moves none of the peaks by more than a few hundredths: a Fourier transform in u reads frequencies, not the exponent of the amplitude. The exponent can be read from how an amplitude grows across windows, but only weakly at this range. On the radical sum of Section 4 up to 10⁸, with four windows, the strongest wave gives β = 0.49 ± 0.02, while a wave injected with β = 0.6 comes back as 0.56, which is no better separated from ½ than the second and third real waves (experiment KS-20). Worse, dividing by √x already *assumes* β = ½. A finite computation can show that the zeros are there and where they are on the vertical axis; it cannot show on which vertical line they sit, because that is a statement about cancellation in ψ(x) − x for all x, and a finite range is consistent with a zero off the line appearing much later. The first 10¹³ zeros have been checked numerically [Gourdon 2004], and this proves nothing about the rest. Over finite fields, by contrast, the analogue of the Riemann hypothesis is a theorem, and its proof comes from geometry rather than measurement [Weil 1948]; Section 7 returns to it.

**Reproducing Section 3.** The identities Λ = μ ∗ log and the Möbius formula for P(s) are checked numerically (to 10⁻¹⁵) in `code/s06_mobius_tersi.py` and `code/s06_asal_zeta.py`; the spectrum in `code/s07_zeta_sifir_spektrum.py` (which reports the first six zeros to within 0.05) and in `paper/fig/sekil2_psi_spektrum.py` (Figure 2, ten zeros); the blindness to β in `code/s07_theta_korlugu.py`.

---

## 4. The radical

Section 3 read the primes, the gaps of the table, out of the multiplicative fibers. This section asks a second question of the same kind, one that will matter in Section 6: not *whether* n is a gap, but *which* gaps it is built from. The answer is the **radical** of n, the product of the distinct primes dividing it:

$$\operatorname{rad}(n) = \prod_{p \mid n} p, \qquad \operatorname{rad}(72) = \operatorname{rad}(2^3 \cdot 3^2) = 6.$$

The radical forgets exponents. It is the part of n that the gaps "see", and the abc conjecture compares c with rad(abc). Here we look at it on average.

**The average radical.** Since rad is multiplicative and rad(p^k) = p, its Dirichlet series has an Euler product that can be compared with ζ(s − 1):

$$\sum_{n \ge 1} \frac{\operatorname{rad}(n)}{n^{s}} = \prod_p \Big(1 + \frac{p^{1-s}}{1 - p^{-s}}\Big) = \zeta(s-1)\,G(s).$$

The factor G(s) converges for Re s > 3/2, and at s = 2 its Euler factors are 1 − 1/(p(p + 1)). The pole of ζ(s − 1) at s = 2 then gives

$$\sum_{n \le x} \operatorname{rad}(n) \sim \frac{C}{2}\,x^2, \qquad C = \prod_p \Big(1 - \frac{1}{p(p+1)}\Big) \approx 0.704442.$$

Numerically the relative error at x = 10⁷ is 5·10⁻⁶. We found this derivation, with the same constant, in an online note but not in a peer-reviewed source; it follows by the standard method (see e.g. [Tenenbaum 2015]).

**The zeros come back, at half height.** The next factor in G is 1/ζ(2s − 2): writing G(s) = H(s)/ζ(2s − 2), with H(s) converging further to the left, G has poles where 2s − 2 = ρ, that is at s = 1 + ρ/2. Under the Riemann hypothesis these are s = 5/4 + iγ/2, and the same argument as the explicit formula of Section 3 predicts that the error term

$$E(x) = \sum_{n \le x} \operatorname{rad}(n) - \frac{C}{2}x^2$$

carries waves x^{5/4} cos((γ/2) log x − φ). This is the radical counterpart of a known mechanism: for squarefree numbers the generating function is ζ(s)/ζ(2s), and their counting function carries the zeros of ζ(2s) in the same way [see e.g. Gorodetsky–Matomäki–Radziwiłł–Rodgers 2021].

**Measurement.** Figure 3 shows the spectrum of E(x)/x^{5/4} in u = log x, for 10³ ≤ x ≤ 10⁸, computed exactly from the multiplication-table sieve. Its five largest peaks fall at 7.060, 10.505, 12.483, 16.474 and 18.793, within 0.022 of γ₁/2, γ₂/2, γ₃/2, γ₅/2 and γ₆/2. The lower panel is the control: the same computation, on the shorter range x ≤ 10⁷ for cost, after shuffling the ratios rad(n)/n at random, which keeps the mean and the x² growth and destroys the arithmetic. Among 200 such copies, none had more than three of its five largest peaks near a γ_k/2; the radical sum has five. This test was preregistered before the 10⁸ window and the copies were computed (experiment KS-14c in the repository).

![Figure 3](../fig/figure3-en.png)

*Figure 3.* Top: relative amplitude of the Fourier transform of E(x)/x^{5/4}, with E(x) = Σ_{n≤x} rad(n) − Cx²/2 and 10³ ≤ x ≤ 10⁸; dashed lines at γ₁/2, …, γ₆/2. Bottom: three copies with rad(n)/n shuffled, 10³ ≤ x ≤ 10⁷. Produced by `paper/fig/sekil3_radikal_spektrum.py`.

**What this does and does not say.** The radicals, on average, carry the spectrum of the primes, at half the frequencies. This is the reason we put the section here: the quantity that abc is about is visible in the same table and through the same zeros. But an average says nothing about individual numbers. The spectrum of E(x) cannot tell whether a particular c is much larger than rad(abc), which is the whole content of abc. Two limits of the measurement should also be stated. The null copies fluctuate more than the signal (like x^{3/2} rather than x^{5/4}), so the control shows that arithmetic-free fluctuations do not line up with γ/2, not that any alternative of the same size would fail to. And γ₄/2 ≈ 15.21 is not among the five largest peaks; Figure 3 shows that it is there, as the sixth peak, at about a quarter of the height of the first. Its amplitude is small for an arithmetic reason. The residue at s = 1 + ρ/2 gives each wave the amplitude 2\|ζ(ρ/2) H(1 + ρ/2)\| / (2\|ζ′(ρ)\| \|1 + ρ/2\|), with H_p(s) = 1 + p^{1−2s}/((1 − p^{−s})(1 + p^{1−s})). Computed before the measurement, these predicted the measured amplitudes of the first eight waves to within 3 %, and the predicted amplitude for γ₄ is the smallest of the first six (experiment KS-18).

**Reproducing Section 4.** `code/tohum14c_radikal_spektrum_kontrol.py`, with its preregistered protocol and results in `audit/ks14c-*`; the original run, with a control that failed for a design reason we record in the repository, is `code/tohum14a_radikal_toplam_spektrum.py`.

---

## 5. Additive fibers

Sections 2–4 stayed on the multiplicative fibers. We now turn to the other family, the anti-diagonals A_s = {(i, j) : i + j = s}, and ask the question of Section 1: how do the gaps meet them? The number of cells of A_s with both coordinates prime is

$$G(s) = \#\{(p, p') : p + p' = s,\ p, p' \text{ prime}\},$$

and Goldbach's conjecture is the statement that G(s) > 0 for every even s ≥ 4. It has been checked up to 4·10¹⁸ [Oliveira e Silva–Herzog–Pardi 2014] and is open. This section is mostly about why the methods of Sections 3–4 do not reach it.

**The comet and its explanation.** Plotted against s, G(s) does not form one curve but several bands, the "Goldbach comet" (Figure 4a). Hardy and Littlewood [Hardy–Littlewood 1923] predicted both the size and the bands:

$$G(s) \approx 2C_2 \prod_{\substack{p \mid s \\ p > 2}} \frac{p-1}{p-2} \int_2^{s-2} \frac{dt}{\log t \,\log(s-t)}, \qquad C_2 = \prod_{p > 2}\Big(1 - \frac{1}{(p-1)^2}\Big) \approx 0.6602.$$

The product over the odd primes dividing s, the singular series, is what makes the bands: an s divisible by 3 gets a factor 2, one divisible by 3 and 5 a factor 8/3, and so on. Dividing G(s) by this prediction collapses the comet into a single horizontal cloud (Figure 4b). For 1000 < s ≤ 20000 the ratio has median 0.955, and 98 % of the values lie between 0.83 and 1.06; the shortfall comes mostly from the counting convention. Computing the integral accurately raises the median only to 0.971, while the count weighted by log p · log q, compared with s times the singular series, has median 0.998 (experiment KS-18). We write HL(s) for the prediction. The prediction is a conjecture, unproved for any single s, but numerically it accounts for everything visible in the comet.

![Figure 4](../fig/figure4-en.png)

*Figure 4.* (a) G(s) for even s ≤ 20000. (b) The same divided by the Hardy–Littlewood prediction; the line is 1. (c) The table with rows and columns 1 + η, 2 + η, … (η = 0.01), measured in the same unit: each cell's distance from the nearest grid value, η(i + j − 1) + η² mod 1. The dark bands are anti-diagonals. Produced by `paper/fig/sekil4_toplama_lifi.py`.

**The zeros in the additive fiber.** Section 3 found the zeros of ζ by passing the prime count through a Fourier transform in u = log x. Fujii showed, assuming the Riemann hypothesis, that the *average* of the Goldbach count has a secondary term given by a sum over the zeros [Fujii 1991]: with weights Λ, Σ_{s≤N} R(s) − N²/2 ≈ −2 Σ_ρ N^{ρ+1}/(ρ(ρ+1)). The reason is visible in the formula Σ_{s≤N} R(s) = ∫ ψ(N − t) dψ(t): the average is linear in each copy of ψ, so the waves of the explicit formula pass straight through. The same pipeline on this average up to 4·10⁶ puts all five of its largest peaks on γ₁, …, γ₅. Pointwise the picture is more delicate. With weights Λ and the main term s𝔖(s), where 𝔖(s) = 2C₂ ∏_{p\|s, p>2} (p−1)/(p−2), the remainder R(s) − s𝔖(s) up to 4·10⁶ shows three of its five largest peaks near zeros, weakly (peak-to-median 4.9 against 24 for the average). An earlier version of this paper reported nothing there, with unweighted counts and a rough main term; that was an artefact of the measurement. The pointwise signal is nothing but the primes' own: fitting the remainder against ψ(s) − s gives the coefficient 4.01 at 4·10⁶ and 4.002 at 4·10⁷, against the 4 that Fujii's average predicts on even s, and once 4(ψ(s) − s) is subtracted no peak is left near a zero, while subtracting a surrogate with the same power spectrum but random phases leaves them (experiments KS-18, KS-19). But the signal does not become easier to see with range: at 4·10⁷ only two peaks are near zeros (peak-to-median 3.4), because the pointwise noise grows faster than √s while the signal grows like √s (KS-24). The zeros enter through the primes themselves, which are defined multiplicatively; in this measurement the additive fiber sees them only through ψ, and the average is the stable way to see them.

**The additive fiber hidden in the multiplicative one.** Section 2 showed that the shifted table with rows r, r + 1, r + 2, … closes on itself exactly when r is an integer. Take r = 1 + η with η small. The product of two entries misses the grid by

$$(r + i - 1)(r + j - 1) - (r + m - 1) \equiv \eta(i + j - 1) + \eta^2 \pmod 1,$$

which at first order depends only on i + j. So the near-integer table, viewed through how far its products miss the grid, is the addition table: the cells where products almost land on the grid form bands along the anti-diagonals, spaced 1/η apart (Figure 4c). It is tempting to hope that this new view of the additive fiber shows something about prime pairs that the comet does not. It does not. Because band membership depends only on s, the number of prime pairs on a band is the sum of G(s) over the band's values of s, and in a preregistered test with five values of η the bands carried nothing beyond what the Hardy–Littlewood formula already predicts for those s (experiment KS-16 in the repository). At η = 0.01 the raw share of prime pairs on the bands was 9 % above the table average; this excess disappears once each s is compared with its own Hardy–Littlewood prediction, because the bands land on s ≈ 100k, which are divisible by 5 and so have a larger singular series.

**Why multiplication turns into addition near 1.** The bands are not a coincidence of the shifted table. For numbers close to 1,

$$(1 + \eta x)(1 + \eta y) = 1 + \eta(x + y) + \eta^2 xy,$$

so to first order in η, multiplying is adding. This is the logarithm of Section 1 in infinitesimal form, log(1 + ηx) ≈ ηx: there the logarithm turned the whole table into an addition table; here the same thing happens locally, around 1. It is the familiar linearization of a group near its identity, the passage from a Lie group to its Lie algebra, and nothing about it is new. It should also not be overstated as the two structures trading places. The exact multiplicative closure of Section 2 holds only when r is an integer and is lost at r = 1 + η, and the additive structure that replaces it holds only to first order and modulo 1, broken by the η² terms. What the limit shows is a linearization, not a symmetry.

**Why the two fibers do not mix.** As noted in Section 1, no change of coordinates makes a set of points evenly spaced for both operations. A theorem of Erdős and Szemerédi makes this quantitative: for a finite set A of positive integers, at least one of A + A and A · A has size at least \|A\|^{1+c₀} for some fixed c₀ > 0 [Erdős–Szemerédi 1983]. Goldbach asks for a fact about the additive fiber of a set, the primes, that is defined multiplicatively. The analytic machinery of Section 3 lives on the multiplicative side. Sieve methods, the main tool for additive questions about primes, run into a known barrier, the parity problem, that stops them from separating numbers with one prime factor from numbers with two. Chen's theorem [Chen 1973], that every large even number is p + p′ with p′ a prime or a product of two primes, is the closest the sieve comes.

**Reproducing Section 5.** The spectrum comparison is in `code/tohum4_goldbach_spektrum.py` (article 04 in the repository); the moiré bands, with their preregistered protocol and control, in `code/tohum16_moire_bantlari.py` and `audit/ks16-*`.

---

## 6. Where the fibers meet

The questions so far asked about one family of fibers at a time. The abc conjecture asks about both at once. Take three coprime positive integers with a + b = c. Then (a, b) is a cell of the additive fiber A_c, and each of a, b, c has its own multiplicative structure, summarized by its radical. The conjecture says that the two kinds of structure cannot both be extreme: c can exceed rad(abc) only rarely, and never by much.

**Quality.** Write

$$q(a, b, c) = \frac{\log c}{\log \operatorname{rad}(abc)}.$$

The abc conjecture [Masser 1985; Oesterlé 1988] states that for every ε > 0 only finitely many coprime triples have q > 1 + ε. The largest known quality, q ≈ 1.6299, belongs to 2 + 3¹⁰·109 = 23⁵ (found by Reyssat). In the multiplication-table sieve of the repository, all 15,198,742 coprime triples with c ≤ 10⁴ were examined: 121 have q > 1, a share of 8·10⁻⁶, and the largest is q ≈ 1.568 for 1 + 2·3⁷ = 5⁴·7. The high-quality triples are built from powers: in them, at least two of a, b, c are mostly made of repeated primes. (A preregistered quantitative form of this statement failed narrowly, 19 of 22 against a threshold of 90 %, because of the triples with a = 1; the repository keeps the refutation.)

**The polynomial case is a theorem.** Replace the integers by polynomials over a field. The Mason–Stothers theorem [Stothers 1981; Mason 1984] says: if a + b = c with a, b, c coprime and not all with zero derivative, then

$$\max(\deg a, \deg b, \deg c) \le \deg \operatorname{rad}(abc) - 1.$$

In the language of quality, q < 1 always, with no exceptions and no ε. The proof is a few lines [Snyder 2000]. Put W = a′b − ab′. Since c′ = a′ + b′, the same W is also a′c − ac′ and b′c − bc′. If a prime power π^k divides a, then π^{k−1} divides both a and a′, hence W; the same holds for b and, through the second form of W, for c. So the "powerful part" abc / rad(abc) divides W, and comparing degrees gives the bound. Two properties of the derivative are used: the **Leibniz rule**, which makes it see the multiplicative fibers, and **additivity**, which lets one W serve all three of a, b and c.

Figure 5 shows the difference. Over 𝔽₂[t], with all degrees up to 10, every coprime triple with nonzero derivative has q < 1; the largest is 10/11. The theorem fails only where it says it may, for triples of squares, whose derivative vanishes in characteristic 2. Over ℤ, the same quantity has a long tail past 1.

![Figure 5](../fig/figure5-en.png)

*Figure 5.* Distribution of quality. Left: all coprime a + b = c with c ≤ 10⁴; red, the 121 triples with q > 1. Right: all coprime a + b = c in 𝔽₂[t] of degree at most 10; blue, triples with nonzero derivative, all below 1; red, triples of squares, which reach q = 4. Produced by `paper/fig/sekil5_kalite.py`.

**What the table offers as a derivative.** Over ℤ there is no shortage of maps with the Leibniz rule. Any choice of numbers w_p, one per prime, gives one:

$$D(n) = n \sum_p v_p(n)\, w_p, \qquad D(mn) = D(m)\,n + m\,D(n).$$

In the logarithmic coordinates of Section 1 this is very simple: D(n)/n is a linear function of the exponent vector (v_p(n)), that is, of the position of n among the multiplicative fibers. With w_p = 1/p it is the arithmetic derivative, n′ = n Σ v_p(n)/p [Barbeau 1961; Ufnarovski–Åhlander 2003]. What none of them has is additivity: over ℤ the only additive map with the Leibniz rule is zero, since additivity forces D(n) = n·D(1) = 0. So the step of the proof that uses c′ = a′ + b′ breaks, and it breaks by a measurable amount. Write Δ = c′ − a′ − b′. Then

$$(a′b − ab′) − (a′c − ac′) = a\,\Delta,$$

and the powerful part of c divides the second Wronskian but in general not the first. In the repository's experiment, Δ ≠ 0 in 99.993 % of the triples with c ≤ 10⁴, and the share of the powerful part of c captured by the first Wronskian has median 0 (in 𝔽₂[t], as a positive control, the same measurement gives 1 in all 24,124 triples). The defect is not concentrated in the high-quality triples: measured relative to \|a′\| + \|b′\| + \|c′\|, its median falls slightly as the quality rises, from 0.76 over all triples to 0.62 for quality above 1.2 (experiment KS-18). What fails is the same everywhere. In 1 + 4374 = 4375, the triple of quality 1.568, the factor 5³ of c = 5⁴·7 does not enter the Wronskian at all.

**Pasten's derivations.** A fixed derivative cannot work, but one can choose it for each triple. Pasten [Pasten 2022] lets w_p depend on the triple, with values in a fixed finite set, and asks for additivity on that one triple only, a single linear condition on the values. Such derivations exist by Siegel's lemma, and Pasten relates their size to abc: in his formulation, a "small derivatives conjecture" implies abc. Laniewski and Müller [Laniewski–Müller 2026, not peer reviewed] computed, by exhaustive search, the smallest such derivation for five high-quality triples (for Reyssat's triple its size is 601), and proved that the derivative of a, b or c always exceeds c/rad(abc), so the inequality does not bound quality without a further estimate. We reproduced all five of their values (`code/pasten_turev.py` in the repository).

**Where this leaves the two fibers.** The proof over polynomials uses one object, the derivative, that respects both fibers at once: multiplicative through Leibniz, additive by definition. Over ℤ every candidate respects the multiplicative fibers, and the price of the missing additivity is exactly the term aΔ. This is the sharpest form of the theme of Section 2, where the proof that irreducibles are prime needed subtraction. The abc conjecture asks whether the integers, which have no such derivative, nevertheless behave as if they had one.

**Divisibility against size.** One more meeting point is older than all of these, and the simplest. A nonzero integer N divisible by distinct primes p₁, …, p_k satisfies p₁⋯p_k ≤ \|N\|, and the logarithm turns the product into a sum: log p₁ + … + log p_k ≤ log \|N\|. Divisibility is a statement about the multiplicative fiber; \|N\| is the position of N on the line, where addition lives. Chebyshev's estimates for the primes come from comparisons of this kind [Chebyshev 1852]. In the form Erdős gave the argument [Erdős 1932], every prime in (n, 2n] divides the central binomial coefficient C(2n, n), which is less than 4ⁿ, so the sum of log p over those primes is less than n log 4 (checked in exact integers for every n ≤ 2000 and for n = 10 000 in experiment KS-09). The abc conjecture asks for the comparison in the other direction: divisibility gives rad(abc) ≤ abc for free, and the conjecture asks how far c can exceed rad(abc). The same device appears in a recently announced Lean formalization of an argument about the zeros of ζ, whose strategy, as far as its source has been read, is described on a separate reader's page ([xinmurat.github.io/lean-ispat-anlatimi.html](https://xinmurat.github.io/lean-ispat-anlatimi.html)). This paper makes no assessment of that argument.

**Reproducing Section 6.** Quality over ℤ: `code/tohum13_abc_kalite.py` (KS-13); Mason–Stothers over 𝔽₂[t] (and, in the repository, 𝔽₃[t]): `code/tohum14b_mason_stothers.py` (KS-14b); the additivity defect and the capture ratio: `code/tohum15_tablo_turevi.py` (KS-15); Pasten derivations: `code/pasten_turev.py`. Each experiment has its preregistered protocol under `audit/`.

---

## 7. Why: the missing dimension

The two proofs that have appeared in this paper, Mason–Stothers in Section 6 and, behind Section 3, the Riemann hypothesis for curves over finite fields, both live over function fields. Neither has an analogue over ℤ. This section explains, in the language of the table, what the function-field proofs have that the integers lack. Nothing here is new, and much of it is a program rather than a theorem.

**Weil's proof uses the table.** For a curve C over a finite field, the analogue of the Riemann hypothesis was proved by Weil [Weil 1948]. The proof takes place on the surface C × C, the product of the curve with itself: a multiplication table whose rows and columns are the points of C. On it lie two curves, the diagonal and the graph of the Frobenius map, and the bound on the zeros comes from a positivity property of their intersection numbers (in modern form, the Hodge index theorem on the surface). The two ingredients are a product and its diagonal, the same two objects as in Section 1, where the squares sat on the diagonal of the table. The cancellation that Section 3 could not obtain from measurement comes, over function fields, from the geometry of this surface.

**Over ℤ the product collapses.** The analogue of the curve C for the integers is Spec ℤ, and its product with itself, taken over the base ring ℤ as products of schemes must be, is again Spec ℤ:

$$\operatorname{Spec}\mathbb{Z} \times_{\operatorname{Spec}\mathbb{Z}} \operatorname{Spec}\mathbb{Z} = \operatorname{Spec}(\mathbb{Z} \otimes_{\mathbb{Z}} \mathbb{Z}) = \operatorname{Spec}\mathbb{Z}.$$

The product does not add a dimension. There is no surface, no diagonal inside it and no intersection theory to do. The same lack appeared in Section 6 in another form. Mason–Stothers needs a derivative d/dt, which exists because a function field has a base field k below it, and derivations over k are additive. The integers have nothing below them: ℤ is the initial ring, and a derivation "over the base" would have to be a derivation of ℤ over ℤ, which is zero. That is why every Leibniz map the table offers fails to be additive. Both lacks come from one fact, that ℤ is initial: ℤ ⊗ ℤ = ℤ, so the product adds no dimension, and the module of Kähler differentials Ω_{ℤ/ℤ} is zero, so there is no additive derivation over the base. In this precise sense the missing surface and the missing derivative are the same missing base. A partial substitute exists one prime at a time. Buium's Fermat quotient δ_p(n) = (n − n^p)/p is additive up to an explicit correction, and for odd p it captures the p-part of c in a + b = c every time, while the arithmetic derivative of Section 6 has median capture 0; at p = 2 it fails every time (1.25 million cases checked, experiment KS-25; the lemma is elementary and very likely known [Buium 2005]). A derivative that served every prime at once is exactly what the missing base would provide.

**The field with one element.** The idea that ℤ should nevertheless be a curve over some deeper base, a "field with one element" 𝔽₁, goes back to Tits [Tits 1957] and was developed into a program by Manin [Manin 1995], Deitmar [Deitmar 2005], Lorscheid [Lorscheid 2012], Connes and Consani [Connes–Consani 2016] and others. Two features of these theories match the picture of this paper. First, many of them start from the multiplicative monoid alone: Deitmar's schemes over 𝔽₁ are built from monoids, and the "arithmetic site" of Connes and Consani is built on the multiplicative semigroup ℕ^× with a tropical structure. In our terms, they keep the multiplicative fibers and set the additive ones aside, and then must find a way to bring addition back. Lorscheid's blueprints do this by recording, next to the monoid, which additive relations hold. Second, "count once" has an idempotent form that needs no Möbius signs at all, the union, in which 1 + 1 = 1; the Boolean semiring {0, 1} and the tropical semirings of these theories live in that world, "characteristic one". There nothing cancels, because there is no subtraction, and the statement of the Riemann hypothesis, a statement about cancellation, cannot be written directly. The structures exist and carry the data; the theorem has not followed.

**The absolute shtuka.** Over function fields there is a further tool. Drinfeld's shtukas [Drinfeld 1974, 1987] are objects on products like C × C in which the Frobenius acts on one factor only. They are the engine of the Langlands correspondence for function fields [L. Lafforgue 2002; V. Lafforgue 2018]. An "absolute" version for ℤ, a shtuka over Spec ℤ ×_{𝔽₁} Spec ℤ, would need the product that collapses above to have a second dimension when taken over 𝔽₁. This is a hope rather than a construction, and we do not try to survey the proposals. It is, however, the precise form of the question that started the work behind this paper: whether the integers are the "shadow" of a richer two-dimensional object, in which the two fibers of the multiplication table would be two coordinates instead of two incompatible structures on one line. Section 9 makes a topological check of the same point: the holes of the multiplication table can be counted, but nothing acts on them (Figure 15).

**The map, in one picture.** Collecting the sections (Sections 8 and 9 add the last two rows):

| Question asked of the table | Classical answer | Section |
|---|---|---|
| Where are the gaps of the multiplicative fibers? | The primes; Sundaram; irreducible vs prime | 1, 2 |
| How big are the fibers on average? | Dirichlet's hyperbola; Erdős–Ford | 1 |
| How do we read the gaps out of fiber counts? | Möbius inversion; Euler product; explicit formula; zeros of ζ | 3 |
| Which gaps is a number built from, on average? | Σ rad(n) ~ Cx²/2; zeros at γ/2 | 4 |
| How do the gaps meet the additive fibers? | Goldbach; Hardy–Littlewood; zeros in the average (Fujii), pointwise only through ψ | 5 |
| How do both fibers constrain one triple? | abc; Mason–Stothers over function fields; Pasten | 6 |
| Why do the proofs exist only over function fields? | C × C and the derivative; Spec ℤ has no second dimension; 𝔽₁ | 7 |
| Does the pattern repeat up the ladder? | Pair correlation: ramp from primes, plateau from prime pairs; additive side settled only where an extra variable is averaged | 8 |
| Where does the bending go? | Charts; Fermat quotients; S-unit equation; addition as one curve in the grid of multiplication; holes with nothing acting on them; a positivity that can be measured and is not yet explained | 9 |

Every row is classical. What the table adds is that all of them are questions about the same object, and that the hard ones are hard for the same reason: the integers carry two structures, and no single coordinate makes both of them translations at once.


## 8. The two fibers up the ladder

The repository behind this paper arranges the same material as a ladder of seven rungs, each obtained from the one below by asking what produces it: the product (the divisor function d(n)), the phase (Fourier analysis in u = log x), the statistics of the zeros (the torus and random matrices), the zero set itself, an operator whose eigenvalues would be the zeros (Hilbert–Pólya), families of L-functions (Katz–Sarnak), and the Langlands program. Sections 1–4 climbed this ladder along the multiplicative fiber. Here we ask, rung by rung, what the additive fiber corresponds to.

| Rung | Multiplicative side | Additive counterpart | Status |
|---|---|---|---|
| Product | The divisor function d(n); primes as the gaps of the reduced table (§1–2) | The additive fibers A_s and the Goldbach count G(s) (§5) | Both elementary; they meet in the table itself |
| Phase | Explicit formula; zeros in the spectrum (§3) | The Hardy–Littlewood circle method | Classical; the main tool for Goldbach |
| Zero statistics | Montgomery's pair correlation | Hardy–Littlewood for prime pairs p, p + h | Heuristic link (Bogomolny–Keating); demonstrated below |
| Zero set | Waves in ψ(x) | Zeros in the average of the Goldbach count (Fujii, §5) | Theorem on RH |
| Operator | A self-adjoint operator with the zeros as eigenvalues | Convolution by Λ on ℤ/N, diagonalised by additive characters; its spectrum is the singular series | Additive side classical (measured to 0.05 %, KS-26); the multiplicative operator is unknown |
| Family | Katz–Sarnak symmetry types | Exponential sums mixing additive and multiplicative characters | Complete over finite fields [Deligne 1980]; not over ℤ |
| Langlands | L-functions and functoriality | Shifted convolution sums; sums of Kloosterman sums via Kuznetsov's formula | Partial; binary Goldbach lies outside |

**Where the fibers meet among the zeros.** Montgomery [Montgomery 1973] computed, assuming the Riemann hypothesis, the pair correlation of the zeros through its Fourier transform, the form factor F(α), for \|α\| < 1, and conjectured the rest. In that range the computation uses the primes one at a time: it is the "diagonal" term, a statement about the multiplicative fiber. He conjectured F(α) = 1 for \|α\| ≥ 1, which together with his theorem gives the pair correlation 1 − (sin πu/πu)² of the eigenvalues of random Hermitian matrices (GUE). Bogomolny and Keating [Bogomolny–Keating 1996] showed that this missing part follows, heuristically, from the Hardy–Littlewood conjecture for prime pairs p and p + h. That conjecture is a statement about the fibers of the difference j − i = h, the other family of lines in the table, with the same singular series as Goldbach's. So the plateau of the form factor is where an additive question about primes enters the statistics of the zeros. Goldston and Montgomery [Goldston–Montgomery 1987] made one direction of this precise: on the Riemann hypothesis, Montgomery's conjecture is equivalent to an estimate for the variance of primes in short intervals.

Figure 6 shows both pieces for the 22 491 zeros with 0 < γ ≤ 20 000, computed from the Riemann–Siegel formula and checked against the exact zero count (experiment KS-17, with its protocol and pass thresholds fixed before the run). Panel (a): the pair correlation, measured in units of the mean spacing, follows the GUE curve (mean absolute deviation 0.029) and not the value 1 of independent points (deviation 0.176). Panel (b): the form factor rises along the ramp K(τ) = τ and then stays at 1 (mean 1.009 on 1.2 ≤ τ ≤ 2.5); the grey squares are the same statistic for ten random GUE matrices. The largest departures sit just above τ = 1. Corrections of this kind at low height are known [Bogomolny–Keating 1996], but we did not test them. All of this was found numerically by Odlyzko [Odlyzko 1987] far higher up, and none of it is new; what the ladder adds is where to file it. The ramp comes from the primes one at a time; the plateau from pairs of primes, counted on the difference lines j − i = h rather than on the additive fibers A_s of Section 1, a third family that shares only Goldbach's singular series; and the only route between them that we know runs through a conjecture.

![Figure 6](../fig/figure6-en.png)

*Figure 6.* (a) Pair correlation of the zeros of ζ with 0 < γ ≤ 20 000 (bars), against the GUE prediction 1 − (sin πu/πu)² (red) and independent points (dashed). (b) Form factor K(τ) = N⁻¹\|Σ e^{2πiτx_n}\|², averaged in bins of width 0.05, for the zeros (blue) and for ten GUE matrices (grey). The ramp τ < 1 comes from the primes one at a time; the plateau τ > 1 is the part derived from the Hardy–Littlewood prime-pair conjecture. Produced by `paper/fig/sekil6_cift_korelasyon.py` from the output of `code/tohum17_cift_korelasyon.py`.

**The other rungs.** At the operator rung the roles are reversed. The same Λ defines two convolution operators. Dirichlet convolution is diagonalised by the multiplicative characters n^{−s}, and its singularities are the zeros; a self-adjoint operator with the zeros as eigenvalues is still unknown, and the proposal H = xp of Berry and Keating [Berry–Keating 1999] is a guide, not a construction. Additive convolution on ℤ/N is diagonalised by the additive characters, and its spectrum is the circle method's exponential sum: on ℤ/2²⁴ its twenty largest values sit at fractions a/q with q ≤ 10, with sizes \|μ(q)\|/φ(q) times the Dirichlet kernel to within 0.05 % (experiment KS-26). So the additive cell is the classical one, and the empty cell is the multiplicative operator. The analogy has a limit: the additive operator is not self-adjoint and its spectrum is not a set of zeros. Nor does the additive fiber give a random-matrix operator by itself: the real symmetric matrix 1_{a+b prime}, of size 4000, has Poisson-like spacings (mean ratio 0.394), indistinguishable from twenty Cramér models (0.374–0.405) and far from GOE or GUE (experiment KS-27). The multiplicative section behaves the same way: the symmetrised Dirichlet convolution by Λ on 1 ≤ i, j ≤ 4000 gives a mean ratio of 0.503, which first looked like an excess over Cramér controls (z = 2.6, KS-29) but falls inside the range once the controls repeat their weights on prime powers as Λ does (z = 1.8, KS-30). What the data do give is an instrument rather than an operator: a matrix-pencil fit of the shift operator of (ψ(e^u) − e^u)e^{−u/2} up to 10⁷ reads β ≈ ½ to within about 0.01 for the first zeros and recovers an injected off-line zero at β = 0.6 as 0.599 (experiment KS-28). It measures unitarity; it does not prove it. At the family rung the counterpart is complete, but only over finite fields: there, sums that mix an additive and a multiplicative character are controlled by Deligne's theorem [Deligne 1980], and the families of Katz and Sarnak [Katz–Sarnak 1999] are built on the same cohomology. At the top rung, Kuznetsov's formula [Kuznetsov 1981] turns sums of Kloosterman sums, an additive object, into spectral data of automorphic forms, and shifted sums Σ a(n)a(n + h) are the standard way additive shifts enter. None of these reaches the binary Goldbach problem.

**The pattern.** On every rung the multiplicative side has grown into a program. An earlier draft said that the additive side never has, except where a second *geometric* dimension is available. That is false on the phase rung: the circle method is a complete program for three primes, and ternary Goldbach is an unconditional theorem over ℤ (for all large odd numbers [Vinogradov 1937]; every odd number above 5 [Helfgott 2013]) with no surface in sight. Written down with criteria fixed in advance (`audit/ok01-madde6-merdiven-olcutu.md` in the repository), the table supports a different line. The additive side is settled exactly where an extra variable is averaged: the third prime in ternary Goldbach, the sum over s in Fujii's theorem, the family parameter over finite fields. Every statement that stays on a single additive fiber remains open or heuristic: binary Goldbach, the plateau at a fixed shift h. Chen's theorem is the boundary case; it is pointwise, but it pays by replacing a prime with an almost-prime. Experiments KS-19 and KS-24 show the same line numerically: the zeros are clean in the average over s, and pointwise they are only the image of ψ and sink into the noise as the range grows. This is a reading of the table by its author, not a theorem; it would be refuted by an unconditional proof over ℤ of any pointwise statement on a single additive fiber, binary Goldbach for all large s among them. The known technical obstruction to such proofs is the parity barrier of sieve theory, and how it relates to this reading we have not examined.

## 9. Where the bending goes

This section gathers what the later experiments and the figures of the reader's explainer add to Sections 1 and 7. Nothing in it is a new theorem. What it adds is a sharper statement of where the difficulty sits.

**The bending is moved, not removed.** Section 1 noted that ordinary coordinates make addition a translation and logarithmic ones make multiplication a translation. Two further charts confirm the pattern. In (s, n) = (i + j, ij) both families of fibers are straight lines, but the cells stop forming a grid. The table is folded along the diagonal, and a step along an additive fiber changes n by an amount that depends on the position. In exponent coordinates, where 2^a·3^b·… sits at (a, b, …), multiplication is a translation along a separate axis for each prime. The ordinary logarithm and the Fermat quotient of each prime are straight projections of that space. Addition, on the other hand, survives there only at isolated points. Among numbers built from 2 and 3 there are exactly four sums x + y = z without a common factor: 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 and 1 + 8 = 9. Without the prime 2 there are none, since odd plus odd is even. With more primes there are more such sums but still finitely many, which is the classical S-unit equation. They are also the source of the highest-quality abc triples of Section 6, for example 3 + 125 = 128 at quality 1.43. Every chart we tried straightens one operation at the cost of the other, as curves, as a grid or as isolated points.

![Figure 7](../fig/explainer-three-coordinates-en.png)

*Figure 7.* The cells i, j ≤ 13 in three charts, with the additive fiber i + j = 14 (blue) and the multiplicative fiber ij = 12 (red). Ordinary: addition is straight. Logarithmic: multiplication is straight and the grid is squeezed. (s, n) = (i + j, ij): both fibers are straight lines, the diagonal folds onto the parabola s² = 4n, and steps along the additive fiber change n by +11, +9, +7, … Produced by `paper/fig/sekil_anlatim_uc_koordinat.py`.

![Figure 8](../fig/explainer-s-units-en.png)

*Figure 8.* Exponent coordinates for the numbers 2^a·3^b. Left: multiplication by 6 is the step (1, 1), and the Fermat quotient of 101 is a plane wave. Right: the only sums x + y = z without a common factor are 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 and 1 + 8 = 9 (thick); thin lines are the same sums multiplied by 6, 36, 216 and 1296. The script checks the list for a < 36, b < 24. Produced by `paper/fig/sekil_anlatim_s_birim.py`.

**Coarse statistics see a multiplicative structure, not the primes.** Several preregistered experiments asked whether a matrix or table built from the fibers carries an imprint of the actual primes.
None found one. The Hankel matrix of the primes, the symmetrised Dirichlet section of Λ, tables built from random Beurling primes and the Fermat quotients of prime pairs all look like their random models, apart from one marginal refutation (KS-33) and a small residual after matching (KS-30); the list is in the note on method.

What does see the zeros is of a different kind: the explicit formula and averages (Sections 3–5), the additive convolution operator whose spectrum is the singular series (KS-26), and the shift operator of the prime signal (KS-28). The identity of the primes lies in the fine structure of the table, below what simple spectral statistics resolve.

![Figure 9](../fig/explainer-fermat-quotient-en.png)

*Figure 9.* Fermat quotients q_p(i) = (i^(p−1) − 1)/p mod p. Left: i ≤ 120 against primes p ≤ 400; each row is a logarithm modulo p, and the rows together look like noise. Right: q_p(2)/p for p ≤ 4000, evenly spread, zero only at the Wieferich primes 1093 and 3511. The script checks q_p(ab) ≡ q_p(a) + q_p(b). Produced by `paper/fig/sekil_anlatim_fermat.py`.

**The missing dimension in one sentence.** Weil's proof needs two distinct objects on C × C, the diagonal and the graph of the Frobenius, and it counts their intersection. On the integers, Fermat's little theorem gives i^p ≡ i (mod p), so modulo p the Frobenius fixes every cell and its graph falls on the diagonal. What separates the two is the Fermat quotient (i^p − i)/p. This is Buium's p-derivative of Section 7, and it exists for one prime at a time. For each p it is a logarithm, q_p(ab) ≡ q_p(a) + q_p(b) (mod p), but the logarithms of different primes do not bind to one another. The repetition visible in the exponent charts is a third direction. It is the common factor of a sum, which is multiplication again (Figure 10). The missing dimension, stated in the terms of this paper, would be a second arithmetic direction, independent of multiplication, in which the logarithms of all primes become one object. This is the object that the programs mentioned in Section 7 look for. The table does not supply it. The table shows, by elementary means, that this is the point where every one of our attempts stops.

![Figure 10](../fig/explainer-s-unit-scale-en.png)

*Figure 10.* Left: for {2, 3} each sum is one of four types times a common factor 2^u·3^v, so the copies of Figure 8 fill a lattice; the repetition is periodic, not fractal. Right: dividing out the common factor puts every copy at one of a few points x/z on the line x/z + y/z = 1, for {2, 3} and for {2, 3, 5} (17 sums found up to 10⁹). Produced by `paper/fig/sekil_anlatim_s_birim_aileler.py`.

Giving that line a second axis, log z, opens each point back into a column of copies (Figure 11). Addition and multiplication then sit on separate axes, but unevenly. Up each column, multiplying by a common factor is a straight step and the values crowd together, the squeezed grid of the logarithmic chart. Across, there are only the few positions that addition allows, and their number stays finite however many primes are used. A second arithmetic direction of the kind described above would make the horizontal axis as full as the vertical one. Two counts measure the gap. With the first k primes, k = 2, …, 6, the number of sums without a common factor is 4, 17, 63, 190 and 545, unchanged when the bound on z is raised from 10¹⁰ to 10¹¹. The growth is concave: log N(k)/k runs 0.69, 0.94, 1.04, 1.05, 1.05, so the preregistered linear model was refuted, and on these five points each new prime adds a whole multiplicative axis but only about three times as many additive columns (experiment KS-36). Along the other direction, the Fermat quotients of 2 and of 3 across the 664 576 primes up to 10⁷ behave like independent uniform random walks: they do not accumulate, and the two columns are independent of each other (experiment KS-35).

![Figure 11](../fig/explainer-projective-log-en.png)

*Figure 11.* For {2, 3}: x/z across, log z up. Each copy of the four sums lies in one of a few vertical columns. The common factor grows up each column, where the points crowd together; the number of columns never grows. Produced by `paper/fig/sekil_anlatim_izdusum_log.py`.

Putting the ratio on a logarithmic scale as well, h = log(y/x), gives the plainest form of this section (Figure 12). Both axes then take the values u·log 2 + v·log 3, the squeezed grid of the logarithmic chart in both directions, and multiplication is a translation inside it. Addition becomes one fixed curve: x + y = z, divided by x, reads log(z/x) = log(1 + e^h). A solution is a grid point lying exactly on the curve. Since log 3 / log 2 is irrational the grid values are dense, and the curve passes very close to many grid points, but it hits only four. How closely such a curve can miss the grid is the subject of Baker's theory of linear forms in logarithms, the standard route to the finiteness of the S-unit equation; we mention it as a pointer and do not use it. In this chart the bending found in Section 1 is a single curve, log(1 + e^h).

![Figure 12](../fig/explainer-log-log-en.png)

*Figure 12.* Both axes logarithmic, for ratios built from 2 and 3 (\|u\|, \|v\| ≤ 12). Grey: the grid u·log 2 + v·log 3. Blue: the curve log(z/x) = log(1 + e^h), that is x + y = z. Red: the four exact hits 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 and 1 + 8 = 9, checked with exact fractions. Orange: the 8 near misses closer than 0.004 in this window. Produced by `paper/fig/sekil_anlatim_log_log.py`.

Following the curve further out (Figure 13) shows where the abc conjecture sits in this chart. For large h the curve approaches the diagonal log(z/x) = h, at distance log(1 + e^−h) ≈ e^−h, so a hit far out means that y and z are very close: 8 and 9, 2400 and 2401, 4374 and 4375. These are the triples of highest quality. With the primes 2, 3, 5 and 7 there are 63 hits up to z = 10¹⁰, the farthest at h = 8.38 (1 + 4374 = 4375, quality 1.568), and none beyond it in that range. Far out, the curve approaches the diagonal exponentially, while ratios built from a few primes approach 1 more slowly; Baker's theory makes the second statement precise. The empty far branch is that race, seen on a finite range. Distance is necessary for high quality but not sufficient: 3 + 125 = 128 reaches 1.43 at h = 3.73, because its radical is small.

![Figure 13](../fig/explainer-far-branch-en.png)

*Figure 13.* The far branch for {2, 3, 5, 7}, z ≤ 10¹⁰: all 63 exact hits, coloured by abc quality. Left: log(z/x) against h, with the diagonal. Right: the distance from the diagonal on a log scale, where the curve log(1 + e^−h) is nearly straight. Produced by `paper/fig/sekil_anlatim_uzak_kol.py`, which reuses the counting function of KS-36.

The same picture over 𝔽₂[t] shows what the derivative does (Figure 14, experiment KS-37). Take the first four irreducibles, t, t + 1, t² + t + 1 and t³ + t + 1, in the role of 2, 3, 5 and 7, and measure h by degree. The primitive solutions, those whose derivatives are not all zero, number 28 (ℤ has 63). All of them have quality below 1, and all of them lie at h ≤ 5, a bound set by the degrees in S, as Mason–Stothers requires. Every point farther out is a Frobenius copy (a, b, c)^(2^m): a square, whose derivative vanishes, and whose quality is 2^m times that of the original. Over 𝔽₂[t] the far branch is therefore closed by the derivative and reopened only by the Frobenius, which kills the derivative. Over ℤ there is neither: the branch is open, and no mechanism explains its hits. In the language of Section 7, this is the place where the missing dimension would act. The comparison is consistent with that reading; it does not show that such a dimension exists. A further check (KS-38) locates the wall: the substitution t ↦ 1/t exchanges the place at infinity with t, carries the 28 primitive solutions one to one onto those for the reciprocal polynomials with the same projective quality, and turns the far branch into t-adic closeness. Over 𝔽₂[t] the wall is Mason's inequality counting ∞ like any prime; over ℤ no symmetry moves the archimedean place, so a tool in the role of the derivative would have to count that place on an equal footing with the primes. Over ℤ itself, one statistic already treats it so. For each S-unit solution, take its proximity to each place: the power of p dividing xyz at a prime, the depth log(z/min(x, y)) along the far branch at ∞. The scale-free spread of these proximities falls on a straight line in log p across the first eight primes, and ∞ lands among the small primes, near 2 and 3 (KS-45, 3648 solutions up to 10⁹; the pattern was first seen after the run of KS-44 and then preregistered on new data). The prime 2 seemed to leave the line of the odd primes, but random coprime triples do the same: the spread behaves like 1/√p, which is curved in log p, so a straight line flags 2 even without S-units (KS-46). Subtracting such a baseline at every place, ∞ included, keeps ∞ among the small primes, but its exact position depends on the baseline chosen (KS-47, KS-48). The reason is plain: for random triples every place, ∞ included, measures closeness with the same exponential law, the Haar measure of its completion, and ∞ differs only in being continuous and starting at log 2 (KS-49). For the S-unit solutions the law is again common to all places, with about half the decay rate. This is one statistic, not a theorem, but it agrees with KS-38: the archimedean place behaves like a small prime.

![Figure 14](../fig/explainer-far-branch-z-f2-en.png)

*Figure 14.* The far branch over ℤ and over 𝔽₂[t], quality against h. Left: the 63 hits for {2, 3, 5, 7} up to 10¹⁰ (KS-36). Right: for {t, t + 1, t² + t + 1, t³ + t + 1} up to degree 24, the 28 primitive solutions (blue, all below quality 1) and the Frobenius copies (grey). Produced by `paper/fig/sekil_anlatim_z_f2.py`; the predictions were preregistered as KS-37.

**Holes, and nothing acting on them.** Topology offers one more reading of "the primes are gaps". Björner's complex Δ_n has the squarefree numbers up to n as its faces and the primes as its vertices; its Euler characteristic is the Mertens function, and it is a wedge of spheres whose k-dimensional holes are counted exactly by the odd squarefree b in (n/2, n] with k + 1 prime factors [Björner 2011, Thm 3.1]. Growing n, every hole is born at b and dies at 2b: in u = log n each lives exactly log 2 (Figure 15a; experiment KS-40, whose preregistered rule missed only the boundary bar of b = 1). Two consequences follow. Every operator compatible with the growth is triangular in the order of birth, with one free number per hole on its diagonal, so nothing in this structure forces the zeros as eigenvalues; and the only natural maps that leave it, multiplication by an odd prime p, are translations by log p, the shift operator of Section 3 again. Over a curve the same complex is built from squarefree divisors (Figure 15b; KS-41). Its holes carry the Frobenius eigenvalue α exactly through the point counts, but Frobenius fixes every closed point and so acts trivially on them. The holes count what the missing dimension produces; they are not that dimension.

![Figure 15](../fig/explainer-holes-en.png)

*Figure 15.* (a) Persistence bars of Björner's complex for odd squarefree b ≤ 150, in u = log n, coloured by dimension; the bars crossing the dashed line are the holes of Δ₁₀₀, and the arrow is multiplication by 3. (b) Over 𝔽₂, the number of degree-D points of two elliptic curves minus that of ℙ¹ (dots), against −(1/D) Σ μ(D/e)·2Re(αᵉ) (lines): equal at every D. Produced by `paper/fig/sekil_anlatim_delikler.py`; experiments KS-40 and KS-41.

**Where the positivity sits.** The last experiments ask what a second direction, in the sense of Section 7, would have to supply. Three demonstrations narrow it first. The two operations of the table generate the maps x ↦ ax + b. On ℤ/P, with the steps x ± 1, 2x, 3x and their inverses, the spectral gap of this walk falls like P^{−0.23} over the 642 primes between 101 and 5000: the group couples addition with multiplication, but it does not expand (experiment KS-51). Adding the inversion x ↦ −1/x turns the group into SL₂ and the line into ℙ¹, and the gap stops decaying (exponent −0.03; KS-52, a demonstration of a known contrast, whose preregistered thresholds failed on the slow convergence of one arm). Iterating the inversion gives continued fractions, and the transfer operator of the Gauss map has a Fredholm determinant that gives the Selberg zeta function of the modular surface [Mayer 1991; Lewis–Zagier 2001]. In our computation the determinant vanishes on the line Re s = ¼ at t = γ/2 for the first two zeros of ζ (KS-53), and on the line Re s = ½ at t = 9.53, where the first cusp form of the surface is expected (r₁ ≈ 9.5337, a value quoted from memory; KS-54). Each kind of zero is deep on its own line and shallow on the other. So the operator built from the table with j replaced by 1/j holds the cusp forms where a self-adjoint, positive structure puts them, and it has the zeros of ζ a quarter to the left, as scattering resonances. What is missing for the zeros of ζ is a positivity of that kind.

**The positivity, measured from the prime side.** Weil's criterion says what that positivity is [Weil 1952; Bombieri 2000]: the Riemann hypothesis holds exactly when the quadratic form of the explicit formula is non-negative. For a test function g supported in a window of length L in u = log x, the form is a sum of three kinds of terms, the pole, the archimedean place and the prime powers up to e^L, and it equals Σ_γ \|ĝ(γ)\|² when every γ is real. We built it from the prime side alone, with the primes to 10⁶ and frequencies up to 40, and checked it against the first 400 zeros (agreement to 5·10⁻⁵; experiment KS-55). With the true primes its smallest eigenvalue is zero to rounding at every L ≥ 2 (Figure 16a). Deleting one prime makes it negative as soon as the window reaches that prime: −0.57 for 2, −0.63 for 101, −0.09 for 10 007. Moving one zero off the line by δ lowers it by about δ²L³/6, so that δ = 0.001 is visible at L = log 10⁶. Twenty sets of Cramér random primes give −5 or lower from L = 8 on. Unlike the coarse statistics above, this one tells the true primes from random ones at once. That is Weil's theorem and not a finding: the true-prime arm only calibrates the instrument, and the measured quantities are the three magnitudes. Splitting the form by place (KS-56) shows a balance. On the 158 directions where the form vanishes, the archimedean term gives +0.77 per direction, the primes take away 0.83, and the pole supplies the rest (Figure 16c). On this statistic ∞ is not one of the primes: on the 19 remaining directions its share is about three times that of the largest single prime. Two of the five predictions failed there: the primes carry 59.5 % of those directions, where 65–95 % was predicted, and the pole 24 %, where under 5 % was predicted (Figure 16b).

![Figure 16](../fig/explainer-weil-form-en.png)

*Figure 16.* (a) The smallest eigenvalue of the Weil form built from the prime side, as −λ_min on a log scale against the window length L: the true primes (\|λ_min\|, at rounding level), one prime deleted, one zero moved off the line by δ, and twenty Cramér models. Dotted lines mark log 101 and log 10 007. (b) Shares of the primes, the pole and ∞ in the sum of the 19 eigenvalues above 10⁻⁶ at L = log 10⁶. (c) The mean of each term per direction on the other 158 directions. Produced by `paper/fig/sekil_anlatim_weil_formu.py` from the outputs of KS-55 and KS-56.

**The zeros, read from six primes.** The smallest eigenvalue carries more than its sign. Connes, Consani and Moscovici report that, on a short window, the eigenvector of the smallest eigenvalue of this form has a Fourier transform whose zeros approximate the zeros of ζ, from the Euler factors of a few primes [Connes–Consani–Moscovici 2025]. We reproduced this on our instrument (KS-57; all five predictions held). With L = log 14, so that only the primes up to 13 enter, and 120-digit arithmetic, the transform has exactly 13 sign changes below 60, at the 13 zeros of ζ there: the first to 4·10⁻⁴³, the thirteenth to 10⁻¹³ (Figure 17). No zero enters the construction. The smallest eigenvalue is 3.6·10⁻⁴⁷. With the prime 13 deleted the form is no longer positive and the errors rise to between 10⁻⁴ and 10⁻². Double precision keeps the zeros to 10⁻¹⁵ and adds four false ones.

![Figure 17](../fig/explainer-minimal-eigenvector-en.png)

*Figure 17.* (a) log₁₀ \|ĝ(t)\| for the minimal eigenvector of the Weil form at L = log 14, with the zeros of ζ in red; the zeros were not used. (b) Distance from each of the 13 zeros of ζ below 60 to the nearest zero of ĝ: 120 digits, double precision, and the control with the prime 13 deleted. Produced by `paper/fig/sekil_anlatim_minimal_ozvektor.py`, which recomputes the eigenvector of KS-57.

**Closing the cusp.** The other half is as cheap. The constant term of the Eisenstein series, a₀(y, s) = ξ(2s)·y^s + ξ(2s − 1)·y^{1−s}, is the function that vanishes when the cusp of the modular surface is closed at height y (we state this link from memory). Its zeros lie on Re s = ½ for every y ≥ 1, apart from at most two real ones [Lagarias–Suzuki 2006, who attribute the first result to Hejhal]. For y = 1, 2, 5 and 1 < t < 50 the count on the line equals the winding number (29, 40 and 54 zeros), and every zero slides down as y grows (experiment KS-58). These are not the zeros of ζ. At y = 1, however, they lie close to γ/2: the median distance is 0.059 of a gap, where unrelated points would give 0.25, and this refuted our prediction (Figure 18a). A second, preregistered look gave the reason (KS-59). At y = 1 the function on the line is Re ξ(1 + 2it), the average of ξ over the shifts +½ and −½ off the critical line. With a general shift a the distance falls to 0.004 at a = ⅛, and at a = ½ it rises with height, to 0.157 near the 10 000th zero (Figure 18b, c). Seen after the run, the distance grows like a², where the protocol had assumed proportionality. The cut-off puts its own zeros near those of ζ, less and less closely.

![Figure 18](../fig/explainer-shadow-en.png)

*Figure 18.* (a) Zeros on the line Re s = ½ for 5 < t < 32: γ/2 for the zeros of ζ, and the zeros of a₀(y, s) for y = 1, 2 and 5. (b) Median distance from the zeros of ζ to the zeros of Re ξ(½ + a + iτ), in units of the gap, against the shift a (first 29 zeros). (c) The same at a = ½ in three ranges of height; unrelated points give 0.25. Produced by `paper/fig/sekil_anlatim_golge.py` from the outputs of KS-58 and KS-59.

Both halves are thus available, separately. The zeros can be read from the form without locating any of them, and a self-adjoint closure does put zeros on the line. What is not available is one object that does both: a structure on which the form of the explicit formula is positive for a reason. None of these runs shows that such a structure is a surface. The form is positive for any system of zeros that lies on the line, so measuring it cannot tell a geometric origin from the bare fact; this objection was written down before the runs. In the terms of Section 7, the missing dimension has narrowed to that reason.

**The shadows, put together.** None of the experiments of this section touches the object that Section 7 asks for. Each one lights it from outside and records a trace. In one case the image is exact. If the zeros are on the critical line, the derivative of the phase of ξ(½ + a + iτ) is Σ_γ a/(a² + (τ − γ)²) plus a smooth term: the zeros, blurred by a Poisson kernel of width a. Looking from a distance a off the line is a blur of width a, and the a² law of KS-59 is its first term. The Euler product converges only for Re s > 1, so every instrument built from the primes looks from a distance of at least ½. Two things follow, and both were measured. The information is not lost but exponentially small: six primes give the first zero to 43 digits, through an eigenvalue of 3.6·10⁻⁴⁷ (KS-57). And the positivity is where the shadow is least sensitive: a zero moved off the line by 10⁻³ changes the form by 4·10⁻⁴ (KS-55).

| Where the light was held | The shadow | What it fixes about the object |
|---|---|---|
| The log axis (KS-28, KS-43) | The zeros in the spectrum of ψ | It carries a flow; the zeros are its frequencies, and the primes enter through their logarithms |
| The places (KS-38, KS-45–50) | ∞ among the small primes | It is seen from every prime and from ∞ in the same way |
| The shares of the form (KS-56) | ∞ supplies, the primes take away, the pole closes the balance | It has three layers: a smooth density, the primes, and the two terms of the pole |
| The group (KS-51, KS-52) | ax + b does not expand; with the inversion it does | Its symmetry is more than the two operations of the table |
| The modular surface (KS-53, KS-54) | The zeros of ζ as resonances on Re s = ¼ | It is not inside that surface, which sees it through its open end |
| The cut-off cusp (KS-58, KS-59) | A blurred shadow from distance ½ | Closing the surface does not capture it |
| The holes (KS-40, KS-41) | Counted; nothing acts on them | Something to count is not enough; an operator has to act |
| The minimal eigenvector (KS-57) | 13 zeros from the primes up to 13 | It is rigid: a few primes and ∞ fix its low frequencies |

Read together, the rows describe a space with a flow on which the primes appear through their logarithms; with three layers, two one-dimensional ends and a middle layer that carries the zeros; that counts ∞ on the same footing as the primes; and with an inner product on the middle layer that forces the frequencies to be real. This description is not ours. A flow whose trace formula is the explicit formula, a cohomology in which the zeros sit, and a positivity that would give the Riemann hypothesis are the stated aims of the programmes of Deninger [Deninger 1998] and of Connes and his coauthors [Connes 1998; Connes–Consani–Marcolli 2007], which we know from their abstracts. What the experiments add is a measured number beside each row. They also show which clause is unlit: seven of the eight rows bear on the flow, the layers and the places, and none on the inner product. Over a function field that clause comes from intersection numbers on C × C, and nothing measured here stands in for an intersection number. Every shadow in the table would also be the same for any function with an Euler product, a functional equation and zeros on a line, so the table says what the object would look like and not that it exists (the table, its sources and its discards are in `audit/kiyas-2026-12-13-golgeler.md`).

**Three kinds of light.** The shadows are not all of one kind. Visible light gives a silhouette, an X-ray gives projections through the inside, and magnetic resonance gives the frequencies at which a body rings; the rows sort the same way. The sign of the form (KS-55), its shares (KS-56) and the counts of primes and of zeros are silhouettes: they come out the same for every system of zeros on the line, and say where the object lies but not what it is made of. The minimal eigenvector (KS-57) is closer to an X-ray. The explicit formula sends one test function through and returns a sum over the zeros; each test function is one direction of view, and KS-57 gives back thirteen individual zeros without using any. The directions are limited, since the primes look from a distance of at least ½; the price is the 120 digits that run needed and the four false zeros of its double-precision arm. The log axis (KS-28, KS-43) and the modular surface (KS-53, KS-54) are resonance measurements, and here the reading is nearly literal: ψ(x) − x, taken as a signal in log x, has its spectral peaks at the zeros, and a wave sent into the cusp returns with the zeros of ζ as resonances on Re s = ¼. The image fails in two places. Imaging ends in a picture of what is where, and that picture is already complete in principle, because the explicit formula loses nothing; what is missing is not a sharper image but the structure that forces the positivity, the unlit clause above. And in real imaging the ray exists apart from the body, whereas the primes and the zeros are two writings of the same thing. This sorting is a reading, not a result; the rows of the table are not independent directions, and no reconstruction of the object from them is claimed.

**With the product removed.** The last remark about the shadows can be tested from the other side: keep the functional equation and take the Euler product away. The table defines a prime by a gap, not by divisibility, and being a gap is being irreducible (Section 2). In ℤ the two agree; in ℤ[√−5] they do not: 6 = 2·3 = (1 + √−5)(1 − √−5). The series that counts the elements of that ring by norm is F(s) = Σ′ (x² + 5y²)^{−s}, an Epstein zeta function. It has a functional equation of the same kind as ζ and no Euler product. It splits in two, F = A + B: A = ζ(s)·L(s, χ₋₂₀) counts the ideals of the ring, and B = L(s, χ₋₄)·L(s, χ₅) is the share of the second class. Each has an Euler product and their sum has none (we wrote the splitting from memory; the first gate of the run checked it against the lattice sum to 5·10⁻¹²). In the window 1 ≤ Im s ≤ 200 all 253 zeros of A and all 251 zeros of B are on the critical line; of the 253 zeros of F, 70 are off it, in 35 pairs (KS-60; Figure 19). The first is at 0.933 + 15.668i. This reproduces a known result: a zero off the line for this form is credited to Potter and Titchmarsh, and infinitely many zeros in Re s > 1 for forms with class number above 1 to Davenport and Heilbronn [Potter–Titchmarsh 1935; Davenport–Heilbronn 1936; we know both from papers that cite them]. One of four predictions failed: we had written that at least 80% of the zeros would stay on the line, and 72.3% did. No zero in the window has Re s > 1; the largest real part is 0.955. Counting the same ring by ideals keeps the zeros on the line, and counting it by elements does not. So a functional equation and the right density are not enough for the object the shadows describe; the product is the one thing this function lacks.

![Figure 19](../fig/explainer-euler-product-en.png)

*Figure 19.* (a) The zeros of F(s) = Σ′ (x² + 5y²)^{−s} in the window 1 ≤ Im s ≤ 200: the 183 on the line (ticks) and the 35 pairs off it (dots; each pair is symmetric about Re s = ½). (b) Zeros on and off the line in slices of ten. (c) The share of zeros on the line for A = ζ·L(χ₋₂₀), B = L(χ₋₄)·L(χ₅) and F = A + B. Produced from the outputs of KS-60 by `paper/fig/sekil_anlatim_euler_carpimi.py`.

**Passing through the arithmetic value.** The integers sit inside the reals, and the series can be written with a real parameter and moved through its arithmetic value. We tried two families. In the first the shape of the grid changes: F_c(s) = Σ′ (x² + c·y²)^{−s} keeps its functional equation for every real c > 0. In the window Im s ≤ 40, of the seventeen values of c tried, only 1, 2, 3, 4 and 7 have every zero on the line; the other twelve have between 4 and 12 zeros off it (KS-61; Figure 20a). These five are the values at which the form x² + c·y² is alone in its class (a classical list, given from memory); there the series is an Euler product, up to a scale and a finite factor at the prime 2. The dividing line is not unique factorization: ℤ[√−3] and ℤ[√−7] do not factor uniquely, and their zeros are on the line. Two predictions failed. We had written that the zeros would stay on the line between the small integers (c = 1.5, 2.5, 3.5); 6, 10 and 6 zeros leave. Followed in c, each of the three pairs of c = 5 is off the line on a finite interval (about 4.00–6.3, 4.45–5.15 and 4.97–5.45) and returns to it at both ends (Figure 20b). We had written that the first pair would return strictly between 4 and 5; it returns between 4.00 and 4.02, and the run does not separate that from 4. So 5 is not a special point for its own zeros; the special values are those where all the zeros return. Seen in the stored paths while drawing the figure: the second pair has Re s > 1 for 4.60 ≤ c ≤ 4.94 (at most 1.083); this was not preregistered.

In the second family the start of the sequence moves: ζ(s, a) = Σ_{n ≥ 0} (n + a)^{−s}, the Hurwitz zeta function. At a = 1 it is ζ; at a = ½ it is the odd numbers, (2^s − 1)·ζ(s). At other values the series does not come from a multiplication table: the numbers n + a are not closed under multiplication, even up to a scale. For fourteen values of a and Im s ≤ 60 (KS-62), no value other than ½ and 1 has a zero on the line (Figure 20c). At a = 0.999 the real part of the first zero is 0.00098365 away from the line; the first-order shift that follows from ∂ζ(s, a)/∂a = −s·ζ(s + 1, a), namely (a − 1)·ρ·ζ(ρ + 1)/ζ′(ρ), gives 0.00098358. Ten times further, at a = 0.99, the shift is 10.006 times as large. The mean distance of the zeros from the line along a = 0.9, 0.95, 0.99, 0.999 is 0.285, 0.181, 0.036, 0.0036. All four predictions held. The zeros arrive at 1 with a linear speed; the line is where they are at a = 1, not a place they settle towards. The known result of Davenport and Heilbronn for this family also shows: at a = 0.8 and 0.9 there are zeros with real part 1.11 and 1.09 (seen after the run).

In both families the parameter values with every zero on the line are the values at which the series is an Euler product, and in both they are isolated: the real parameter approaches the arithmetic value smoothly, and the zeros sit on the line only at that value. The windows are finite (heights 40 and 60).

![Figure 20](../fig/explainer-arithmetic-value-en.png)

*Figure 20.* (a) The number of zeros off the line for F_c(s) = Σ′ (x² + c·y²)^{−s} in the window 1 ≤ Im s ≤ 40, at seventeen values of c; green: none. (b) The real parts of the three off-line pairs of c = 5, followed in c; each loop is one pair, and the dashed line is c = 4. (c) The zeros of the Hurwitz zeta function for a = 1, 0.99, 0.9 and 0.8. Produced from the outputs of KS-61 and KS-62 by `paper/fig/sekil_anlatim_euler_carpimi.py`.

**The width of the quiet values.** We looked on both sides of the five values at five distances between 0.001 and 0.1 (KS-63; Figure 21a). The expectation was this: a simple zero on the line cannot leave it alone, zeros leave in pairs through a double zero; so in a finite window the quiet set should be an interval, with its width set by the closest pair on the line at that value. On seven of the nine sides it is: the half-width is at least 0.01 above 1, above 2 and on both sides of 7; between 0.003 and 0.01 below 2 and below 4; between 0.001 and 0.003 below 3. Above 3 and above 4 no interval was found: at c = 3.001 two pairs are off the line, and at c = 4.001 one. Two of five predictions failed. This is one; the other is that below 2 a pair has left by 0.01, although at c = 2 the two closest zeros on the line are 0.35 apart. So the width is set not only by the gap but by how fast the zeros move with c. After the run, an extrapolation from two points puts the departures near 4.0007 and 3.0001; the run does not tell a very short interval from a pair that leaves exactly at 3. A literature search made afterwards showed that most of this picture is known. McPhedran shows for the same sum that zeros leave the line in pairs, through a point where the derivative vanishes, and gives the transition above 4 to ten digits: between 4.0007109410 and 4.0007109411, at a height between 16.34 and 16.38 [McPhedran 2016]; our extrapolation (4.0007, height 16.36) agrees with it. Bétermin, Šamaj and Travěnec scan the same family up to height 21, define the "edge" points where two zeros on the line merge, give the square-root law beside them, and report that no curve of off-line zeros crosses the values 1, 2, 3, 4, 7 [Bétermin–Šamaj–Travěnec 2021]. As far as we read, neither gives the widths of the quiet intervals on the two sides of these five values; the part that may be ours is the table of nine sides. We know these two sources from HTML text extracted by a tool; about two thirds of the second was read only in summary.

**The ladder, at three windows.** The reading of the minimal eigenvector had been made at one window (L = log 14). We ran two more, with the predictions drawn from the first (KS-64; Figure 21b, c). At L = log 6 only 2, 3 and 5 enter the form; at L = log 30 the primes up to 29. At all three windows exactly 14 eigenvalues are above 0.5 and the rest are small: the band holds 13 zeros, and the number of small directions is the dimension minus 14. The smallest eigenvalue is 2·10⁻²² and 2·10⁻⁷⁰; the estimate carried over from the first window was 10⁻¹⁸ and 10⁻⁷¹. The error on the first zero is 7·10⁻¹⁹ and 6·10⁻⁶⁶. From zero to zero the error grows along a ladder that steepens with the window: 1.37, 2.33 and 3.20 decades per zero. Two of six predictions failed at the short window: the ladder is not exactly geometric there (R² = 0.965 against a threshold of 0.97), and with three primes the last two of thirteen zeros are off by 3·10⁻³ and 4·10⁻². Two of these measurements are instances of known results. That the transform has exactly 13 sign changes in the band is an instance of a theorem that all zeros of the transform of the minimal eigenvector are real [Connes–van Suijlekom 2025]. The fall of the smallest value with the window has also been studied: Zhu gives, with no band limit, certified lower and upper bounds for the smallest value on a window, and an empirical law carrying the Landau–Widom constant of prolate theory [Zhu 2026]. His L is half of ours. Compared with his table (after the run): at L = log 6 our value 2.0·10⁻²² is within about a factor of two of his upper bound 5.9·10⁻²³ for the same window. At L = log 14 and log 30 our values are far above his (10⁻⁴⁷ against about 10⁻⁶⁴; 10⁻⁷⁰ against about 10⁻¹⁵³, interpolating in his table). The reason is our band: Zhu gives the resolution limit of a window as T* = 2πe^{2L}, which is 38, 88 and 188 at the three windows; our band stops at 60, so it covers the first window only. We tested this reading with a preregistered run (KS-65): at L = log 14, widening the band from 60 to 150 brings the smallest value from 10⁻⁴⁷ down to 4.5·10⁻⁶⁴, where the table would put it, and the number of large eigenvalues rises from 14 to 51. Two of the four predictions were refuted: the value has not yet converged at 150 (it fell 2.7 more decades in the last step), so no number-by-number comparison can be made at this window; and the rule "zeros in the band plus one" does not hold. In a second run with the band widened to 250 (KS-66) the value settles: it changes by only a tenth of a decade from 200 to 250 and is 1.6·10⁻⁶⁴, about half of the 2.9·10⁻⁶⁴ interpolated from the table. Two of our predictions were refuted here too: our extrapolation from three steps predicted two more decades of fall, and the fall stopped. The number of eigenvalues that are not large is 14 at every band from 120 to 250. So "14 large eigenvalues" and "3.5 decades per direction" are properties of the band limit at 60, not of the window. Zhu also documents that double precision produces spurious negative eigenvalues in this computation; the four false zeros in the double-precision arm of KS-57 are the same trap. We read the abstracts and introductions of these sources, and Table 3 of Zhu; we did not read the proofs.

![Figure 21](../fig/explainer-quiet-ladder-en.png)

*Figure 21.* (a) The number of zeros off the line in the window 1 ≤ Im s ≤ 40, on both sides of c = 1, 2, 3, 4, 7 at five distances; green: none. (b) The error in reading each of the 13 zeros of ζ below 60, at three windows; the dashed line is 10⁻³. (c) The eigenvalues of the form at the same three windows; the green band holds the 14 eigenvalues above 0.5. Produced from the outputs of KS-57, KS-63 and KS-64 by `paper/fig/sekil_anlatim_sartname.py`.

**Working backward.** The structure being looked for is not known; but what it would have to satisfy if it existed can be written down, and the list can be used to rule candidates out. The move is not new: Weil's criterion, Grothendieck's standard conjectures and the programmes named above are set up this way. A *reason* for positivity means writing the form as a squared length: a map T from test functions into a space with a length, with form(g) = ‖T g‖². For a curve the reason is the intersection numbers on C × C. For a single place it is also known: in a window too short for any prime to enter, the form is positive with no hypothesis [Yoshida 1992], and for the archimedean place there is, in its authors' words, a potential conceptual reason, the scaling action on Sonin's space [Connes–Consani 2020]; its extension to finitely many places is in [Connes–Consani–Moscovici 2023]. For all places it is open. The list that comes out of the experiments is:

| | A candidate must | Source |
|---|---|---|
| S1 | give the explicit formula: the primes by log p, the two terms of the pole, the archimedean term | theorem |
| S2 | give the form as a squared length, for a reason that does not use the zeros | Weil's criterion |
| S3 | use the Euler product; a functional equation and the right density are not enough | KS-60, KS-61, KS-62 |
| S4 | break when a single prime is removed | KS-55 |
| S5 | count ∞ on the same footing as the primes | KS-45 to KS-50, KS-56 |
| S6 | carry an operator, not only a count | KS-40, KS-41 |
| S7 | not be the modular surface closed at a height | KS-53, KS-54, KS-58, KS-59 |
| S8 | on a band-limited window, give the count measured here (a calibration of the instrument, not a property of the structure) | KS-57, KS-64 |
| S9 | reduce, for a curve, to the intersection form on C × C | theorem (from memory) |

Every candidate built in this work fails a clause (Figure 22). The limit of the list has to be stated too: every clause but S2 follows from the zeros being on the line together with known theorems. A candidate that passed the other eight would have shown nothing about S2; the list says what the structure *cannot* be, not that it exists. Zhu also argues that the positivity route cannot reach the Riemann hypothesis unassisted, because the frequency threshold it requires grows doubly exponentially [Zhu 2026]; we are in no position to assess that argument. The list, its sources and the untested candidates are in `audit/kiyas-2026-12-13-sartname.md`.

![Figure 22](../fig/explainer-specification-en.png)

*Figure 22.* The nine clauses of the specification and six candidates. Red: the clause the candidate fails. Dark red: with random primes the form was measured negative. Hatched: the two clauses that the instruments of this work cannot test. Produced by `paper/fig/sekil_anlatim_sartname.py`.

**The later runs on the ladder (added 2026-12-16).** Four runs made after this section was written (KS-93 to KS-96) and the reading that went with them can be placed on the ladder of Section 8. None of them climbs it.

| Rung | What fell there | What it added |
|---|---|---|
| Product | Gaps in the table of any sequence (KS-94); systems of real generators read with a tolerance (KS-95); the statements that could be proved (KS-96) | An axis beside the rung: not whether an element is a gap, but how much disturbance the verdict survives. The definition never uses the integers; what the integers have is rigid spacing |
| Phase | nothing | |
| Zero statistics, zero set | Reading on Beurling systems | The place of the zeros does not follow from multiplicative structure: the analogue of the Riemann hypothesis holds for some systems of real generators and fails for others [Broucke–Debruyne–Révész 2023, introduction, reporting Diamond, Montgomery and Vorhauer and Zhang] |
| Operator | KS-93; reading of Connes and Consani | The Weil form is this rung's instrument. Most of what Section 9 measured with it reproduces published results (`audit/prior-art-2026-12-16.md`, sections C and D). The row "the multiplicative operator is not known" stands |
| Family, Langlands | nothing | |

*The two fibers again.* The gap definition lives wholly on the multiplicative fiber: in the sequence 1, 5, 9, … the composite 9 is a gap and behaves as the primes do (KS-94). What sets the integers apart is on the additive side. Whether the generators of a real system can be read exactly depends on the differences between its elements (KS-95), and whether a system other than the integers can have those differences bounded below and above is an open question of Lagarias, with a conjecture of Ruzsa [Ruzsa 2023]. That question asks whether multiplication and addition can be rigid in the same set.

*An inequality with ½ in it.* For a system of real generators let α be the best exponent in the count of its primes, ψ(x) = x + O(x^(α+ε)), and β the best in the count of its integers, N(x) = ax + O(x^(β+ε)). Hilberdink showed max(α, β) ≥ ½ for every system, and with γ the exponent of the Möbius sum the two largest of α, β, γ are equal and at least ½ [Neamah–Hilberdink 2019; Broucke–Debruyne–Révész 2023, which calls the first a kind of uncertainty principle]. For the integers β = 0, and the Riemann hypothesis is α = ½: the integers are counted as regularly as can be, and their primes as regularly as the inequality then allows. We read this as the counting form of the tension between the two fibers that Section 7 describes. That reading is ours; the papers do not make it, and we read only their introductions.

*Two properties that are not the same.* Replacing the prime 2 by a real number multiplies ζ(s) by a factor whose zeros and poles lie on Re s = 0; the zeros in the strip stay where they are. The same replacement destroys exact reading with a tolerance (KS-95: elements 5·10⁻⁷ apart, 0.9 % of the primes misread). So exact readability, a matter of the smallest differences, is not tied to the place of the zeros, a matter of the counts. The computation is two lines, ours, and not checked by anyone.

*Against KS-31.* KS-31 also built tables from Beurling systems, and the two runs do not overlap. There the pseudo-primes were random integers (each m kept with probability 1/log m), products were kept as distinct elements even when numerically equal, and the question was whether a spectral statistic of the symmetrised section could tell the true primes from the false; it could not (0.503 against 0.409 to 0.518 in twenty tables). KS-31 concluded that picking out the primes of ℤ inside the class "needs a finer instrument". KS-95 took real generators, identified numerically equal products as a table does, and asked whether the table can tell generators from products. The spacing of the elements is one such finer instrument, for that second question; nothing here shows it bears on the first. This comparison was made after both runs.

**The map, completed.** Sections 8 and 9 add the last two rows to the map of Section 7. In the last chart the reason the hard problems are hard has become a picture: multiplication is a grid, addition is one curve, and the two meet only finitely often. That is the whole map; the open problems are the places where it has no road.

## A note on method (draft)

The computations behind this article were preregistered: predictions, thresholds and refutation conditions were written before each run, and refuted hypotheses were kept. The protocols, code and results are in the accompanying repository, bound by hashes. The derivations, code and audit were carried out with the assistance of an AI model (Claude, Anthropic); the questions, the direction and the responsibility for every statement are the author's. The literature search corrected two claims of novelty made during the work: the additivity defect of Section 6 turned out to be a naive, fixed-derivative version of Pasten's question, and Pasten derivations had already been computed by Laniewski and Müller. Both corrections are kept in the repository.

**The experiments behind Section 9.**
- The Hankel matrix 1_{a+b prime} has Poisson-like spacings, like Cramér models (KS-27).
- The symmetrised Dirichlet section of Λ first deviated from its control (z = 2.6, KS-29). Matched controls showed that repeated weights were a confound; a residual z = 1.8 remains, below 2σ, with no threshold set for it (KS-30).
- Tables built from random Beurling primes cannot be told apart from the true one (KS-31). A second, matched scheme failed its gate twice and gave no verdict (KS-32).
- Perturbing only the large primes refuted its base rate, marginally (z = 2.92); the run with the smaller cutoff failed its gate. That degenerate eigenvalues split under the perturbation is a reading made after the run (KS-33).
- The Fermat quotients q_p(ℓ) and q_ℓ(p) of 91 806 prime pairs are independent (KS-34). Those of 2 and of 3 across the 664 576 primes up to 10⁷ behave like independent uniform random walks (KS-35).
- The coprime sums x + y = z among products of the first k primes number 4, 17, 63, 190 and 545 for k = 2, …, 6, unchanged from bound 10¹⁰ to 10¹¹. The preregistered slope bound held and the linear model was refuted: the growth is concave (KS-36).
- Moitra's separation bound orders which zero pairs the matrix pencil of Section 3 splits, but is not a hard threshold; the 0.025 error on γ₄ in KS-28 stays near 0.02 whatever the window or model order (KS-39, both seeds refuted).
- Björner's complex: every persistence bar is [b, 2b); the preregistered rule missed only the bar of b = 1 (KS-40). Over 𝔽₂[t] and two elliptic curves the same complex is shifted, and its Betti numbers carry α through the point counts (KS-41).
- The zero subspace of the pencil stays fixed from 10⁵ to 10⁸ while that of Cramér's random primes moves four to six times more (KS-43; a first, rank-based instrument gave no verdict, KS-42). Proximities to the places of S-unit solutions are not interchangeable over ℤ (KS-44); on new data ∞ falls among the small primes (KS-45). That 2 appeared to leave the line of the odd primes is explained by the curvature of the random-triple baseline (KS-46); with such a baseline removed at every place, ∞ stays among the small primes, at a position that depends on the baseline (KS-47, KS-48); every place, ∞ included, follows one exponential law for random triples (KS-49).
- For S-unit solutions the common exponential tail has a slope near −½ at every place, ∞ included, with 6 to 8 primes; the value drifts as primes are added and is not claimed as a constant (KS-50).
- The walk of x ↦ ax + b on ℤ/P has a spectral gap that decays like P^{−0.23}; one regression criterion was refuted by its own design (KS-51). With the inversion added the gap levels off; the thresholds failed on the slow convergence of one arm (KS-52).
- The transfer operator of the Gauss map gives Wirsing's constant to 3·10⁻¹² and determinant minima at 7.06 and 10.52 on Re s = ¼ (KS-53). The cusp-form zero at 9.53 on Re s = ½ held; the clause "no dip at the Riemann positions" was refuted by a shallow shadow at 7.05 (KS-54).
- The Weil form from the prime side: the gate and all nine predictions held (KS-55). Its shares by place: three predictions held and two were refuted (KS-56).
- The minimal eigenvector, a reproduction: five of five held (KS-57). The cut-off cusp: three held, and "unrelated to γ/2" was refuted at y = 1 (KS-58). The second look held on all three counts; its estimate assumed a proportional law where the data show a quadratic one (KS-59).
- The series of x² + 5y², a reproduction: 70 of 253 zeros off the line; three of four predictions held, and "at least 80% on the line" was refuted (KS-60; one verdict line of the script was wrong and was corrected in a separate commit). x² + c·y² at seventeen values of c: every zero on the line only at 1, 2, 3, 4, 7; two of five predictions refuted (KS-61). The Hurwitz zeta function at fourteen values of a: four of four held (KS-62).
- Around the quiet values: an interval on seven of nine sides; none found above 3 and above 4; two of five predictions refuted (KS-63). The ladder at two new windows: the count and the size held; two of six predictions refuted at log 6 (KS-64). One sentence of the KS-57 results file miscounted ("fourteen small eigenvalues"; the stored list has thirteen); corrected in the KS-64 protocol.

## References

- V. Ramaswami Aiyar, Sundaram's sieve for prime numbers, *The Mathematics Student* 2 (1934), no. 2, 73.
- E. J. Barbeau, Remarks on an arithmetic derivative, *Canad. Math. Bull.* 4 (1961), 117–122.
- M. V. Berry and J. P. Keating, The Riemann zeros and eigenvalue asymptotics, *SIAM Rev.* 41 (1999), 236–266.
- E. B. Bogomolny and J. P. Keating, Gutzwiller's trace formula and spectral statistics: beyond the diagonal approximation, *Phys. Rev. Lett.* 77 (1996), 1472–1475.
- L. Bétermin, L. Šamaj and I. Travěnec, Interplay between critical and off-critical zeros of two-dimensional Epstein zeta functions, arXiv:2110.09368 (2021).
- E. Bombieri, Remarks on Weil's quadratic functional in the theory of prime numbers, I, *Atti Accad. Naz. Lincei Rend. Lincei Mat. Appl.* 11 (2000), 183–233.
- F. Broucke, G. Debruyne and Sz. Gy. Révész, Some examples of well-behaved Beurling number systems, arXiv:2309.01567 (2023); introduction read.
- A. Buium, *Arithmetic Differential Equations*, Mathematical Surveys and Monographs 118, American Mathematical Society, 2005.
- A. Björner, A cell complex in number theory, *Adv. in Appl. Math.* (online 2010), doi:10.1016/j.aam.2010.09.007; arXiv:1101.5704.
- P. L. Chebyshev, Mémoire sur les nombres premiers, *J. Math. Pures Appl.* (1) 17 (1852), 366–390.
- J.-R. Chen, On the representation of a larger even integer as the sum of a prime and the product of at most two primes, *Sci. Sinica* 16 (1973), 157–176.
- A. Connes, Trace formula in noncommutative geometry and the zeros of the Riemann zeta function, arXiv:math/9811068 (1998).
- A. Connes and C. Consani, Geometry of the arithmetic site, *Adv. Math.* 291 (2016), 274–329.
- A. Connes and C. Consani, Weil positivity and trace formula, the archimedean place, arXiv:2006.13771 (2020).
- A. Connes, C. Consani and M. Marcolli, The Weil proof and the geometry of the adèles class space, arXiv:math/0703392 (2007).
- A. Connes, C. Consani and H. Moscovici, Zeta zeros and prolate wave operators, arXiv:2310.18423 (2023).
- A. Connes, C. Consani and H. Moscovici, Zeta spectral triples, arXiv:2511.22755 (2025), not peer reviewed.
- A. Deitmar, Schemes over 𝔽₁, in *Number Fields and Function Fields — Two Parallel Worlds*, Progr. Math. 239, Birkhäuser, 2005, 87–100.
- A. Connes and W. D. van Suijlekom, Quadratic forms, real zeros and echoes of the spectral action, arXiv:2511.23257 (2025).
- H. Davenport and H. Heilbronn, On the zeros of certain Dirichlet series, *J. London Math. Soc.* 11 (1936), 181–185 and 307–312.
- P. Deligne, La conjecture de Weil. II, *Publ. Math. IHÉS* 52 (1980), 137–252.
- C. Deninger, Some analogies between number theory and dynamical systems on foliated spaces, *Doc. Math.* Extra Vol. ICM I (1998), 163–186.
- P. G. L. Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abh. Königl. Preuss. Akad. Wiss. Berlin* (1849), 69 ff.
- V. G. Drinfeld, Elliptic modules, *Math. USSR Sb.* 23 (1974), 561–592.
- V. G. Drinfeld, Moduli varieties of F-sheaves, *Funct. Anal. Appl.* 21 (1987), 107–122.
- P. Erdős, Beweis eines Satzes von Tschebyschef, *Acta Sci. Math. (Szeged)* 5 (1930–1932), 194–198.
- P. Erdős, An asymptotic inequality in the theory of numbers (in Russian), *Vestnik Leningrad. Univ.* 15 (1960), no. 13, 41–49.
- P. Erdős, Some remarks on number theory (in Hebrew), *Riveon Lematematika* 9 (1955), 45–48.
- P. Erdős and E. Szemerédi, On sums and products of integers, in *Studies in Pure Mathematics*, Birkhäuser, 1983, 213–218.
- K. Ford, The distribution of integers with a divisor in a given interval, *Ann. of Math.* (2) 168 (2008), 367–433.
- A. Fujii, An additive problem of prime numbers, *Acta Arith.* 58 (1991), 173–179.
- A. Geroldinger and F. Halter-Koch, *Non-Unique Factorizations: Algebraic, Combinatorial and Analytic Theory*, Pure and Applied Mathematics 278, Chapman & Hall/CRC, 2006.
- J. W. L. Glaisher, On the sums of the inverse powers of the prime numbers, *Quart. J. Pure Appl. Math.* 25 (1891), 347–362.
- D. A. Goldston and H. L. Montgomery, Pair correlation of zeros and primes in short intervals, in *Analytic Number Theory and Diophantine Problems*, Progr. Math., Birkhäuser, 1987, 183–203.
- O. Gorodetsky, K. Matomäki, M. Radziwiłł and B. Rodgers, On the variance of squarefree integers in short intervals and arithmetic progressions, *Geom. Funct. Anal.* 31 (2021), 111–149; arXiv:2006.04060.
- X. Gourdon, The 10¹³ first zeros of the Riemann zeta function, and zeros computation at very large height, preprint, 2004, http://numbers.computation.free.fr/Constants/Miscellaneous/zetazeros1e13-1e24.pdf
- J. Hadamard, Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques, *Bull. Soc. Math. France* 24 (1896), 199–220.
- G. H. Hardy and J. E. Littlewood, Some problems of 'Partitio numerorum' III: On the expression of a number as a sum of primes, *Acta Math.* 44 (1923), 1–70.
- H. A. Helfgott, The ternary Goldbach conjecture is true, arXiv:1312.7748 (2013).
- N. M. Katz and P. Sarnak, Zeroes of zeta functions and symmetry, *Bull. Amer. Math. Soc.* 36 (1999), 1–26.
- N. V. Kuznetsov, Petersson's conjecture for cusp forms of weight zero and Linnik's conjecture. Sums of Kloosterman sums, *Math. USSR-Sb.* 39 (1981), 299–342.
- Laurent Lafforgue, Chtoucas de Drinfeld et correspondance de Langlands, *Invent. Math.* 147 (2002), 1–241.
- Vincent Lafforgue, Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale, *J. Amer. Math. Soc.* 31 (2018), 719–891.
- J. C. Lagarias and M. Suzuki, The Riemann hypothesis for certain integrals of Eisenstein series, *J. Number Theory* 118 (2006), 98–122; arXiv:math/0412039.
- R. Laniewski and K. Müller, Pasten's arithmetic derivatives and the decomposition into gains, arXiv:2610.26490 (2026), not peer reviewed.
- J. Lewis and D. Zagier, Period functions for Maass wave forms. I, *Ann. of Math.* 153 (2001), 191–258.
- O. Lorscheid, The geometry of blueprints. Part I: Algebraic background and scheme theory, *Adv. Math.* 229 (2012), 1804–1846.
- H. von Mangoldt, Zu Riemanns Abhandlung „Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse“, *J. Reine Angew. Math.* 114 (1895), 255–305.
- Yu. I. Manin, Lectures on zeta functions and motives (according to Deninger and Kurokawa), *Astérisque* 228 (1995), 121–163.
- R. C. Mason, *Diophantine Equations over Function Fields*, London Math. Soc. Lecture Note Series 96, Cambridge University Press, 1984, doi:10.1017/CBO9780511752490.
- D. W. Masser, Open problems, in W. W. L. Chen (ed.), *Proceedings of the Symposium on Analytic Number Theory*, Imperial College, London, 1985.
- D. H. Mayer, The thermodynamic formalism approach to Selberg's zeta function for PSL(2, ℤ), *Bull. Amer. Math. Soc.* 25 (1991), 55–60.
- H. L. Montgomery, The pair correlation of zeros of the zeta function, in *Analytic Number Theory*, Proc. Sympos. Pure Math. 24, Amer. Math. Soc., 1973, 181–193.
- A. A. Neamah and T. W. Hilberdink, The average order of the Möbius function for Beurling primes, arXiv:1901.06866 (2019); introduction read.
- A. M. Odlyzko, On the distribution of spacings between zeros of the zeta function, *Math. Comp.* 48 (1987), 273–308.
- J. Oesterlé, Nouvelles approches du « théorème » de Fermat, *Séminaire Bourbaki* exp. 694, *Astérisque* 161–162 (1988), 165–186.
- T. Oliveira e Silva, S. Herzog and S. Pardi, Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸, *Math. Comp.* 83 (2014), 2033–2060.
- H. Pasten, Arithmetic derivatives through geometry of numbers, *Canad. Math. Bull.* 65 (2022), no. 4, 906–923; arXiv:2106.16165.
- R. C. McPhedran, Zeros of lattice sums: 1. Zeros off the critical line, arXiv:1601.01724 (2016), not peer reviewed.
- H. S. A. Potter and E. C. Titchmarsh, The zeros of Epstein's zeta-functions, *Proc. London Math. Soc.* (2) 39 (1935), 372–384.
- B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsber. Königl. Preuss. Akad. Wiss. Berlin*, November 1859.
- I. Z. Ruzsa, Beurling integers with lacunarity, arXiv:2311.11127 (2023); read through the statements of the theorems for KS-95.
- N. Snyder, An alternate proof of Mason's theorem, *Elem. Math.* 55 (2000), 93–94.
- W. W. Stothers, Polynomial identities and Hauptmoduln, *Quart. J. Math. Oxford* (2) 32 (1981), 349–370, doi:10.1093/qmath/32.3.349.
- G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Graduate Studies in Mathematics 163, AMS, 2015.
- J. Tits, Sur les analogues algébriques des groupes semi-simples complexes, in *Colloque d'algèbre supérieure*, Bruxelles 1956, Centre Belge de Recherches Mathématiques, Louvain, 1957.
- V. Ufnarovski and B. Åhlander, How to differentiate a number, *J. Integer Seq.* 6 (2003), Article 03.3.4.
- C.-J. de la Vallée Poussin, Recherches analytiques sur la théorie des nombres premiers, *Ann. Soc. Sci. Bruxelles* 20 (1896), 183–256 and 281–397.
- I. M. Vinogradov, Representation of an odd number as a sum of three primes, *Comptes Rendus (Doklady) de l'Académie des Sciences de l'URSS* (1937).
- A. Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent*, Hermann, Paris, 1948.
- A. Weil, Sur les « formules explicites » de la théorie des nombres premiers, *Comm. Sém. Math. Univ. Lund*, tome supplémentaire (1952), 252–265.
- H. Yoshida, On Hermitian forms attached to zeta functions, in *Zeta Functions in Geometry*, Adv. Stud. Pure Math. 21 (1992), 281–325.
- X. Zhu, Weil positivity in compact windows: a finite reduction, certified two-sided bounds, and a Landau–Widom decay law, arXiv:2608.24827 (2026), not peer reviewed.

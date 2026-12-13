---
layout: paper
lang: en
other: ../tr/anlatim.html
title: "What the multiplication table says about primes"
description: "A reader's explainer for Two Fibers of the Multiplication Table: questions, badges, the road and its ideas."
---

# What the multiplication table says about primes

*A reader's explainer. The paper itself: [Two Fibers of the Multiplication Table](two-fibers.html). This page is not a proof and claims no new result; every step says, with a badge, what kind of knowledge it states.*

## Two ways to read this page

**Fast:** read the table "The road, and the six ideas on it" at the bottom, then try "Check yourself". Ten minutes.

**Slow:** read the steps in order. Each opens with a question, works a small example, and says which section of the paper has the details.

## Before you start: three ideas

**1 · The multiplication table.** Write 1, 2, 3, … along the top and down the side, and put ij in cell (i, j). Everyone has seen it. The whole paper is about this one object.

**2 · Two fibers.** Cells carrying the same value form a *multiplicative fiber*: the cells with ij = 12 are (1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1). Cells on the same anti-diagonal form an *additive fiber*: the cells with i + j = 14. The two operations of the integers are two families of curves in the table.

**3 · The logarithm.** log(ij) = log i + log j. Place the rows and columns at logarithmic positions and the multiplicative fibers become straight lines: the multiplication table becomes an addition table. But then the additive fibers bend. No coordinate makes both operations translations at once; the whole paper is consequences of that sentence. (As curves both fibers can be straightened, by using (i + j, ij) as coordinates; but then the cells stop forming a grid, and the bending reappears in which points exist.)

![Figure 1b (from the paper)](../fig/figure1b-en.png)

*Figure 1b (from the paper). The table in logarithmic coordinates: the red multiplicative fiber ij = 12 is a straight line, the blue additive fiber i + j = 14 is bent.*

![Figure A](../fig/explainer-three-coordinates-en.png)

*Figure A. The same table in three coordinates. Ordinary: the grid is even and the additive fiber is straight. Logarithmic: the multiplicative fiber is straight, the additive one bends and the grid is squeezed. In (s, n) = (i + j, ij) both fibers are straight, but the cells no longer form a grid: the diagonal folds onto the parabola s² = 4n, and one step along the additive fiber changes n by +11, +9, +7, … depending on where one stands. The bending has moved from the curves into the points.*

## How to read the badges

- <span class="badge thm">theorem</span> A proved result with a source, cited in the paper.
- <span class="badge calc">computation</span> A preregistered computation in the repository (KS-xx). It says what was seen on a finite range; it is not a proof.
- <span class="badge heur">heuristic</span> An intuition or a heuristic derivation. It points the way; it does not prove.
- <span class="badge conj">conjecture</span> An open problem, believed true, unproved.
- <span class="badge ex">example</span> A small example chosen for this page; not a claim of the paper.

## 1 · Where are the primes in the table?

<span class="badge ex">example</span> <span class="badge thm">theorem</span>

Delete the first row and column, so that 1 can no longer be a factor. In the table from 2 to 16, 12 appears four times (2·6, 3·4, 4·3, 6·2). 7 never appears. Not appearing in this table means having no factorization into two factors: **the primes are the gaps of the table.** The sieve of Eratosthenes is exactly this: deleting the multiples of i is deleting row i of the table.

![Figure 1 (from the paper)](../fig/figure1-en.png)

*Figure 1 (from the paper). The table from 2 to 16: red cells are the multiplicative fiber of 12, blue cells the additive fiber i + j = 14, the green curve the hyperbola ij = 30. The strip below shows the numbers that never appear in the table, the primes.*

Details: paper §1 and §2 (Sundaram's sieve; irreducible versus prime).

## 2 · How small and how divisible can a number be at once?

<span class="badge ex">example</span> <span class="badge thm">theorem</span> <span class="badge calc">computation</span>

A nonzero number divisible by 2, 3 and 5 is at least 30. In general, if distinct primes p₁, …, p_k divide N, then p₁⋯p_k ≤ \|N\|; taking logarithms,

log p₁ + … + log p_k ≤ log \|N\|.

The left side is *divisibility*, the multiplicative fiber; the right side is *size*, the position of N on the line. Two kinds of information meet. In Erdős's form: every prime in (n, 2n] divides C(2n, n), and C(2n, n) < 4ⁿ, so the sum of the logs of those primes is less than n log 4. This is the core of Chebyshev's upper bound for the primes. In the repository, KS-09 checked it in exact integers for n ≤ 2000.

![Figure B](../fig/explainer-divisibility-en.png)

*Figure B. Green: log of the product of the primes in (n, 2n]. Blue: log C(2n, n). Red: n log 4. Green staying below blue is divisibility; blue staying below red is size; together they bound the primes from above. The comparisons are made in exact integers. Produced by `paper/fig/sekil_anlatim_bolunebilirlik.py`.*

Details: paper §6, "Divisibility against size".

## 3 · How does counting fibers give the primes?

<span class="badge thm">theorem</span>

The table counts a number *with multiplicity*: 12 appears as many times as it has divisors. The primes answer the question "count once". The tool that passes from counting with multiplicity to counting once is Möbius inversion; one consequence is the identity Λ = μ ∗ log, and another is the Euler product:

ζ(s) = Σ n⁻ˢ = ∏ₚ (1 − p⁻ˢ)⁻¹.

The left side uses the whole table, the right side only the gaps. The analytic part of prime number theory moves back and forth between the two sides of this equation.

Details: paper §3.

## 4 · How are the zeros of ζ read from the table?

<span class="badge thm">theorem</span> <span class="badge calc">computation</span>

Take the error in the prime count, ψ(x) − x, divide it by √x, and pass it through a Fourier transform in the variable u = log x. The peaks appear at 14.13, 21.02, 25.01, …: the imaginary parts of the zeros of ζ (Figure 2 of the paper). The reason is the explicit formula: the error term is a sum of one wave per pair of zeros.

![Figure 2 (from the paper)](../fig/figure2-en.png)

*Figure 2 (from the paper). Top: (ψ(x) − x)/√x. Bottom: its spectrum in u = log x. The dashed lines are the first ten zeros of ζ; the peaks land on them.*

But the spectrum does not show one thing: the real part of the zeros. The Riemann hypothesis <span class="badge conj">conjecture</span> says the real part is ½ for every zero; dividing the same data by x^0.3 or x^0.9 instead of √x does not move the peaks. The measurement reads frequencies, not the exponent of the amplitude.

Details: paper §3 and §4 (the average of the radical carries the same zeros at half height, Figure 3).

## 5 · Why is the additive fiber hard?

<span class="badge thm">theorem</span> <span class="badge heur">heuristic</span> <span class="badge conj">conjecture</span> <span class="badge calc">computation</span>

Goldbach asks whether the additive fiber s = i + j contains a cell with both coordinates prime <span class="badge conj">conjecture</span>. The Hardy–Littlewood formula predicts the number of such cells well <span class="badge heur">heuristic</span>; up to 20 000 the median ratio is 0.955 (Figure 4). But a prediction is not a proof: sieve methods run into the parity barrier, a principle backed by Selberg's examples <span class="badge heur">heuristic</span>, and Chen's theorem stops at "a prime plus a product of at most two primes".

![Figure 4 (from the paper)](../fig/figure4-en.png)

*Figure 4 (from the paper). (a) The Goldbach count: the comet. (b) Divided by the Hardy–Littlewood prediction, a single horizontal band. (c) The anti-diagonal bands that appear when the rows start at 1 + η (see step 8 below).*

The zeros are present in the additive fiber too, most clearly on average: Fujii showed, assuming the Riemann hypothesis, that the *average* of the Goldbach count carries a term given by the zeros <span class="badge thm">theorem</span>. Weighted by log p · log q, the pointwise remainder shows them too, but more weakly: only through the prime-counting function ψ, and less clearly as the range grows (KS-24) <span class="badge calc">computation</span>.

Details: paper §5.

## 6 · When the two fibers meet in one triple

<span class="badge conj">conjecture</span> <span class="badge thm">theorem</span> <span class="badge calc">computation</span>

a + b = c with a, b, c coprime. Addition fixes c; the multiplicative side is rad(abc), the product of the primes dividing abc. The abc conjecture says c can exceed rad(abc) only slightly <span class="badge conj">conjecture</span>. For polynomials the same statement is a theorem (Mason–Stothers) <span class="badge thm">theorem</span>, and its proof takes a few lines: it uses the derivative of a polynomial. The integers have no such derivative; over ℤ there is no nonzero Leibniz derivation that is also additive. The quality computation: the highest value among 15 million triples is 1.568 <span class="badge calc">computation</span>.

![Figure 5 (from the paper)](../fig/figure5-en.png)

*Figure 5 (from the paper). Distribution of quality: integer triples on the left, 𝔽₂[t] polynomial triples on the right. For polynomial triples whose derivatives are not all zero, quality stays below 1 (Mason–Stothers); the high values on the right are square triples with zero derivative, outside the theorem's hypothesis. For integers a few triples exceed 1.*

Details: paper §6 (Figure 5; Pasten's derivations chosen per triple).

## 7 · Why: the missing dimension

<span class="badge thm">theorem</span> <span class="badge heur">heuristic</span>

For curves over finite fields the analogue of the Riemann hypothesis is a theorem (Weil). The proof uses two separate directions on the surface C × C. For ℤ the same product is Spec ℤ ×_ℤ Spec ℤ = Spec ℤ: the second dimension collapses. The two operations of the integers live on a single line; over function fields they can be two coordinates. The "field with one element" programs look for that missing dimension <span class="badge heur">heuristic</span>.

Details: paper §7.

## 8 · Near 1, and up the ladder

<span class="badge thm">theorem</span> <span class="badge heur">heuristic</span> <span class="badge calc">computation</span>

Near 1, multiplication turns into addition: (1 + ηx)(1 + ηy) = 1 + η(x + y) + η²xy. It is the local form of the logarithm; starting the rows of the table at 1 + η produces anti-diagonal bands (Figure 4c). The identity is elementary; that the bands carry nothing beyond Hardy–Littlewood is a check (KS-16) <span class="badge calc">computation</span>.

Higher up the ladder: the pair correlation of the zeros of ζ looks like that of random matrices. The ramp of the form factor comes from the primes one at a time (Montgomery, assuming the Riemann hypothesis) <span class="badge thm">theorem on RH</span>; the plateau comes from Hardy–Littlewood prime pairs (Bogomolny–Keating) <span class="badge heur">heuristic</span>. Shown with 22 491 zeros (Figure 6) <span class="badge calc">computation</span>.

![Figure 6 (from the paper)](../fig/figure6-en.png)

*Figure 6 (from the paper). (a) Pair correlation of 22 491 zeros, following the GUE curve. (b) The form factor: the ramp from the primes, the plateau from prime pairs.*

Details: paper §5 and §8.

## 9 · Where the bending goes

<span class="badge thm">theorem</span> <span class="badge calc">computation</span> <span class="badge heur">heuristic</span>

This step goes past the eight above. It follows the bending of step 3 into other coordinates and asks where it ends up. It can be skipped on a first reading; the paper treats it in §9.

**A note on Weil.** The map (i, j) → (i + j, ij) has a name in algebraic geometry: it is the symmetric square, the quotient of the product of a curve with itself by the swap of the two factors. The parabola in Figure A is the image of the diagonal. The diagonal is one of the two objects in Weil's proof of the Riemann hypothesis for curves over finite fields. The other is the graph of the Frobenius, and the proof turns on how the two meet in C × C. So the fold in the figure is a trace of Weil's diagonal. But the curve folded here is the line, whose points are the integers i and j, and the line has no zeros to find. Weil's method needs the curve whose zeta function is being studied. For ℤ that curve is Spec ℤ, and its product with itself is Spec ℤ again (section 7 of the paper). There is no surface to fold. The figure shows the operation Weil used, on the wrong curve. Doing it on the right one is what the missing dimension would provide.

**Why the fibers cannot be the missing coordinates.** Taken together, the blue lines and the red lines describe the whole grid: every cell is where exactly one of each meets. Used as coordinates they give the (s, n) panel of Figure A. But both are made from i and j, so they are two directions of the line, and Weil needs something else: two distinct objects in the surface, the diagonal x = y and the graph of the Frobenius y = x^q, whose intersection he counts. On the integers the two collapse. By Fermat's little theorem i^p ≡ i (mod p) for every i, so modulo p the Frobenius fixes every cell, and its graph lies on the diagonal. No choice of coordinates on the table separates them. What does separate them, one prime at a time, is the Fermat quotient: the size of the gap i^p − i, divided by p. This is Buium's derivative in the direction of p (section 7 of the paper), and it exists for each prime separately. Figure C shows what happens if one computes it for every prime and puts the rows side by side.

![Figure C](../fig/explainer-fermat-quotient-en.png)

*Figure C. Left: q_p(i) = (i^(p−1) − 1)/p mod p, for i ≤ 120 and primes p ≤ 400, coloured by q_p(i)/p. White cells are the multiples of p, where it is undefined; the column i = 1 is always 0. Each row on its own is orderly: it turns products into sums, q_p(ab) = q_p(a) + q_p(b) (mod p), so each prime has its own logarithm. The rows do not agree with each other, and the picture is noise. Right: the single column i = 2 for p ≤ 4000. It scatters evenly, and it hits zero only at the Wieferich primes 1093 and 3511. A derivative serving all primes at once would be one function behind all these rows. The figure shows that none is visible: there are as many derivatives as primes, and they do not fit together.*

The noise in each row is partly an artefact of the order. Lay the same row out by prime factorisation instead of by size, putting 2^a · 3^b at the point (a, b), and it becomes a clean wave (Figure D). The reason is the logarithm rule: q_p(2^a 3^b) = a·q_p(2) + b·q_p(3) (mod p), a plane wave wrapped modulo p. A row is therefore fixed entirely by its values at the primes, and all the disorder of Figure C reduces to one prime-by-prime table, with rows p, columns ℓ and entries q_p(ℓ). The logarithmic panel of Figure A uses the ordinary logarithm, which belongs to the "prime at infinity"; each row of Figure C is the logarithm belonging to one prime p. Every prime has its own logarithm. Each of them turns multiplication into addition, at its own scale, and the missing dimension would be what binds them into one object. Do the rows bind to each other? The first check says no: for the 91 806 pairs of odd primes p < ℓ ≤ 3000, the logarithm of one prime at the other, q_p(ℓ), tells nothing about the reverse, q_ℓ(p). The correlation is −0.001, and the pairs are indistinguishable from independent uniform values (experiment KS-34). Quadratic reciprocity ties (p/ℓ) to (ℓ/p), but it leaves no trace here.

![Figure D](../fig/explainer-exponent-coordinates-en.png)

*Figure D. One row of Figure C (p = 101), laid out two ways. Left: by size, i = 1…1600, which looks like noise. Right: by exponents, i = 2^a · 3^b at (a, b), which gives stripes, because each prime's Fermat quotient is a logarithm.*

The exponent coordinates are not the (s, n) coordinates of Figure A. Those straightened both fibers as curves. These straighten multiplication as an operation, and more thoroughly than the logarithm does, because every prime gets its own axis: multiplying by 6 is the step (1, 1). Every logarithm met so far is a straight projection of this space. The ordinary logarithm gives the axes the weights log 2, log 3, …, collapsing them onto one line, which is the log panel of Figure A. The Fermat quotient of p uses the weights q_p(2), q_p(3), … modulo p, which is a row of Figure C. The price is addition. Keep only the axes of 2 and 3 and ask which sums x + y = z have all three terms of the form 2^a·3^b. Up to a common factor there are exactly four: 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 and 1 + 8 = 9. Every other solution is one of these four multiplied through. That the list is finite is a theorem, the S-unit equation, and it is the same tension the abc section of the paper is built on. In the coordinates where multiplication is straight, an additive fiber is no longer a line but a handful of isolated points (Figure E). A coordinate that kept every prime's logarithm straight and addition intact at the same time would be the missing dimension.

![Figure E](../fig/explainer-s-units-en.png)

*Figure E. Exponent coordinates (a, b) for the numbers 2^a·3^b. Left: multiplication is straight. Multiplying by 6 is the step (1, 1), and the Fermat quotient of 101 is a stripe pattern. Right: addition breaks up. Among these numbers there are only four sums x + y = z without a common factor (thick). The thin copies are the same four multiplied by 6, 36, 216 and 1296. The script checks the list of four against every number 2^a·3^b with a < 36 and b < 24.*

**Other primes, and abc.** The choice of 2 and 3 is not neutral (Figure F). With {2, 5} or {2, 7} there are only two such sums: 1 + 1 = 2 together with 1 + 4 = 5 or 1 + 7 = 8, a power of the other prime next to a power of 2. With {3, 5}, or any set without 2, there are none at all, because odd plus odd is even. Addition needs the prime 2 before it can happen at all. The pair {2, 3} is the richest because 3 sits next to powers of 2 on both sides (2 + 1 and 4 − 1), and because 8 + 1 = 9 is the only case of two consecutive powers (Catalan's conjecture, proved by Mihăilescu in 2002). With three primes there are more points but still finitely many. For {2, 3, 5} we find 17 up to 10⁹. These sums are exactly the raw material of the abc conjecture. Each one has a, b and c made from a few small primes, so the radical rad(abc) is small while c can be large. The quality log c / log rad(abc) is highest for 3 + 125 = 128 (1.43), then 1 + 80 = 81 (1.29), 1 + 8 = 9 (1.23) and 5 + 27 = 32 (1.02). The abc conjecture says that qualities above 1 + ε occur only finitely often. In the language of this page: in exponent coordinates multiplication is a straight step everywhere, but addition almost never works. Add two numbers built from a few small primes, and the result is almost never built from small primes as well. The abc conjecture is a precise statement of how rare these exceptions are.

![Figure F](../fig/explainer-s-unit-pairs-en.png)

*Figure F. The same picture as the right panel of Figure E for four pairs of primes. Thick: the sums without a common factor. Thin: the same sums multiplied through. Without the prime 2 the plane is empty.*

**The repeating shapes.** The copies in Figures E and F look alike because they are alike. Multiplying a sum x + y = z by a common factor g gives another sum, gx + gy = gz, and in exponent coordinates multiplying by g is a translation. So the copies form a lattice: one shape for each type of sum, repeated at every step of the common factor. That is a third direction, as the eye suggests. Here it is the common factor, laid out in the left panel of Figure G as two axes of scale plus one axis for the type of sum. The pattern is periodic, like a crystal, rather than fractal: a fractal would repeat at ever smaller scales, while this repeats by a fixed step. Dividing out the common factor collapses every copy onto one point on the line x/z + y/z = 1 (right panel). That is the form in which the S-unit theorem is usually stated, and the reason abc asks for a, b and c without a common factor. The extra direction is real, but it is multiplication again. It is not the second, independent direction the missing dimension would need.

![Figure G](../fig/explainer-s-unit-scale-en.png)

*Figure G. Left: for {2, 3}, every sum is one of four types (vertical axis) times a common factor 2^u·3^v (horizontal axes); the copies fill a lattice. Right: after the common factor is divided out, the sums sit at a few points of the line x/z (each sum gives the two points x/z and y/z).*

**Why the line x/z + y/z = 1.** It is the same equation as x + y = z, divided by z. What changes is the view. In the space of triples (x, y, z), the solutions of x + y = z form a plane through the origin. Multiplying a solution by a common factor g moves it along the ray from the origin: 1 + 2 = 3, 6 + 12 = 18, 36 + 72 = 108, … all lie on one ray. The ratios x/z and y/z do not change when everything is multiplied by g (6/18 = 1/3), so dividing by z sends each ray to a single point of the line. The whole family of 1 + 2 = 3 lands on (1/3, 2/3). This removes the third direction of the left panel and leaves one point per genuinely different sum. Geometers call this the projective view: rays are counted as points. It is why the S-unit theorem is usually stated as "x + y = 1 has finitely many solutions in S-units", and why abc asks for a, b, c without a common factor: both pick one representative from each ray.

Now give the line a second axis and put log z on it, the squeezed coordinate of Figure A (Figure H). Each point opens back into a vertical column: the copies of one sum, each at its own scale. Up the column, multiplying by g is a straight step of log g, and the values log(2^u·3^v) crowd together as they grow, because log 3 / log 2 is irrational. That is the squeezed grid again, now on its own axis. Across, there are only a few fixed positions, the types of sum that addition allows, and no new column ever appears between them. For the first time the two operations sit on two separate axes: addition across, multiplication up. The picture looks like a product of the two fibers, but a lopsided one. One axis is a grid that fills in, the other a handful of points. With more primes there are more columns, but always finitely many. If the missing dimension existed, the additive axis would be as full as the multiplicative one.

![Figure H](../fig/explainer-projective-log-en.png)

*Figure H. For {2, 3}: x/z across, log z up. Every copy of the four sums lies in one of a few vertical columns. Up each column the common factor grows and the points crowd together; across, the columns never multiply.*

**Both axes logarithmic.** Figure H keeps x/z across. Put the ratio on a logarithmic scale too, h = log(y/x), and the picture becomes the plainest one on this page (Figure I). Both axes now take the values u·log 2 + v·log 3: the squeezed grid of the logarithmic chart, in both directions, and multiplication is a step inside it. Addition becomes a single fixed curve. Divide x + y = z by x and take logarithms: log(z/x) = log(1 + e^h). A solution is a grid point that lies exactly on the curve. Because log 3 / log 2 is irrational, the grid values are dense, and the curve passes very close to many grid points: in the window of the figure, 8 miss by less than 0.004. It hits exactly only four times, the four sums of Figure E. How closely such a curve can miss the grid is the subject of Baker's theory of linear forms in logarithms, the usual route to the finiteness of the S-unit equation (mentioned here as a pointer; the paper does not use it). With more primes there are more hits: 4, 17, 63, 190 and 545 for the first 2 to 6 primes, growing ever more slowly <span class="badge calc">computation</span> (KS-36). Each prime gives the grid a whole new axis; the curve gains only a few hits. "Addition bends in the coordinates of multiplication" has its plainest form here: the bending is one curve, log(1 + e^h).

![Figure I](../fig/explainer-log-log-en.png)

*Figure I. Both axes logarithmic, for ratios built from 2 and 3 (\|u\|, \|v\| ≤ 12). Grey: the grid. Blue: the curve log(z/x) = log(1 + e^h), which is x + y = z. Red: the four exact hits, 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 and 1 + 8 = 9 (the script checks them with exact fractions). Orange: near misses, closer than 0.004.*

**The far branch.** Follow the curve to the right (Figure J). For large h it hugs the diagonal: the gap is about e^−h, shrinking exponentially. A hit out there means y and z are neighbours, like 8 and 9 or 4374 and 4375, and these are exactly the abc triples of highest quality: a large c made of small primes. With 2, 3, 5 and 7 there are 63 hits up to 10¹⁰; the farthest is 1 + 4374 = 4375 at h = 8.38 (quality 1.57), and beyond it the branch is empty <span class="badge calc">computation</span>. The curve closes in on the diagonal faster than products of a few primes can come close to each other, and that race is what the abc conjecture is about <span class="badge conj">conjecture</span>. Being far out is not enough on its own: 3 + 125 = 128 has quality 1.43 at h = 3.73 because its radical, 30, is small.

![Figure J](../fig/explainer-far-branch-en.png)

*Figure J. The 63 hits for {2, 3, 5, 7}, coloured by abc quality. Left: the curve and the diagonal. Right: the distance from the diagonal on a log scale; the curve becomes nearly a straight line, and the highest-quality triples sit farthest to the right.*

**The same branch for polynomials.** Over 𝔽₂[t] the derivative exists, and the far branch looks different (Figure K) <span class="badge thm">theorem</span> <span class="badge calc">computation</span>. With four small irreducible polynomials in place of 2, 3, 5 and 7, the solutions whose derivatives are not all zero all sit at small h with quality below 1: the derivative builds a wall. Everything farther out is a square, a Frobenius copy whose derivative is zero, and only these go above quality 1. Over ℤ there is no wall and no Frobenius: the branch stays open, and nothing explains the hits that are there. That open branch is where the missing dimension would act.

![Figure K](../fig/explainer-far-branch-z-f2-en.png)

*Figure K. Quality against h. Left: integers, {2, 3, 5, 7}. Right: polynomials over 𝔽₂, with the solutions whose derivative is not zero in blue (all below the red line, quality 1) and squares in grey (experiment KS-37).*

**Infinity as a small prime.** Over polynomials the point at infinity is just one more prime: swapping t and 1/t exchanges them (KS-38). Over the integers nothing swaps them, but one measurement already puts them side by side <span class="badge calc">computation</span>. For each sum x + y = z built from the first eight primes, measure how close it comes to each place: at a prime, how high a power of p divides xyz; at infinity, how far out it lies on the far branch. The spread of these closenesses falls on a straight line against log p, and infinity lands among the small primes, near 2 and 3 (experiment KS-45, 3648 sums; the pattern was spotted after an earlier run and then checked on new data). The prime 2 seemed to stand apart, but random sums do the same, so that was the shape of the curve, not a property of 2 (KS-46). Measured against random sums, infinity stays among the small primes, though its exact place depends on which random sums are used (KS-47, KS-48). The reason is not a hidden cycle: for random sums every place, infinity included, measures closeness by the same law, and infinity only differs by being continuous and starting at log 2 (KS-49). One measurement is not a proof <span class="badge heur">heuristic</span>, but it points the same way as the polynomials: infinity behaves like a small prime.

Details: paper §9 (Figures 7–14; experiments KS-34 to KS-38, KS-45 to KS-49).

**Holes in the table.** Can the primes be seen as holes of a shape? Björner built one: the squarefree numbers up to n as faces, the primes as corners <span class="badge thm">theorem</span>. Its holes are counted exactly, and each lives from an odd squarefree b to 2b, the same length log 2 on a log scale (Figure L, left; KS-40) <span class="badge calc">computation</span>. Over a curve the holes feel the curve's Frobenius eigenvalue α, but only through how many points it has (Figure L, right; KS-41). Nothing acts on the holes themselves: the only natural move, multiplying by a prime, slides them along the log axis. Counting holes is not yet the missing dimension <span class="badge heur">heuristic</span>.

![Figure L](../fig/explainer-holes-en.png)

*Figure L. Left: each hole of Björner's complex is a bar from b to 2b on the log n axis; the bars that cross the dashed line are the holes at n = 100. Right: over 𝔽₂, two elliptic curves minus the projective line, point counts by degree; the lines are the formula with α.*

Details: paper §9 (Figure 15; experiments KS-40, KS-41).

**What is being looked for is a positivity.** So far the missing dimension was described as a direction. The last experiments narrow it to something smaller <span class="badge thm">theorem</span> <span class="badge calc">computation</span>. Putting the two operations of the table into one group is not enough: the maps x ↦ ax + b mix the numbers, but more and more slowly (KS-51). One more move, x ↦ −1/x, stops the slowdown (KS-52). Repeating that move gives continued fractions, and in their operator two kinds of zero appear on two different lines: the vibrations of the modular surface itself on Re s = ½, and the zeros of ζ a quarter to the left, at γ/2 (KS-53, KS-54). What holds the first kind in place is a positivity: the eigenvalues of a self-adjoint operator have to be real. No such necessity is known for the zeros of ζ.

**Measuring the positivity.** Weil wrote down what that necessity would have to be <span class="badge thm">theorem</span>: the Riemann hypothesis is true exactly when a certain quadratic form, built from the primes, the pole and the place at infinity, is never negative. We built the form from the primes and looked at its smallest value (Figure M) <span class="badge calc">computation</span>. With the true primes it is zero. Delete one prime, 2 or 10 007: it turns negative. Move one zero off the line by a thousandth: it turns negative. Choose the primes at random: it turns very negative (KS-55). This is the first measurement here that tells the primes from random sets at once; but the reason is a theorem, not a discovery. Splitting the form into its parts shows a balance: the place at infinity gives, the primes take away, and the pole closes the difference (KS-56).

![Figure M](../fig/explainer-weil-form-en.png)

*Figure M. Top: the smallest eigenvalue of the Weil form, on a log scale and with its sign reversed. Blue: the true primes, zero at rounding level. Red, orange, yellow: one prime deleted. Purple: one zero moved off the line by δ. Grey: random primes. Bottom: the shares of the primes, the pole and ∞ in the form; in the bottom right panel the three cancel.*

**Thirteen zeros from six primes.** The form does more than say "yes, positive"; it also carries the positions of the zeros <span class="badge calc">computation</span>. Build the form from the primes 2, 3, 5, 7, 11 and 13 only, find the function that gives its smallest value, and look at its decomposition into waves. It vanishes at exactly 13 places, and those places are the 13 zeros of ζ below 60, the first to 43 digits (Figure N; KS-57). No zero went into the computation. The result is not ours; it is a small reproduction of one announced by Connes, Consani and Moscovici in 2025.

![Figure N](../fig/explainer-minimal-eigenvector-en.png)

*Figure N. Top: the transform of the minimal eigenvector of the form (blue) and the zeros of ζ (red); the blue curve dips exactly at the red lines. Bottom: the error at each zero. Blue: with 120 digits. Grey: with ordinary machine precision. Red: with the prime 13 deleted.*

**Closing the cusp.** One can also try from the other side: build a positive structure first and see where its zeros fall <span class="badge thm">theorem</span> <span class="badge calc">computation</span>. Cut the end of the modular surface that runs off to infinity, the cusp, at height y. The zeros that appear are all on the line Re s = ½; this is a theorem, and we confirmed it by counting (KS-58). But they are not the zeros of ζ: they move when the height of the cut changes. There was a surprise: at y = 1 they sit right next to the zeros of ζ (Figure O, top), and we had not expected that. A second test showed why (KS-59): at y = 1 the cut looks at ζ from half a unit to the right of the critical line and sees each zero as a shadow. As the viewpoint moves towards the line the shadow settles on the zero; higher up, it fades.

![Figure O](../fig/explainer-shadow-en.png)

*Figure O. Top: zeros on the ½ line. Red: the zeros of ζ (γ/2). Blue: those that appear when cutting at y = 1, right next to the red ones. Grey: those at y = 2 and y = 5, unrelated. Bottom left: the distance shrinks as the viewpoint moves towards the line. Bottom right: the same distance grows for zeros higher up; the dashed line is the value unrelated points would give.*

There are two halves in hand <span class="badge heur">heuristic</span>. The zeros can be read from the form, and a positive structure can put zeros on the line. What is missing is one object that does both: a structure on which the form is positive for a reason. None of these measurements shows that the structure is a surface; the form is positive for every system whose zeros lie on the line. At the end of this page, the missing dimension has narrowed to that reason.

**A description from shadows.** The experiments of this step have one thing in common: none of them touches the object being looked for. Each holds a light to it from somewhere and records the shadow on the wall <span class="badge heur">heuristic</span>. In one place this is more than an image. If the zeros are on the line, looking at them from a distance a off the critical line means seeing them with a blur of width a <span class="badge thm">theorem</span>; the curve at the bottom left of Figure O measures that blur. The primes themselves stand at least half a unit away from the line. So every measurement made from the primes is a light held from that distance. The information is not lost, but it becomes very small: six primes give the first zero to 43 digits, and they do it only by reading inside a number that starts at the 47th decimal place.

| Where the light was held | What appeared on the wall | What we learned about the object |
|---|---|---|
| From the logarithm axis | The zeros in the waves of the primes | It carries a flow; the zeros are its frequencies |
| From every prime and from infinity | Infinity like a small prime | It looks the same from every place |
| From the parts of the Weil form | Infinity gives, the primes take away | It has three layers |
| From the group of the two operations | One move is missing | Its symmetry is more than the two operations |
| From the modular surface | The zeros on the wrong line | It is not inside that surface |
| From the cut surface | A blurred shadow | Closing the surface does not capture it |
| From the holes | Counted, not moved | Something has to act on it |
| From six primes | Thirteen zeros | It is rigid: a little fixes a lot |

The shadows give the outline of the object: a flow in which the primes and the zeros live together, three layers, a structure in which infinity counts as a prime. This description is not new; the programmes of Deninger and of Connes look for exactly such an object. The last part of the description, the thing that forces the zeros to stay on the line, shows in no shadow: none of the eight lights fell there. And the shadows would be the same if there were no such object at all, as long as the zeros stay on the line. The table says what the object would look like, not that it exists.

**Three kinds of light.** Not every shadow is of the same kind <span class="badge heur">heuristic</span>. Everyday light shows only the outline of a body. An X-ray passes through it and shows points inside. An MR scan makes the body ring and listens to its frequencies. Our measurements sort the same way.

- **Outline.** That the form comes out positive, and how its parts balance (Figure M). This would look the same for any object whose zeros are on the line.
- **X-ray.** Thirteen zeros from six primes (Figure N). Probing the form with a different function each time is like looking at a body from a different direction; put together, the directions place the zeros one by one. The view is from far away; that is why 120 digits were needed, and why ordinary precision added four false zeros.
- **Resonance.** The zeros showing up as frequencies in the waves of the primes (step 4), and as echoes on the modular surface. Here the comparison is nearly literal.

Where the comparison stops: an X-ray shows where the bone is, not why it is there. Here the picture is in principle already complete, because the primes determine the zeros exactly. What is missing is not a sharper picture but the reason, which is the last part that no light reached.

**What happens when the product is removed?** We said the shadows would be the same even if the object we are looking for did not exist. We tested this from the other side: take away one of the things that keep the zeros on the line, and see what happens <span class="badge thm">theorem</span> <span class="badge calc">computation</span>. The table defines a prime as a gap: a place where no product lands. In the integers this is the same as the usual primality. In other number worlds it is not. Among the numbers of the form x + y√−5, the number 6 factors in two different ways: 2·3 and (1 + √−5)·(1 − √−5). There "being a gap" and "being prime" come apart. The series that counts the numbers of that world by size has a symmetry like that of ζ, but it cannot be written as a product over primes. We looked at its zeros (Figure P): 70 of 253 are off the line (KS-60). The same series is the sum of two parts. Each part alone is a product, and each has all its zeros on the line. Adding them breaks the product and scatters the zeros. This result is not ours; it reproduces results known since 1935 and 1936. One of our predictions also failed: we had written that at least four fifths of the zeros would stay on the line, and fewer than three quarters did.

![Figure P](../fig/explainer-euler-product-en.png)

*Figure P. Top: the zeros of the series of x² + 5y². Blue ticks are on the line, red dots are off it; each red dot comes with its partner on the other side of the line. Bottom left: how many of each kind as the height grows. Bottom right: the two parts (A and B) have all their zeros on the line, their sum fewer than three quarters.*

**Approaching the integers from outside.** The integers sit inside the real numbers. So we can change the series continuously with a dial and watch the moment it reaches the integers <span class="badge calc">computation</span>. We tried two dials (Figure Q). The first changes the shape of the grid: x² + c·y², where c can be any real value. Of the seventeen values we tried, only five, 1, 2, 3, 4 and 7, have every zero on the line (KS-61). These are the values at which the series is again a product over primes. Between them zeros leave the line in pairs, and each pair returns after a while. We had predicted that the zeros would stay on the line between the small integers; we were wrong. The second dial moves the start of the sequence: a, a + 1, a + 2, … in place of 1, 2, 3, …. At a = 1 these are the integers. At a = 0.999 not a single zero is on the line (KS-62): all of them have moved at once, by a distance proportional to how far a is from 1. Here all four predictions held.

![Figure Q](../fig/explainer-arithmetic-value-en.png)

*Figure Q. Top: the number of zeros off the line at each value of c; none at the green dots. Bottom left: the three pairs of c = 5 as c changes; at both ends of each loop the pair returns to the line. Bottom right: the zeros as the start a moves. Red ticks are a = 1, all on the line; at a = 0.99 the zeros are right beside them, at a = 0.9 and 0.8 far away.*

What the two dials have in common <span class="badge heur">heuristic</span>: the zeros do not settle onto the line gradually. The dial approaches the arithmetic value smoothly, and the zeros sit on the line only at that value. Around the integers there is no region that counts as "almost the integers". This narrows the reason we are looking for a little further. The symmetry is not enough, and having numbers at the right density is not enough; in these two families the zeros scatter when the product over primes is removed. Whether the product alone is enough is the Riemann hypothesis itself.

**How wide the quiet values are, and the ladder.** We looked at two more details <span class="badge calc">computation</span>. First: what happens right next to 1, 2, 3, 4 and 7? On seven of the nine sides there is a small quiet region, between one thousandth and three hundredths wide; just above 3 and just above 4 zeros have left even one thousandth away (Figure R, top; KS-63). Two of our five predictions failed here. Second: we had read thirteen zeros from six primes; we repeated the reading with three primes and with ten (KS-64). With 2, 3 and 5 alone, eleven of the thirteen zeros are still read well. With ten primes the first zero comes out to 65 digits. Each further zero is harder to read than the one before, like the rungs of a ladder (bottom left). Honesty is needed here: according to a literature search we made afterwards, both of these observations are instances of results that others wrote down in 2025 and 2026 <span class="badge thm">theorem</span>.

![Figure R](../fig/explainer-quiet-ladder-en.png)

*Figure R. Top: the number of zeros off the line on both sides of the five special values, at five distances; none in the green boxes. Bottom left: the error in reading each of the thirteen zeros, at three windows; lower is more accurate. Bottom right: the eigenvalues of the form; at all three windows exactly 14 are large and the rest are very small.*

**What is positivity?** We have said "positivity" often in this step <span class="badge heur">heuristic</span>. The square of a number cannot be negative, and to know that you do not need to know the number; "this is a square" is enough. Weil's form gives every test function a number computed from the primes, and the Riemann hypothesis is equivalent to that number never being negative <span class="badge thm">theorem</span>. We measured it, and it was not negative. But a measurement gives no reason. A reason would be to show that the form is secretly a square: the square of the length of something. For curves that something is known, an intersection on a surface. For the integers it is known only in the smallest case: in a window so short that no prime enters <span class="badge thm">theorem</span>. For all the primes it is not known; that is what we have been calling the missing dimension.

**Working backward.** The structure we are looking for is not known; but we can write down what it would have to satisfy if it existed, like drawing the plan of a house <span class="badge heur">heuristic</span>. A plan does not build the house; but it shows at once that a candidate does not look like one. From the experiments we drew a list of nine clauses and put our candidates against it (Figure S). Each one fails a clause.

| Candidate | Why it failed |
|---|---|
| Symmetry alone | No product; more than a quarter of the zeros leave the line |
| A sequence near the integers | No product; all the zeros leave at once |
| Cutting the surface closed | Zeros on the line, but the wrong zeros |
| Counting holes | Nothing acts on them |
| Random primes | The form comes out negative |

The list has a limit, and it should not be hidden. Eight of the nine clauses hold by themselves once the zeros are on the line. The main clause, why the form is a square, is the one none of our experiments could touch. The list says what the structure cannot be; it does not say that the structure exists.

![Figure S](../fig/explainer-specification-en.png)

*Figure S. Nine clauses (columns) and six candidates (rows). A red box is the clause the candidate fails. The two hatched columns cannot be tested with our instruments; the second one, "reason for the square", is the thing being looked for.*

Details: paper §9 (Figures 16–22; experiments KS-51 to KS-64).

## The road, and the six ideas on it

**table → gaps → counting once → spectrum → additive fiber → meeting → missing dimension**

| Idea | Where on this page |
|---|---|
| 1 · Two fibers in one object | Before you start; step 1 |
| 2 · The primes are gaps | Step 1 |
| 3 · The logarithm turns multiplication into addition: on the whole table, and near 1 | Before you start; steps 2 and 8 |
| 4 · From counting with multiplicity to counting once: Möbius and Fourier | Steps 3 and 4 |
| 5 · Divisibility against size | Steps 2 and 6 |
| 6 · The missing dimension: two operations on one line | Steps 5, 7, 8 and 9 |

## Check yourself

<details><summary>1. In the table from 2 to 20, how many times does 17 appear, and 18?</summary><p>17 never (it is prime). 18 four times: 2·9, 3·6, 6·3, 9·2. Of its d(18) = 6 divisors, 1·18 and 18·1 are removed.</p></details>

<details><summary>2. What is the smallest nonzero integer divisible by 2, 3, 5 and 7, and how does it relate to the inequality of step 2?</summary><p>210. log 2 + log 3 + log 5 + log 7 = log 210 ≤ log |N|: divisibility puts a lower bound on size.</p></details>

<details><summary>3. Why does the spectrum of Figure 2 not prove the Riemann hypothesis?</summary><p>The peaks read the imaginary parts of the zeros, the frequencies. The hypothesis is about the real part; rescaling the data with other exponents does not move the peaks, so the measurement is blind to the real part.</p></details>

<details><summary>4. Why is the tool of the Mason–Stothers proof missing over the integers?</summary><p>The proof uses the derivative of a polynomial. Over ℤ there are derivations obeying the Leibniz rule (one weight per prime), but none that is nonzero and additive, D(a + b) = D(a) + D(b).</p></details>

<details><summary>5. Why does the plateau of the form factor count as the "additive fiber"?</summary><p>Bogomolny and Keating derive the plateau from the Hardy–Littlewood conjecture for prime pairs p and p + h. That is a question about the difference fibers j − i = h of the table, with a singular series of the same form as Goldbach's.</p></details>

## What this page cannot tell you

- Nothing new is proved here, and the paper has no new theorem. The badges say what kind of knowledge each sentence is.
- Everything with a <span class="badge calc">computation</span> badge is something seen on a finite range. The repository's preregistrations show what was predicted, and when.
- The reader test of the Lean page (can readers who see no names reconstruct the ideas?) has not yet been run for this page.
- The device of step 2 is also used in a recently announced Lean argument about the zeros of ζ ([separate reader's page](https://xinmurat.github.io/lean-ispat-anlatimi.html)); neither this page nor the paper says anything about the correctness of that argument.

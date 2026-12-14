# Kıyas seeds: the table as a stack of additions (2026-12-14)

## Problem in one sentence

Multiplication is repeated addition, so the table can be drawn with a third axis: over the cell (m, n) stand m copies of n. Does that third axis supply the dimension the project has been calling missing, and does its surface carry a topology?

## Inputs

- The owner's picture, in their words: the squares look the same from both sides because m = n; what lies off the diagonal is "a projection along a ray" worth m − n; the surface of the third axis might be a topological map.
- `paper/tr/iki-lif.md` §1: the two fibers (M_n: cells with ij = n; A_s: cells with i + j = s), the diagonal, the log coordinates in which the table is flat.
- `audit/kiyas-2026-12-13-topoloji.md`: the Björner complex, closed by prior art; the holes carry M(n) and nothing more.
- `audit/kiyas-2026-12-13-iki-boyut.md`: discard "a Hodge-index analogue of fiber families": no way to move a fiber.
- Operators used: O7 (substrate swap: cell value → column of unit additions), O4 (limiting case: the diagonal), O2 (inversion: what the third axis does not add), O1 (transfer from the tropical semiring).

## Prior art (searched 2026-12-14; read from search summaries only, not from the papers)

- Connes–Consani, *The Arithmetic Site*, arXiv:1405.4527 (C. R. Acad. Sci. 2014), and *Geometry of the arithmetic site*, arXiv:1502.05580 (Adv. Math. 2016). The site is the topos of sets with an action of the multiplicative monoid N^×; its structure sheaf is the tropical semiring Z_max = (Z ∪ {−∞}, max, +). The square is taken over the Boolean semifield B; the 2014 version describes its semiring as Newton polygons in N × N under convex hull and sum. This is the established form of "multiplying by n is adding n times": in Z_max the action of n is x ↦ n·x. That the Riemann hypothesis does not follow because intersection theory on the square is missing is stated here **from memory**; the search did not return it.
- Presburger arithmetic (addition only) and Skolem arithmetic (multiplication only) are each decidable; together they are not. Repeated addition gives multiplication by a *constant*, not the product of two variables. One search summary adds that Presburger arithmetic expanded with the set of squares defines multiplication. Read from encyclopedia summaries; no textbook checked.
- Nicomachus's theorem (the k-th L-shaped shell of the table sums to k³) and Fermat's factorisation (N = s² − d²) are classical; cited from memory, and checked numerically below.
- Not searched: whether the doubly ruled surface z = xy has been used as a picture of the divisor problem. No originality is claimed for any seed.

## What the picture already says (checked numerically, m, n ≤ 60 and N < 400)

- **The surface.** Over the real plane the tops of the columns lie on z = xy, a saddle. Each row is a straight line on it: for fixed m, z = m·n is a ray of slope m, and repeated addition is walking along that ray in steps of m. Each column is a second straight line. The surface is doubly ruled, and the rays the owner describes are its rulings.
- **The contour map.** The level curves of z are the hyperbolas mn = N, which are the multiplication fibers M_N. A prime is a contour that meets lattice points only on the two edges. This is the picture of essay 01 §1 read as a topographic map.
- **Square plus excess.** mn = n² + n(m − n): the product is the square on the shorter side plus a rectangle whose width is the difference m − n. On the diagonal the excess is zero, which is why the two stackings (m copies of n, n copies of m) agree there and only there.
- **The squares carry the table.** 2mn = (m + n)² − m² − n²: the diagonal together with addition gives every cell. In the rotated coordinates s = (m + n)/2, d = (m − n)/2 the surface is z = s² − d², and "N is in the table" becomes "N is a difference of two squares in more than the trivial way" (Fermat). For odd N the number of such writings equals the number of divisor pairs, and it is 1 exactly for the primes.
- **The shells.** The k-th L-shaped shell of the stack has volume k³, so the stack to N has volume (N(N + 1)/2)².

## Figures (drawn 2026-12-14)

- `paper/fig/sekil_toplam_yigini.py` → `sekil-toplam-yigini-tr.png`: the stack (m copies of n), square plus excess, and the ruled surface with one fiber.
- `paper/fig/sekil_asal_kontur.py` → `sekil-asal-kontur-tr.png`: the contour map in log coordinates with the cut mn ≤ 30, the same cut in three dimensions, and the projection of the interior columns onto the height axis. A height c ≤ N is prime exactly when no interior column (m, n ≥ 2) reaches it; the count of interior lattice points on the contour is d(c) − 2. This is the sieve of essay 01 §1 drawn as a shadow, not a new statement.
- `paper/fig/sekil_carpim_toplam_kose.py` → `sekil-carpim-toplam-kose-tr.png` (for Y5): the 3 × 5 rectangle as interior plus one row plus one column minus the corner square, which is the 1 of mn − (m + n) + 1 = (m − 1)(n − 1); and the same identity in the table as a step rule: from (m − 1, n − 1) to (m, n) the value grows by m + n − 1, so every cell of one additive fiber receives the same diagonal step (checked for m, n < 80). A classical identity, drawn; not a new statement.
- `paper/fig/sekil_koni.py` → `sekil-koni-tr.png` (for Y8): the multiples of 2, 3, 5 and 7 as rays fanning from the origin, with the columns no ray touches marked (the primes to 50); the fraction of numbers to 10⁶ covered as sources are added, against 1 − Π(1 − 1/p); and the divisibility order on 1…30 with the past of 30. To draw the rays the sources must already be known: the figure shows the gaps and does not place them.
- `paper/fig/sekil_asal_cetveli.py` → `sekil-asal-cetveli-tr.png` (for Y9): the numbers to 420 in 30 columns with the primes marked; the race π(x; 4, 3) − π(x; 4, 1) to 10⁷, which first goes below zero at 26 861; the share of each last digit after each last digit for consecutive primes (the diagonal is 15.6 % to 17.0 % where independence would give 25 %); and the twin count against the Hardy–Littlewood prediction. The first panel shows the limit of the whole seed: within an allowed column the table does not say which rows are prime.

## Y1 [S]: the third axis is the graph of the table, and the rays are its rulings (O7)

- **Claim.** The stack is the solid under the doubly ruled surface z = xy. Rows and columns are its two families of straight lines; fibers are its contours.
- **Illet.** A function of two variables drawn as a height is its graph; z = xy is linear in each variable separately, which is what "ruled twice" means and what "m copies of n" says.
- **Breaking point.** A graph adds no freedom: the column over (m, n) is fixed by (m, n). The surface is a plane topologically (contractible, no holes), and in u = log m, v = log n it is a plane metrically too: log z = u + v. Whatever is arithmetic is in where the lattice points sit, not in the shape.
- **Test.** None: these are identities.
- **Tier.** [S]. A way of seeing essay 01, usable as a figure.

## Y2 [S]: the diagonal generates the table, so the difficulty moves to the squares (O4)

- **Claim.** Since squares plus addition give multiplication, the stack can be rebuilt from its diagonal. Then the primes are the odd N with one writing as s² − d².
- **Illet.** Polarisation: a symmetric bilinear form is determined by its quadratic form. The owner's "equal from both sides" is the quadratic form; "the excess m − n" is the cross term.
- **Breaking point.** Counting writings N = s² − d² is counting divisor pairs of equal parity. Its Dirichlet series differs from ζ(s)² by a factor at the prime 2 only, so its spectrum is the one KS already measured for d(n). No new object.
- **Test.** Closed by algebra; a run would reproduce the divisor spectrum.
- **Tier.** [S].

## Y3 [S]: read the third axis as the tropical scaling, not as a height (O1)

- **Claim.** The count "how many times n was added" is the action of N^× on Z_max. In that setting the third axis is not a coordinate of an embedding but the Frobenius-like action, and a square does exist.
- **Illet.** In (max, +), adding x to itself n times is n·x: repeated addition is the n-th power map. That is the same sentence the owner started from.
- **Breaking point.** Occupied by Connes–Consani, far beyond what this project could add. What is missing there, as far as memory goes, is the positivity (intersection theory on the square), which is W1–W4 of `kiyas-2026-12-13-pozitiflik.md`.
- **Tier.** [S]: prior art read from summaries; no test designed.

## Y4 [S], against the reading (O2): the stack is where the two operations are still separate

- **Claim.** The stack does not supply the missing dimension; it shows why one is missing. The column height varies with m, so unfolding × into + needs an unbounded number of additions, and that is exactly the step addition alone cannot express.
- **Illet.** Addition alone is decidable, multiplication alone is decidable, both together are not. The interaction is the content; a picture that rewrites × as many + keeps the interaction in the varying height.
- **Breaking point.** A statement of logic, not of analysis: it says nothing about where the zeros are.
- **Tier.** [S].

## Y5 [S]: the 1 that places the primes is the additive one (O6, added after the figures)

- **The owner's remark.** "Is it not the number 1 that says why the primes are where they are?" And: a product needs m copies of n, while a sum takes the *count* itself and adds it to n. For 3 and 5: 5 + 5 + 5 = 15 against 3 + 5 = 8. Is the gap between 15 and 8 tied to 5 − 3, or to 3 · 3 = 9?
- **What the arithmetic says (checked numerically, m, n < 80).**
  - Product against sum: mn − (m + n) = (m − 1)(n − 1) − 1. Here 15 − 8 = 7 = 2 · 4 − 1. So product minus sum, plus 1, is again a cell of the table: the one a step back along the diagonal. The gap between the two operations is the table shifted by one in each direction, and the shift is a 1.
  - Product from sum and difference: 4mn = (m + n)² − (m − n)². Here 60 = 64 − 4. The sum 8 and the difference 2 together fix the product; neither does alone. This is Y2's polarisation again.
  - Product against the square: mn − m² = m(n − m). Here 15 − 9 = 6 = 3 · 2. This is panel B of the first figure.
  - The product is smaller than the sum exactly on the two edges (m = 1 or n = 1), equal only at (2, 2), larger everywhere else in the interior.
- **Claim.** The number 1 does two jobs. As the multiplicative unit it gives the edge 1 × c, which puts every number in the table and distinguishes none. As the additive generator it is the step c → c + 1 that scans the heights. Which heights the interior misses is a question about the second job applied to a pattern built by the first: where one lands after adding 1 on a set laid out by multiplication.
- **Illet.** The same element is the identity of one operation and the generator of the other. The identity mn − m − n + 1 = (m − 1)(n − 1) is that sentence in one line: the 1 is what turns the difference of a product and a sum back into a product.
- **Breaking point.** This is Euclid's proof read as a picture (multiply the primes, add 1, none of them divides the result), and its quantitative form is the abc conjecture, which essay 11 already treats. It names the place of the difficulty; it does not move it. It also says nothing about the zeros.
- **Prior art.** Not searched for this seed. Euclid and the abc conjecture are cited from general knowledge; the role of the unit in the F₁ programme is cited from memory only.
- **Test.** None designed: the identities are identities, and the claim is a reading.
- **Tier.** [S]: prior art not searched, no refutation designed.

## Y6 [S]: the sieve has a memory and a fixed origin (O4, from the owner's first notes)

- **The owner's remark.** When they first studied the primes they saw the sieve of Eratosthenes as something like an equation of motion: each prime cancels its multiples and so resists the advance along the numbers, "like inertia, or rather a moment of inertia". For that reason the primes have to be counted from 1 and cannot be started anywhere. The remark became the set expression P = A \ (A × A) on A = {2, 3, …, N}, written with *multiples* instead of *division*, because division felt ambiguous.
- **What the arithmetic says (checked numerically).**
  - *The origin is part of the definition.* With A = {k, …, N} the gaps A \ (A × A) are the primes only for k = 2. For N = 400: k = 2 gives 78 gaps, all prime; k = 3 gives 124, of which 47 are not prime (4, 6, 8, 10, 14, …); k = 4 gives 157, 81 not prime; k = 10 gives 280, 206 not prime.
  - *Which numbers become gaps.* n is a gap of {k, …, N} exactly when its largest divisor not exceeding √n is below k, that is, when n has no factorisation with both factors ≥ k. Checked for k = 2, 3, 4, 5, 10 and N = 400.
  - *Starting late breaks unique factorisation.* For k = 3 the numbers 3, 4, 6, 8 are all gaps and 24 = 3 · 8 = 4 · 6. This is the distinction of `paper/tr/iki-lif.md` §2 (irreducible is not prime), reached by moving the start instead of changing the progression.
  - *The sieve needs its past.* To sieve the interval 1000…1060 one needs every prime up to 31, eleven of them; with those the survivors are exactly the primes of the interval. The memory reaches back to √n, not to n.
- **Claim.** The sieve is a process with memory and a fixed origin: what happens at n depends on what was kept below √n, and shifting the origin changes the set of survivors and the arithmetic they obey.
- **Illet.** Divisibility is defined by multiples (b = a·k for some k), so the gaps of a set are decided by which smaller elements the set holds. Remove the small elements and their multiples are no longer cancelled.
- **On "multiples, not division".** The choice is the standard one. Division is not a total operation on the integers; "a divides b" is itself defined through a multiple. The sieve uses multiplication only and trial division asks for a remainder; both give the same set.
- **Breaking point.**
  - The "equation of motion with memory" has an established form: the Buchstab function ω(u), which counts numbers without small prime factors, satisfies the delay equation (uω(u))′ = ω(u − 1), and the Dickman function ρ(u), for numbers without large ones, satisfies uρ′(u) + ρ(u − 1) = 0. The seed adds nothing to these.
  - "Moment of inertia" has no illet that could be named. The resistance of a prime is the factor 1 − 1/p and the factors multiply, which is a filter or a friction; nothing here is weighted by a squared distance from an axis. The word is kept as the owner's, not as a claim.
  - That the origin matters is a statement about the definition, not about where the primes fall.
- **Amendment (2026-12-14, after the owner explained the word).** By "inertia" the owner meant this: the primes are the stepping stones one can land on, the composites are the gaps between them, and as the numbers grow the gaps widen, so the motion gets harder. Read that way the analogy has an illet that can be named, and the second breaking point above was written against a reading the owner did not intend. It is left in place and corrected here.
  - *Measured (primes to 10⁷).* The mean gap between consecutive primes in [x, 2x] is 4.90, 7.39, 9.68, 11.92, 14.20 for x = 10², 10³, 10⁴, 10⁵, 10⁶, against ln(1.44x) = 4.97, 7.27, 9.57, 11.88, 14.18. The step grows like the logarithm: this is the prime number theorem read as a speed, dπ/dx ≈ 1/ln x.
  - *The resistance adds up prime by prime.* The fraction of numbers that survive the primes up to x is Π(1 − 1/p) = 0.1203, 0.0609, 0.0406, 0.0348 at x = 10², 10⁴, 10⁶, 10⁷; multiplied by ln x it gives 0.554, 0.561, 0.5614, 0.5615, which is e^(−γ) = 0.5615 (Mertens). Each prime adds its own 1/p to the drag, and the sum of those grows like ln ln x.
  - *The largest gap grows faster than the mean.* Up to 10², 10³, 10⁴, 10⁵, 10⁶ it is 8, 20, 36, 72, 114, against ln² x = 21, 48, 85, 133, 191. That it stays of order ln² x is Cramér's conjecture, cited from general knowledge and not searched.
  - *Where the analogy stops.* The slowing depends on the ruler. In u = ln x, where the project measures, the primes get denser, not sparser (about e^u/u per unit of u). And a drag that grows like ln x is a medium that thickens, not a mass: nothing here plays the part of a force that the inertia would resist. So "resistance that grows with distance" holds; "inertia" in the mechanical sense still has no counterpart.
- **Prior art (searched 2026-12-14; search summaries and encyclopedia pages only).** Buchstab 1937 and the Dickman function as above; Cheer and Goldston, "A differential delay equation arising from the sieve of Eratosthenes", Math. Comp. 1990, seen as a title in a reference list and not read. Sets of the form {k, k + 1, …} under multiplication were not searched.
- **Test.** None designed.
- **Tier.** [S].

## Y7 [S]: the drag as an absorbing medium; the strong force only through the primon gas (O1)

- **The owner's question.** Can the widening gaps be read through viscosity, or through the strong nuclear force?
- **Absorbing medium: holds, and breaks at a known constant.**
  - *Illet.* Each prime p removes the fraction 1/p of what is left and the fractions multiply. A layered absorber does the same to light, and the transmission is e^(−τ) with optical depth τ. Here τ = Σ 1/p.
  - *Measured (primes to 10⁷).* If the filters were independent, the product over p ≤ √x would give the density of primes near x. Product against the true density in (x/2, x]: 0.1203 against 0.1120 at 10⁴ (ratio 1.074), 0.0810 against 0.0739 at 10⁶ (1.095), 0.0696 against 0.0632 at 10⁷ (1.101). The ratio tends to 2e^(−γ) = 1.123, not to 1.
  - *Breaking point.* The filters are not independent: the medium gives the order of magnitude and the wrong constant. This is the classical failure of the naive sieve heuristic, cited from general knowledge and not searched.
- **Viscosity in the literal sense: no counterpart.** A viscous force is proportional to a velocity, and nothing here has one.
- **Strong force, directly: surface resonance.**
  - "A force that grows with distance" (confinement): the gaps grow, but they hold nothing together; nothing corresponds to quarks never being seen alone.
  - The coupling falls like 1/ln of the energy and the prime density like 1/ln x: a logarithm appears in any process without a scale, so the shared cause is not specific to these two. The project discarded a like reading on 2026-12-12 (renormalisation flow: no fixed point and no flow equation could be named).
- **Strong force, indirectly: an established bridge.** The primon gas (Julia 1990; Spector independently): non-interacting particles with energies ln p, whose partition function is ζ(s). The pole at s = 1 is a Hagedorn temperature, a notion from the physics of strongly interacting particles. Read from an encyclopedia page and search summaries; Julia's "Thermodynamic limit in number theory: Riemann–Beurling gases" (Physica A 203, 1994) was seen as a bibliographic record only. That Julia relates the continuation past that temperature to quark confinement is from a search summary and not checked against the paper.
- **What it gives the owner's word.** In that picture the weight of a prime is ln p, and what gets harder as the numbers grow is the number of states reachable at a given energy. Nothing for the project to add.
- **Test.** None designed.
- **Tier.** [S].

## Y8 [S]: three questions, and the primes as the edges between cones (O5, from the owner)

- **The owner's question.** Are we looking for what makes the primes, or the reverse: how the primes make the other numbers?
- **Three questions, of which one is open.**
  1. *How do the primes make the other numbers?* Settled: every number is a product of primes in one way. The Euler product is this sentence as a formula.
  2. *What makes the primes?* Settled as a definition: nothing makes a prime; an absence defines it. It is a height that the products of smaller numbers do not reach, met while stepping by +1 from 2 (Y5, Y6).
  3. *Why at those places?* Open, and the project's question. The explicit formula turns the places of the primes into the Riemann zeros and back, so "what fixes the places" has an answer (the zeros) that moves the question one level down: what makes the zeros, and what keeps them on one line.
- **The owner's picture.** Every number has a boundary. Joined with others it has a wider one; multiplication widens it by the numbers inside. The places that let one pass between these structures are empty: they are the boundaries of the boundaries, and they are called primes. "Like a light cone: as one advances more sources are added and the cone widens, and the gap between two cones is a prime."
- **What the picture is, exactly (checked numerically).**
  - *The cone of n is its set of multiples.* In the table it is the row of n, the ray of Y1.
  - *The gaps are the sources.* Advance from 2; whenever a point is covered by no earlier cone, make it a source. Up to 10⁶ this makes 168 sources below 1000, all prime, and leaves 78 498 points uncovered, which is π(10⁶). The cones cover 50 % after one source, 66.7 % after two, 77.1 % after four, 84.2 % after ten, 92.2 % after all 168.
  - *The past of a number.* Read divisibility as the order: the past of n is its divisors, its future its multiples. A number is prime exactly when its past is {1} (checked to 2000). This is the same sentence as "the primes have to be counted from 1" in Y6.
- **Claim.** The picture is the sieve of Eratosthenes with the roles named: a cone is a set of multiples, a source is a prime, and a point outside every earlier cone becomes the next source. It answers question 2 and stops there.
- **Illet.** Divisibility is a partial order, and in a partial order "cone" has an exact meaning (everything above a point). Light cones are the cones of the causal order; multiples are the cones of the divisibility order.
- **Breaking point.**
  - A light cone lives in a space of fixed dimension and widens at a fixed rate. The divisibility order has one independent direction for each prime, so its cones open in infinitely many directions and no finite picture holds them.
  - "The gap between two cones" needs the points laid out on a line, and the line is the additive order, which the divisibility order does not contain. Where the uncovered points fall is question 3; the picture shows them and does not place them. This is Y4 again.
  - The topology of this order was already tried: the Björner complex of `kiyas-2026-12-13-topoloji.md`, closed by prior art.
- **Prior art.** Not searched for this seed. The divisibility order and its cones are textbook material, cited from general knowledge.
- **Test.** None designed.
- **Tier.** [S].

## Y9 [H] (was [S]; promoted by the owner on 2026-12-14): a periodic table of the primes predicts behaviour from place, never place from behaviour (O1, from the owner)

- **The owner's intuition, on question 3 of Y8.** The periodic table has its shape because the elements were sorted by properties found on them (weight, numbers of protons and neutrons, ionisation). If the primes had such properties, sorting them might tell why each prime is where it is.
- **What sorting the primes gives (counted, primes to 10⁷).**
  - *Forbidden columns.* Arrange the numbers by their remainder mod 30. Primes above 5 fall in 8 of the 30 columns only (1, 7, 11, 13, 17, 19, 23, 29). A rule of structure, exact.
  - *The allowed columns fill evenly.* Counts: 83 003, 83 104, 83 101, 83 077, 83 107, 83 010, 83 152, 83 022. They differ by less than two parts in a thousand.
  - *The column fixes a property.* A prime is a sum of two squares exactly when it is 1 mod 4 (checked for primes below 5000; Fermat's theorem).
  - *A persistent lean.* Primes that are 3 mod 4 lead those that are 1 mod 4 at 99.95 % of the integers up to 10⁷; the final counts are 332 398 against 332 180.
  - *Neighbours repel.* After a prime ending in 1 the next prime ends in 1 28 312 times, in 3 51 623 times, in 7 53 322 times, in 9 32 846 times.
  - *Patterns have predictable frequencies.* Twin primes to 10⁷: 58 980 counted; the Hardy–Littlewood formula gives 58 755 (twin constant 0.66016, computed here from the primes to 10⁶).
- **Claim.** Sorting works in one direction. Given a prime, its column tells how it behaves; given a column, nothing tells which of its numbers are prime. The table says exactly where primes cannot be, very well how often they occur, and not where.
- **Illet.** A property that depends on p through a remainder is periodic in p, which is the sense in which Mendeleev's table is periodic in the atomic number. The periodic table also runs backwards (a gap in it predicted an element) because every cell is occupied by exactly one element; a residue class is occupied by infinitely many numbers of which a thinning fraction are prime.
- **Breaking point.**
  - The comparison with Mendeleev fails at the prediction of members: no column predicts its next prime.
  - Everything counted above is known. The lean is Chebyshev's bias (Rubinstein and Sarnak, Experimental Mathematics 3 (1994); a later survey gives the logarithmic density of the 3-mod-4 lead as about 0.9959, a different measure from the plain 99.95 % counted here). The repulsion of last digits is Lemke Oliver and Soundararajan, arXiv:1603.03720 (PNAS 2016). The twin count is the Hardy–Littlewood conjecture, not a theorem.
  - That the column rule has a reason (how a prime splits in another number system is fixed by its residue class: reciprocity laws), and that for richer properties the rule stops being periodic and is answered by frequencies (Chebotarev; the Langlands programme), is stated from general knowledge and was not searched.
- **Prior art (searched 2026-12-14; search summaries only).** The two papers above; the Rubinstein–Sarnak text itself was not seen.
- **What is left for the project.** One table of this kind is already in the repository: the Fermat quotient table of `kiyas-2026-12-13-fermat-tablosu.md`. Whether several such attributes taken together narrow the place of a prime beyond its density is a question this seed raises and does not design a test for.
- **Tier.** [S]: no refutation designed; the measurements are reproductions.
- **Amendment, 2026-12-14, later the same day: the question above was tested.** The lines above are left as written.
  - *Form of the test.* "Narrow the place" was made measurable as the gain in bits, on held-out primes, in predicting the gap to the next prime when an attribute of p is added to its column mod 210. Three preregistered runs: `ks67-protocol-2026-12-14.md`, `ks68-protocol-2026-12-14.md`, `ks69-protocol-2026-12-14.md`, each with a results page beside it.
  - *KS-67 (10⁷ to 3·10⁷).* The planted gate failed: it read raw gains, which include the cost of extra cells. No prediction read.
  - *KS-68 (3·10⁷ to 5·10⁷).* The Fermat quotients showed no gain, as predicted. The cubic attributes showed 0.007 bits and that prediction is recorded as failed; a post-hoc diagnostic traced the gain to a shuffle that broke the tie between attribute and column.
  - *KS-69 (7·10⁷ to 9·10⁷), shuffles inside the column.* Five gates passed, all predictions held. Of the 4.46 bits of the next gap (first written here as 4.38, a figure typed from memory of the earlier runs; the results file says 4.46), the columns mod 30 and mod 210 remove 1.15; the gap before p removes 0.0016; the Fermat quotients to bases 2 and 3 and the cubic character of 2 and 3 (whether the base is a cube mod p) remove nothing above 0.0005. A planted 0.003 bits with the structure of the cubic attributes was seen, and an empty attribute of that structure showed nothing.
  - *What this does to the claim.* "Behaviour from place, never place from behaviour" survived the one refutation designed for it. It was tested on four attributes, one target, one resolution; a null is "below 0.0005 bits", and nothing is said about attributes not tried.
  - *What this does not do.* It does not touch question 3 of Y8. That a non-periodic attribute fails to move the next gap is what the known heuristics would lead one to expect (stated from general knowledge, not searched); the runs put a number on it and found no surprise.
  - *Tier.* Left at [S] here. The seed now has a refutation that was run and survived; whether that makes it a registry entry is the owner's decision, not this file's.
- **Promotion, 2026-12-14: [S] → [H], decided by the owner.**
  - *What is promoted.* The claim in the form KS-69 tested: once the column of p mod 210 is known, the Fermat quotients to bases 2 and 3 and the cubic character of 2 and 3 do not move the distribution of the next gap by 0.0005 bits or more.
  - *What carries it.* One preregistered run in which all gates and predictions held (KS-69), after two runs whose instrument failed (KS-67, KS-68). Arbiter: runtime; protocol and code by the same author.
  - *What is not promoted.* The general sentence "never place from behaviour". Four attributes, one range, one resolution, one target were tried; the general sentence stays a reading.
  - *What would demote it.* A non-periodic attribute that shows a gain under the KS-69 instrument with its controls passing, on two disjoint ranges.

## Discards

- **"The surface is a topological map with holes at the primes."** No illet. The surface is a graph over the plane and has no holes; the complex whose holes do count something is Björner's, and that was closed on 2026-12-13.
- **Gaussian curvature of the saddle as an arithmetic invariant.** It is −1/(1 + x² + y²)², the same for every table of a bilinear form, and it vanishes in log coordinates.
- **Volume of the stack under the hyperbola as a new statistic.** It is Σ_{mn ≤ x} mn, a weighted divisor sum with generating series ζ(s − 1)². Same zeros, shifted; a 1D reduction in the sense of Z4.
- **"The gap mn − (m + n) depends on m − n alone."** It does not: (3, 5) and (4, 6) have the same difference and gaps 7 and 14. The gap is (m − 1)(n − 1) − 1; the difference enters only together with the sum.
- **"The sieve as a mechanical system with a moment of inertia", in the literal sense.** No illet: the factors 1 − 1/p multiply; no squared distance, no axis, no force. The owner's own meaning (gaps that widen as the numbers grow) is not discarded; it is the amendment to Y6.
- **Viscosity, literally.** No velocity for the force to be proportional to (Y7).
- **Confinement, and the 1/ln of the running coupling.** Surface resonance (Y7): no bound object, and the logarithm is generic.
- **"A prime is the edge of a light cone" as geometry.** No metric and no fixed dimension to give the cone an opening angle (Y8). Kept only as the order-theoretic cone.
- **"Sort by enough properties and the positions follow."** No illet: every property found so far is read off from the prime, so it cannot say which number is one (Y9).
- **A fixed-height third axis.** Taking logarithms does this (log mn = log m + log n) and returns the explicit formula, which the project already measures.

## Symmetry

Y4 cuts against the batch and against the question as asked. Y1 and Y2 both end in "the same object".

## Pair pass

| Pair | Relation |
|---|---|
| Y1–Y2 | shared_illet (bilinearity of xy) |
| Y1–Y4 | shared_illet (the column is determined by the cell) |
| Y2–Y4 | independent |
| Y1–Y3 | independent |
| Y2–Y3 | independent |
| Y3–Y4 | depends_on (Y3 is the setting in which Y4's separation is made into a structure) |
| Y4–Y5 | shared_illet (the interaction of the two operations; Y5 names the element that carries it) |
| Y2–Y5 | same_test (both rest on the polarisation identity, already checked) |
| Y1–Y5 | independent |
| Y3–Y5 | independent |
| Y5–Y6 | shared_illet (the additive start: Y5 names the step, Y6 shows that its origin cannot be moved) |
| Y4–Y6 | independent |
| Y1–Y6 | independent |
| Y2–Y6 | independent |
| Y3–Y6 | independent |
| Y6–Y7 | depends_on (Y7 reads the growing drag measured in Y6's amendment) |
| Y3–Y7 | independent (both end in prior art, of different kinds) |
| Y1–Y7, Y2–Y7, Y4–Y7, Y5–Y7 | independent |
| Y6–Y8 | shared_illet (a prime is what has only 1 below it; Y6 says it as an origin, Y8 as a past) |
| Y4–Y8 | shared_illet (the additive line is what the multiplicative order does not contain) |
| Y1–Y8 | same_test (the cone of n is the ruling of Y1) |
| Y7–Y8 | same_test (the covered fraction is the product measured in Y7) |
| Y2–Y8, Y3–Y8, Y5–Y8 | independent |
| Y8–Y9 | depends_on (Y9 is an attempt at question 3 of Y8) |
| Y7–Y9 | shared_illet (density without position: the medium of Y7 and the even columns of Y9) |
| Y1–Y9, Y2–Y9, Y3–Y9, Y4–Y9, Y5–Y9, Y6–Y9 | independent |

Nine seeds, no [H-aday], no bet to register. Y4, Y5, Y6 and Y8 turn around one premise; Y7 hangs on Y6. Y1 to Y8 restate question 2 of Y8 in different pictures. Y9 is the only one that reaches towards question 3, and what it reaches is the known part: frequencies, not places. The batch is a reading, not a programme.

Added later on 2026-12-14: Y9 did become a bet. It was registered and run as KS-67, KS-68 and KS-69 (see the amendment under Y9). The sentence "no bet to register" was true when written.

## Base rate (AD6)

Of the project's attempts to find a second dimension in the table itself (Z1–Z4, T1–T2, the ikinci-yön batch), none produced a statistic that survived; each ended in a one-dimensional reduction or in prior art. This batch ends the same way, and was expected to.

## Arbiter

author. No threshold is proposed, so none is needed. The numerical checks above are identities run in Python (ranges stated); they confirm arithmetic, not a hypothesis.

## Source of refuted patterns

Consulted: the discards and closed seeds of `kiyas-2026-12-13-iki-boyut.md`, `kiyas-2026-12-13-topoloji.md` and `kiyas-2026-12-13-pozitiflik.md`. No registry export was run.

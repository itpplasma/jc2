# New ideas for the live red nodes

High-level only. Not proofs, not graph status, not a second queue.
Each list is ordered: the first item is the one to develop first.
These are meant to be different from the BP23 bank CR/CI/CT/CC/AT/CV/EN
and from the (3,4) chart theorem already written down. If an item is
only a rename of a failed shortcut, it does not belong here.

The seven red notes are the ones still open after the mate/infinity
compression: rank-zero, I=2 descent, same-tube generation, the mate
cokernel, labelled transport, the coupled word, and the universal
source incompatibility that has to sit on top of them.

Cross-priority, if only a few get developed:

1. Mate 1 — the second Keller derivation kills torsion in the cokernel of \(H_P\).
2. Transport 1 — a plane-curve splice diagram is a tree, so the gluing has no cycle and no cocycle.
3. Universal 1 — Theorem E's pole cycle type versus imprimitivity of the monodromy.
4. Coupled 1 — the same monodromy word written at the pole sections and in the \(Q\)-bounded region.
5. Rank-zero 1 — a rank-zero point cannot lie on a smooth affine-line normalization.
6. Same-tube 1 — after foreign meridians act as the identity, a single tube is cyclic and falls into the chart.
7. I=2 1 — the two multiplicity patterns are one rank-zero collision, so one argument covers both.
8. Mate 2 — residues of the time form on D-type dicriticals sum to zero and are each positive.
9. Coupled 2 — the passport must preserve the intersection form of one fibre of \(P\).
10. Universal 2 — induct on the largest pole order \(n_E\).

---

## Rank-zero forcing

The survivor in the reviewed one-prime sector has at least one finite point of the missing prime where the normalizer is not rank one. The all-index non-Keller family is the control. Ideas here have to use that drop, not a smooth coordinate along the whole prime.

1. **Affine-line incompatibility.** A smooth missing prime normalized by \(\mathbb A^1\) has trivial conormal. Rank zero means the conormal stalk at that point is not free of rank one. Those two statements cannot hold together. If this is made precise for the actual module whose rank was computed in the rank-one theorem, the one-prime rank-zero residual is empty and the sector closes.

2. **Parity of the conductor.** On the equality face the Jacobian vanishes to order \(e-1\) along the missing prime. At a rank-zero point the conductor of the normalization is a power of the maximal ideal whose length is even (two branches, or a cusp of even multiplicity). An odd order \(e-1\) cannot match an even conductor length. The control family should realize the even length without a constant Jacobian.

3. **Both pencils vanish there.** The rank-zero point is a common base point of the pole divisors of \(x\) and of \(y\). Their local intersection multiplicity is positive and equals the drop in rank. A Keller volume form has no common base point, because \(dx\wedge dy\) would then vanish. This is a local computation in the completed ring of \(Y\), not a global Euler count.

4. **Flat deformation to rank one.** A rank-zero germ sits in a one-parameter deformation whose nearby fibres are rank one. Rank one is already excluded wherever the Keller determinant stays invertible. If the determinant is flat and equal to \(\kappa\) on the special fibre, it stays invertible nearby, and the special fibre is forbidden because the general fibre is. The non-Keller control is the deformation in which \(\kappa\) picks up a zero.

5. **Associated-graded nilpotence.** The two Keller derivations preserve the maximal ideal of the rank-zero point and act on its associated graded. Vanishing of their bracket makes the action a commuting pair of nilpotent linear maps on a two-dimensional graded piece. Two commuting nilpotents on a two-dimensional space have a common kernel line. That line is a tangent direction to the missing prime. Rank zero means there is no such tangent. The two descriptions cannot hold at once.

6. **Samuel multiplicity one.** Constant nonzero Jacobian forces the local ring of the graph of \((P,Q)\) to be regular, hence multiplicity one. A rank-zero point of the missing prime, read in the same completion, has multiplicity greater than one. The comparison is between two presentations of one completed ring, not between two numerical invariants of different spaces.

7. **Quotient versus cusp.** A rank-zero point on a normal surface is a quotient singularity or a cusp of the boundary. A holomorphic volume form that extends and stays nonzero off the boundary kills determinant-one quotients in dimension two (they smooth out) and kills the other quotients (the form would ramify). The only remaining possibility is a cusp. The link of that cusp is a torus knot whose Alexander polynomial must divide the Alexander polynomial of the source cover. For the equality-face degrees that divisibility fails.

8. **Artin obstruction in fixed degree.** The rank-zero jet satisfies the Jacobian equation modulo \(m^N\) for every \(N\), by the formal existence of a local normalizer. Algebraization to a polynomial pair of bounded degree is obstructed in a finite-dimensional vector space of coefficients. The constant \(\kappa\) cuts that space to zero past an explicit \(N\) read off the conductor. This is a finite linear-algebra certificate, not a jet of unbounded order.

9. **Dual of the Kähler jump.** Reflexive differentials on \(Y\) are free on the smooth locus and jump at the rank-zero point. The jump length equals the Jacobian order \(e-1\). Global generation by \(dP\) and \(dQ\), which are regular and independent off \(M\), bounds that length by the number of missing primes. One prime and length \(e-1>0\) overfills the bound.

10. **Rank zero is the support of the mate class.** The cokernel class of \(H_P\) (next note) can be nonzero only at the image of a rank-zero point. A computation that shows this point maps into the finite part of \(D\), combined with branch separation, puts the class on a single missing orbit and forces that orbit to be fixed by a derivation that moves it. One point, three red notes.

11. **Non-free blowup.** Blowing up the rank-zero point once produces an exceptional \(\mathbb P^1\) on which both \(x\) and \(y\) have degree 1. The proper transform of \(M\) meets it in the rank number of points. Rank zero means the proper transform misses the exceptional curve, so \(M\) was already Cartier and the point was smooth. That is the excluded rank-one case. The Keller hypothesis enters as the equality of the two degrees.

12. **Control separation.** Any identity that holds for the all-index non-Keller family must fail when \(dx\wedge dy\) is a unit times \(dP\wedge dQ\). The first such identity is the dependence of the two partials of the conductor generator. Writing that dependence as a \(2\times 2\) determinant reproduces \(\kappa\) and a zero row at the same time.

---

## I=2 global polar descent

The local smooth identity \(e G_0=-\lambda j_0+\Pi_{e-1}\) stays an input. The survivor, if any, passes through a rank-zero point. The two patterns (one triple branch, two double branches) should not be proved twice.

1. **One collision, two patterns.** A triple branch and a pair of double branches meet in a single rank-zero collision with \(I=2\) on both sides. A deformation through Keller maps, Jacobian constantly \(\kappa\), joins them. An obstruction at the collision kills both faces. The non-Keller control is the collision whose Jacobian picks up a simple zero.

2. **Semigoup of the cusp, not the degree of a bundle.** The value semigroup of poles of regular functions at the unique point at infinity of the missing prime is a numerical semigroup of genus related to \(e\). Both \(x\) and \(y\) lie in it, and \(dx\wedge dy\) regular forces every large integer into the semigroup except a gap of length \(e-1\). A semigroup with that gap does not contain two coprime pole orders. Abhyankar–Moh on this semigroup, applied to the pair of pole orders rather than to a single curve in \(\mathbb A^2\), is the contradiction.

3. **Odd cover of an even collision.** The double-branch pattern is a double cover of a smooth branch, branched at the rank-zero point. The cover is anti-invariant for the volume form. Descending the form gives a unit Jacobian on the quotient only if \(e\) is odd. The face relation \(e-J=1\) with \(J=e-1\) makes \(e\) even for every second case. The triple-branch pattern is the quotient, so it dies with the cover.

4. **Residue of one contraction.** Contract \(dx\wedge dy\) by the Euler field of \(x\). The contraction is a meromorphic 1-form on the missing prime. Its residue at the rank-zero point equals \(e-1\), and the sum of all residues on the compactification is zero. The only other pole is infinity, whose residue is fixed by the pole order of \(x\). Those two numbers are equal only for \(e=1\).

5. **Ratio of the two contractions.** The contractions by \(\partial_x\) and by \(\partial_y\) are two sections of the same canonical bundle on the missing prime. Their ratio is the rational function \(dy/dx\) along \(M\). Keller says this ratio equals the ratio of the cofactors of \(dP,dQ\), which is regular and nonconstant only along the branch. A nonconstant rational function on \(\mathbb P^1\) with one pole cannot match a Jacobian cofactor that is a unit on the affine line.

6. **Different is principal.** Relative duality for \(\pi\) identifies the different with \(u^{e-1}\). The dualizing sheaf of \(Y\), pushed to the target, is free of rank one because the target is \(\mathbb A^2\) and \(dP\wedge dQ\) trivializes it. A different that pushes to a free sheaf is principal, generated by a unit. Hence \(e-1=0\).

7. **Newton edge of slope \(-e/(e-1)\).** At the rank-zero point the pair \((h(P,Q),\,J_\Phi)\) has a single Newton edge of that slope. A polynomial parametrization of a branch admits only integer slopes in lowest terms with numerator and denominator coprime to the multiplicity. The fraction \(e/(e-1)\) is already in lowest terms and the denominator is not the multiplicity 3. The edge cannot occur.

8. **Class-field conductor.** A cyclic cover of the affine line of degree \(\mu=3e-1\), ramified only at one finite point and at infinity, has conductor bounded by the order of the different. The Keller different has order \(e-1\). Class-field theory of \(\mathbb A^1\) gives conductor at least \(\mu-1=3e-2\). The inequality \(e-1\ge 3e-2\) fails for \(e>1\).

9. **Line bundle from the wrong end.** Compactify first at the rank-zero point, not at infinity. The section \(G_0\) is then regular at infinity by the polynomial growth of \(P\) and \(Q\), and its only possible zero is the rank-zero point, of order at most \(1\). The local identity needs order \(e-1\). Again \(e=1\) or \(e=2\), and \(e=2\) is a single explicit chart already inside the cubic family.

10. **Tail is a coboundary.** The coframe connection is flat. The polar tail \(\Pi_{e-1}\) is the failure of a connection matrix to extend, so it is a coboundary in the de Rham complex of the punctured neighborhood of the rank-zero point. A coboundary has vanishing residue. The local identity says the residue is \(e\) times the leading coefficient of \(G_0\). Vanishing forces that coefficient to vanish, which reopens the branch as unramified and drops \(I\).

11. **Both patterns have the same semigroup.** Two double branches in one tube have value semigroup generated by \(2\) and an odd integer. One triple branch has semigroup generated by \(3\) and an integer not divisible by \(3\). The Keller form asks both semigroups to contain the same pair of pole orders of \(x\) and \(y\). The only integers in both semigroups are the even multiples of \(3\), which are not coprime, so they cannot be the pole orders of a birational chart.

12. **\(e=2\) is the only numerical survivor and it is a chart.** From several of the above, the face collapses to \(e=2\), \(\mu=5\), \(d=3\). That is one finite chart, of transverse degree small enough to fall under the cubic cascade or a direct resultant. The infinite family in \(e\) should not be carried further until this reduction is checked.

---

## Same-tube generation

Several branches in one tube, one carrier, one generating tuple. Disjoint tubes are already closed. Ideas here use the single torus, not a larger generating set.

1. **Foreign meridians out, then cyclic.** On a missing orbit attached to one branch, every other meridian acts as the identity. Inside one tube the remaining group is generated by the surviving meridian and a longitude that is a word in meridians. The action is therefore cyclic. A cyclic one-prime action is a chart of the kind the integrality theorem already forbids, or a rank-zero chart of the previous note. Same-tube generation is not a separate case once this reduction is written.

2. **Splice node is a monomial.** A same-tube diagram has one node. The edge variable at the node is a monomial in the leaf variables. The Jacobian multiplies along the splice. The node monomial has weighted degree equal to the sum of the leaf degrees only if each leaf has degree 1. Degree 1 leaves are the closed smooth case.

3. **Diagonal word is central, hence one cycle.** In a single solid torus the pure braid group is generated by the full twist. The full twist is central. A central element in a transitive permutation representation is a union of equal cycles. Missing and retained sheets cannot both be nonempty: a central cycle moves a retained sheet into a missing label or fixes everything. Fixing everything means the tube is not active.

4. **Graph manifold and a homology ball.** The complement of a same-tube algebraic link is a graph manifold. Capping it with the affine piece, which is a homology ball, forces every Seifert piece to be a solid torus. A solid torus has cyclic fundamental group. The source cover of a cyclic group is the chart case again.

5. **Alexander divisibility.** The Alexander polynomial of a same-tube link with \(I=2\) is \((t^2-1)^2\) or \(t^2+t+1\), up to the usual normalization. The source cover contributes an Alexander polynomial whose degree is \(\mu-1\). For \(\mu=3e-1\) that degree is \(3e-2\). Neither tube polynomial has a multiple of that degree except small \(e\) that can be listed.

6. **Determinant of the plumbing.** The plumbing form of one tube has determinant equal to the product of the branch multiplicities. The canonical class, trivialized by \(dx\wedge dy\) off the boundary, pairs to \(1\) with each dicritical and to \(e-1\) with the missing transform. The resulting numerical identity fails for multiplicity \(3\) and for two multiplicities \(2\).

7. **One solid torus, one fixed generating set.** Conjugate the whole tuple into one solid torus by an isotopy that exists because the branches are cabled. Inside the torus, generation can be read in the winding filtration. The associated graded is abelian of rank equal to the number of branches. The source budget says the graded rank is \(1\). Hence one branch.

8. **Log point of rank equal to the number of branches.** The tube is a log point whose ghost sheaf has rank \(b\). A log étale cover is Kummer, so the monodromy is abelian. Abelian monodromy on a missing orbit, with foreign meridians trivial, is cyclic of order equal to the surviving ramification. That order is \(e\), and the field degree is \(\mu=3e-1\), which is not a multiple of \(e\) in a way a Kummer extension of the function field allows (\(3e-1\) is coprime to \(e\)).

9. **JSJ piece has a central longitude.** The unique JSJ torus of a same-tube link carries a longitude that is central in the adjacent Seifert piece. Centrality in the source representation means the longitude acts as a deck transformation that commutes with every meridian. Branch separation says it acts as a power of one meridian. A power of one meridian is central in the whole tuple only if every other meridian commutes with it strictly, which the tube linking numbers forbid unless those linking numbers are zero.

10. **Handlebody representation.** Fill the tube by one singular disk. The source sheets extend across the handlebody if and only if the tube word is trivial in the permutation group. The budget says the word is a product of \(b\) nontrivial cycles. A single disk kills one cycle, not \(b\) cycles, unless \(b=1\).

11. **Same tube means the dual graph is a star.** A star has no \(H^1\). Every cocycle used to glue local monodromies is zero (see transport 1). Generation is then ordinary generation by the elements already known, and the budget identity applies without a leak term. The leak term was the only reason the budget did not close.

12. **Linking matrix has rank one.** Same-tube linking numbers are all equal to one contact order. The matrix has rank one. A permutation representation whose fixed-sheet pairings reproduce a rank-one matrix cannot have two disjoint nontrivial retained sets. This is the overlap statement for this note, proved from the matrix rank rather than from a search.

---

## Mate cokernel

One equation \(H_P(g)=-\operatorname{div} V_0\) on \(\mathbb C[x,y]\), with \(H_P\) the fibre derivation of \(P\). Theorem E, conditionally, puts every irregularity in the \(Q\)-bounded region. \(P\)-only data are not an idea. The constant case of the equation is the existence of a polynomial mate.

1. **The second derivation kills torsion.** \(H_Q\) commutes with \(H_P\) and preserves its cokernel. A torsion class over \(\mathbb C[P]\) is supported on finitely many fibres. \(H_Q\) moves the base of those fibres unless the support is a critical point of \((P,Q)\). There is no critical point. Hence the cokernel is torsion-free. Combined with finite generation (idea 2) and the fact that \(\mathbb C[P]\) is a PID, the cokernel is free. A free cokernel for a derivation that already hits a constant on the fraction field is zero, so a polynomial \(g\) exists. This is the idea most worth writing carefully. The gaps to name at once are finite generation, and the precise module structure over \(\mathbb C[P]\).

2. **Finite generation from Theorem E.** Pole orders are constant across all fibres, so the filtration by pole order at the sections is \(H_P\)-stable and lowers degree by 1. The associated graded is a derivation on a fixed cyclic cover of the line. Its cokernel is finite-dimensional. The only classes that can survive in the limit are the graded pieces already accounted for, and there are finitely many of them. This is the finite-generation lemma idea 1 needs.

3. **Positive residues that sum to zero.** On a compactified smooth fibre the time form has residues at the pole sections and at the \(Q\)-bounded ends. The pole residues are the orders \(n_E\), constant by Theorem E. Their sum is \(\mu\). The global residue theorem makes the \(Q\)-bounded residues sum to \(-\mu\). Each \(Q\)-bounded residue equals \(1-e_j\) or \(e_j-1\) from the dicritical dictionary. A sum of positive terms equal to \(\mu\), with each term at most \(\mu-1\), forces a specific partition. The mate exists only for the partition in which every extra residue vanishes, i.e. every \(e_j=1\). That numerical case is the next line of the problem, not the general one.

4. **Graded cokernel dimension \(\mu-b_p\).** In the pole-order filtration, \(H_P\) has graded cokernel of dimension \(n_E-1\) on each section. The total dimension is \(\mu-b_p\). The class \(-\operatorname{div} V_0\) lives in degree 0. Degree 0 is hit if and only if \(\mu=b_p\), hence every \(n_E=1\). A Keller map with all pole orders equal to 1 is the case the chart and the automorphism theory should finish. All larger pole orders are then impossible for a polynomial mate, which is a real exclusion if the graded computation is exact.

5. **Support at the rank-zero image.** The class is zero at every smooth point of every fibre and at every pole section. Its remaining possible support is the image of the rank-zero points of the missing divisor. One point, one class, one local computation. This ties the mate note to rank-zero 10.

6. **Weight contraction when some \(n_E>1\).** Theorem E gives a weight, the pole order, constant on the plane. If the maximum order is at least 2, the weighted degree of \(Q\) along that section is a positive integer that a target shear or a fibrewise substitution lowers. The substitution has to stay polynomial; the candidate is the variable \(w\) with \(w^{n_E}=Q-h(P)\) near that section, cleared by the section being degree one. Each drop lowers \(\max n_E\). The induction ends at \(\max n_E=1\).

7. **Jacobian ideal of a critical-point-free polynomial.** \(\operatorname{div} V_0\) lies in the Jacobian ideal of \(P\) inside \(\mathbb C[x,y]\). For a primitive polynomial with no critical points that ideal is the unit ideal or an ideal supported on the fibre at infinity. Unit ideal means a particular solution exists with denominator 1. Support at infinity means the denominator is a power of the pole sections, whose orders Theorem E makes constant, and a constant order that is a unit in the base ring \(\mathbb C[P]\) is a unit. Again the solution is polynomial.

8. **Self-adjointness.** With respect to \(dx\wedge dy\), the derivation \(H_P\) is skew. Kernel and cokernel are dual. The kernel on the fraction field is \(\mathbb C(P)\). Duality plus the filtration of idea 2 makes the cokernel the dual of \(\mathbb C[P]\) plus a finite skew form. A skew form on a finite group scheme has even length. The length computed from residues in idea 3 is \(\mu-b_p\). Evenness restricts the surviving partitions of \(\mu\).

9. **Characteristic cycle is the conormal of the fibres.** The D-module presented by \(H_P\) has characteristic cycle equal to the conormal bundle of the fibres of \(P\), with multiplicity one, because the symbol is the Hamiltonian of \(P\) and \(P\) has no critical points. A cokernel class that is nonzero gives a second component or a higher multiplicity. Decomposability of a single bracket forbids the second component. Hence the class is zero. The plane enters because the characteristic variety of a derivation on a surface is a surface in a fourfold, and the conormal of a fibration is Lagrangian of a particularly simple kind. In dimension three the characteristic variety can carry the extra components that the known collisions use.

10. **Periods constant on a disk, hence constant.** The integral of the time form along the vanishing cycles in the \(Q\)-bounded region is a holomorphic function of the base value of \(P\) on the complement of the finite set \(D\). Theorem E says the pole-end periods are constant. A holomorphic function on \(\mathbb C\) minus a finite set, with constant limits at the pole ends, is constant. An exact form with constant periods on every cycle of every fibre is the differential of a polynomial, once the pole orders are bounded as Theorem E bounds them.

11. **Two pencils, one cokernel.** Run the same cokernel for \(H_Q\). The two classes live in modules over \(\mathbb C[P]\) and over \(\mathbb C[Q]\). Their summands must agree in \(\mathbb C[x,y]\). The only modules that are both \(\mathbb C[P]\)-finite and \(\mathbb C[Q]\)-finite are the finite-dimensional ones supported at points, which idea 1 already forbids. So both cokernels vanish.

12. **Explicit generator.** A particular rational solution is the integral of the Gelfand–Leray form of \(dP\). Theorem E writes its principal part at each pole section as a finite Laurent polynomial in the section coordinate, with coefficients in \(\mathbb C[P]\). Subtract those principal parts. What remains is regular on every pole section and, by the residue computation, regular on the \(Q\)-bounded ends precisely when every extra residue vanishes. Regular and of controlled growth is polynomial. This is idea 3 written as a construction rather than as a vanishing.

---

## Labelled transport

The cocycle problem for one common boundary isotopy. Plane-curve links are iterated tori. Their splice diagrams are trees. That fact is not yet being used as a vanishing theorem for the cocycle.

1. **A tree has no gluing cycle.** Order the branches by distance from a root of the splice diagram. Each new branch meets the union of the previous ones in a connected set (one edge). Van Kampen in that order has no cocycle, only an amalgamated product along a connected piece. The covering cocycle the programme is constructing is forced to be a coboundary by the shape of an algebraic link. The identity-based stabilizer path is then unique and equal to the identity on each new piece. This should be checked on one collision before it is believed: two branches, one edge, one amalgam.

2. **Keller collisions are equisingular.** Intersection multiplicities of branches are read off orders of the Jacobian and off resultants of the components of \(D\). Both are constant in a family with constant Jacobian. A \(\mu\)-constant family of plane curve multigerms is topologically a product. A finite cover of a product over an interval, with monodromy locally constant, is pulled back from one fibre. Labels do not move.

3. **The obstruction lives in \(H^2\) of an interval.** With coefficients in any sheaf of groups pulled back from the central fibre, the second cohomology of a contractible parameter interval vanishes. A discrete jump would be a change in the number of geometric branches. That number is the number of factors of the reduced equation of \(D\), which is constant. So there is no jump either.

4. **Windings of a polynomial braid are periods.** The motion of the branches in a slice is a braid whose writhe is the integral of a rational 1-form on the parameter interval. The form has poles only at collisions. Between collisions the interval is contractible and the integral from the identity at \(s=0\) is zero. A braid with all windings zero is the constant braid.

5. **Moser field with poles only on \(D\).** The area form \(dx\wedge dy\) determines a unique vector field realizing a prescribed motion of the boundary link. Its poles lie on \(D\). On the retained cover those poles are deleted, so the field is complete there and the retained labels transport. Missing labels are fixed by branch separation, so they transport as names. Completeness is the part CI-03 did not have: this field is not the tangent field \(V\), and it is only asked to exist for a short time.

6. **Peripheral torus, windings zero at the start.** The correction \(q_{\beta,s}\) is a path in a torus. Its two winding numbers are constant in \(s\) and equal to zero at \(s=0\). A path in a torus with zero windings is null-homotopic, not merely peripheral. Null-homotopic corrections do not change the representation.

7. **Free logarithmic derivations lift.** The discriminant of a versal deformation of a plane multigerm is a free divisor. Free divisors have logarithmic derivations that lift to the normalization. The Keller field is logarithmic along \(D\). Its lift is a vector field on the source whose time-\(s\) map is the labelled transport. Existence of the lift is Saito's criterion, a determinant computation in the two logarithmic generators, and in dimension two that determinant is the Jacobian.

8. **Pole ends do not glue.** Theorem E trivializes the local system at every pole section. The only places a label can fail to extend are \(Q\)-bounded ends, and each of those is a single meridian. A single meridian has no overlap with a second chart. Gluing data are empty.

9. **Quasipositive braid, Picard–Lefschetz.** An algebraic link is quasipositive, so the transported monodromy is a product of positive Dehn twists about vanishing cycles of one fibre. Those twists already lie in the group generated by the original tuple. The transported tuple generates the same group and preserves the same retained sets, because each twist is supported on the vanishing cycle of its own branch and branch separation keeps those supports disjoint from foreign missing orbits.

10. **No sheet collision off \(D\).** Sheets of the source meet only over \(D\). An isotopy through embeddings of the complement never makes two retained sheets trade names. The permutation along the isotopy is the identity permutation. What remains is to check the missing names, which are constant by the orbit-separation theorem already proved.

11. **Groupoid on a tree of base points.** Put one base point on each splice edge and one in the exterior. The fundamental groupoid is a tree of groups. A representation of a tree of groups is determined by its values on the groups and by conjugations along edges, with no loop relation. Giving the conjugations at \(s=0\) determines them for all \(s\) by continuity, since the conjugating elements lie in a finite set (the source monodromy is finite). Finite sets have no continuous motion. The conjugations are constant.

12. **One model, then the tree induction.** Prove the cocycle vanishes for a single ordinary double point of two smooth branches, where the splice tree has two leaves. The inductive step across one edge is the amalgam of idea 1. The triple branch is the same induction with a different leaf group, already computed locally. There is no further collision type inside \(I=2\).

---

## Coupled word

The \(\mu=7\) passport survives incidence, commutators, transitivity, and an uncoupled intersection matrix. The next invariant has to be one word in one group, evaluated on that fixed passport. Do not enlarge \(\mu\).

1. **One word, two writings.** The monodromy of a large circle in a fibre of \(P\) is, at the pole ends, the product of cycles of lengths \(n_E\) given by Theorem E. The same circle, read through the \(Q\)-bounded ends, is the product of the local monodromies of \(D\). Those two products are equal in one symmetric group, on one labelled set. The passport has to admit a cycle type \((n_E)\) equal to its finite-branch cycle type. If it does not, it is not geometric. This uses infinity data on the finite passport without a new search.

2. **Preserve the fibre's intersection form.** Vanishing cycles of one fibre carry a skew form. Geometric monodromy lies in the symplectic group of that form. Test the \(\mu=7\) generators against a nondegenerate skew form of rank equal to the first Betti number of the fibre. A representation that survives incidence and fails \(w^\top J w=J\) is not a source monodromy. The form \(J\) is determined by the branch data the passport already carries.

3. **Magnus coefficient of degree 2.** The degree-1 Magnus coefficient is the linking number. An uncoupled intersection matrix can match it and still be nongeometric. The degree-2 coefficient is the triple commutator, read off the first Puiseux pair of each branch and off the cross ratios of three branches in one tube. Compute that integer for the passport. A mismatch is a proof that this passport has no plane-curve realization. A match names the Puiseux data the next word must use.

4. **Positive braid, overlapping supports.** The geometric word is a positive braid word, the Puiseux word of the link. In a positive braid each generator shares a strand with the next. Disjoint retained sets give a braid that is a disjoint union of braids. A disjoint union is not the Puiseux word of a connected tube. Connectedness of the tube is the hypothesis that failed in the disjoint case and holds here. The test on the passport is whether its generators' moved-sets form a connected graph. If they do not, the passport is not a tube.

5. **One Dehn twist for the whole tube.** The tube contributes one Dehn twist, a single permutation, whose cycle type is bounded by \(\mu\) and by the multiplicity. The leak of one element is at most the number of non-fixed sheets of that element. The passport's leak was estimated by summing local leaks. Replacing the sum by one element lowers the leak. If the lowered leak still exceeds the budget, the passport dies. If it fits, the twist's fixed set is the retained set of the whole tube and is one set, so the disjointness of per-branch retained sets is no longer available.

6. **Permutation character versus splice character.** For each pair of meridians the number of common fixed sheets equals a value of the permutation character. The splice diagram determines that character on every peripheral word. The passport's character table on the peripheral subgroup either matches a splice of total multiplicity compatible with \(\mu=7\) or it does not. There are finitely many splice diagrams of that size. This is a finite check with an algebraic target, not a search over larger groups.

7. **Semigroup first, group second.** A plane branch has a value semigroup. Several branches in one tube have a semigroup of contact orders. The passport's cycle lengths must be the generators of such a semigroup. \(\mu=7\) allows very few numerical semigroups of genus compatible with \(I\) and with seven sheets. List them. If none reproduce the passport's cycle index, the passport is excluded by arithmetic.

8. **Closing path meets a retained sheet that another generator moves.** The based point of the complement word lies on a sheet fixed by the closing meridian of one component. Geometric linking says a positive linking number moves that sheet by the other meridian. The passport's fixed-set data either contain such a sheet or they do not. This is one incidence in the existing permutation representation, using the linking number as a lower bound on moved sheets rather than as a matrix entry detached from the action.

9. **Configuration-space class.** The word is a loop in the configuration space of the sheets on one fibre. Its homology class pairs with the discriminant. A geometric loop has pairing equal to the intersection multiplicity. The passport gives a class in the homology of a discrete set, which maps to this homology with a kernel. If the passport's class lands in the kernel and the multiplicity is positive, it is not geometric. The kernel is computable for seven sheets.

10. **Weight filtration mixes branches that touch.** A variation of Hodge structure on the vanishing cohomology of the fibre has a monodromy weight filtration. Branches with positive contact contribute to the same weight graded piece. Disjoint retained sets would split that graded piece into summands the filtration is required to mix. The passport either admits such a mixed filtration or it splits. A split is the disjoint case already set aside.

11. **Gröbner normal form of the link group.** Take the peripheral elements as a leading-word set in the link group. A permutation representation of the passport factors through the group only if every Gröbner reduction preserves the permutations. The first reduction past the commutators is the cable relation. Running it on the fixed generators is a finite rewrite. This is the group-theoretic form of idea 3, and it stays on \(\mu=7\).

12. **Infinity cycle as a checksum.** Add the pole cycles of Theorem E as extra generators that commute with the finite word around a large circle and multiply to the same product. The passport, extended by any partition of 7, either gains this relation or fails it for every partition. If it fails for every partition, no Keller compactification realizes it. Partitions of 7 are few.

---

## Universal source incompatibility

The three mechanisms have to cover every hypothetical source. The ideas here are trichotomies and inductions, not new local invariants.

1. **Pole cycle type versus a block system.** Theorem E gives a permutation of cycle type \((n_E)\) with sum \(\mu\), the monodromy around a large circle in the base of \(P\). A missing orbit is a block for every foreign meridian. A group generated by those meridians and one permutation of known cycle type is either imprimitive, in which case the map factors through a Keller map of lower degree and induction applies, or primitive, in which case a cycle type with a part \(n_E>1\) and a fixed-sheet structure from branch separation contradicts the classification of primitive groups containing a long cycle. The new ingredient relative to older monodromy arguments is the cycle type being the pole-order partition, which is constant and global.

2. **Induct on \(\max n_E\).** If every pole order equals 1, the mate filtration of Mate 4 says the cokernel vanishes or the map is linear. If some order is at least 2, Mate 6 lowers it by a polynomial operation. There is no infinite descending sequence of positive integers. The induction is on one integer attached to the source by Theorem E, not on a degree chosen as a cutoff.

3. **Three tests, one source.** Every source has a rank-zero point, or it does not. If it does not, the reviewed rank-one theorem plus the chart theorem apply. If it does, the mate class is supported there (Mate 5) and the word around it is the coupled word (Coupled 1). A source that survives all three tests has an empty list of properties left. Writing the trichotomy as a lemma, with each branch pointing at a named theorem, is the coverage statement.

4. **Two copies of Theorem E.** Both \(P\) and \(Q\) have pole-section packages. One map \((P,Q)\) has to realize both partitions of \(\mu\) at once. The matrix of contact orders between a \(P\)-section and a \(Q\)-section has a determinant fixed by \(\kappa\). The only matrices with that determinant and with row sums \((n_E)\) and column sums \((m_F)\) are permutation matrices. A permutation matrix means each section of \(P\) meets one section of \(Q\) transversely and the map is an automorphism on the torus at infinity.

5. **Numerical triples from the residual ledger.** The identity \(\sum d_j(e_j-1)=\mu+2g+b_p-2\), together with \(e_j=1\) forced by Mate 3 whenever a mate exists, collapses the right-hand side. The triples \((\mu,g,b_p)\) with \(b_p\ge 2\) and \(g\ge 2\) that satisfy the collapsed identity are a finite explicit list. Coverage of the "mate exists" branch is that list plus the chart. The "mate does not exist" branch is the cokernel being nonzero, which is the contradiction itself.

6. **Resolvent of prime degree.** If \(\mu\) is prime the monodromy is primitive or the extension has a resolvent of degree 1. Prime \(\mu\) plus idea 1 is a direct argument, with no induction. Composite \(\mu\) factors through the block system. The two cases together are all field extensions.

7. **Degree of the different versus degree of the cover.** The different of \(\pi\) has degree \(\sum (e-1)\) over the missing primes. Riemann–Hurwitz for a cover of \(\mathbb A^2\) branched only on \(D\), with the boundary contribution evaluated by Theorem E's sections, gives exactly the known source identity when the cokernel vanishes, and a strictly larger left-hand side when the cokernel has positive length. A larger left-hand side contradicts Riemann–Hurwitz. So the cokernel length is zero.

8. **One integer that drops.** Define the complexity as \(\mu-b_p\), which Mate 4 identifies with the cokernel dimension. A Keller target shear or a source triangular automorphism does not raise it. The operations in Mate 6 lower it. At zero the map is an automorphism. This is a Lyapunov function on the set of Keller maps, taking values in the nonnegative integers.

9. **Missing orbits are the blocks.** Branch separation says each missing orbit is invariant under all meridians but one. That is the definition of a system of blocks once there are two or more orbits. Two or more missing orbits give imprimitivity and a factorization. Exactly one missing orbit is the one-prime chart. Zero missing orbits is \(\mu=1\). There is no fourth source.

10. **Galois closure stays Keller.** The Galois closure of \(L/K\) is generated by the conjugates of \((x,y)\) under the monodromy. Each conjugate satisfies the same Jacobian equation against \((P,Q)\) because the Jacobian is in the ground field. The closure is therefore a Keller cover of higher sheet number but with the same branch locus. Idea 1 applied to the closure, where the cycle type is a sum of the original cycle types, forces the closure to have degree 1. Degree 1 means the original extension was already trivial.

11. **Finite list of partitions.** Theorem E plus \(b_p\ge 2\) and \(\sum n_E=\mu\) and every \(e_j=1\) from the residue constraint leaves a finite set of partitions of each fixed \(\mu\). For each partition the splice diagram is finite in number. Each diagram either produces a chart already excluded or a word that fails Coupled 1. No diagram is left unchecked by a uniform reason rather than by a bound on \(\mu\): the reason is that the partition determines the diagram's node degrees.

12. **Counterexample shape, if the cokernel idea fails.** If a polynomial \(g\) with \(H_P(g)=-\operatorname{div} V_0\) can be nonzero and still Keller, the failure of idea 1 will say which hypothesis broke (finite generation, or torsion-freeness, or freeness over the PID). That broken hypothesis is the shape of a counterexample: a derivation \(H_P\) with a torsion cokernel fixed by \(H_Q\), or an infinitely generated cokernel with bounded pole orders. Either shape is concrete enough to search for in low pole order, and concrete enough to forbid if it contradicts Theorem E's triviality of the pole-end family.

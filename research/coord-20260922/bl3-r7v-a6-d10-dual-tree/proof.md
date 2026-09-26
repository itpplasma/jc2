# R7(v) sole-active A_6 datum: the Z-link lattice lemma kills both RF cases (d=10, d=20)

- MECHANISM: dual tree of a compactification V of the resolved normalization Y~ (Y = X u Z, X = C^2).
  The two Z-points over the cusps of W are singular points of Y hanging off the single boundary
  curve Z-bar. Ramanujam unimodularity of the boundary lattice of C^2 forces the direct sum of their
  local discriminant groups into Q/Z, so that sum must be cyclic. Both groups have even order.
- CLAIM. (LAT, any Keller-type source) Let Y be a normal surface containing X = C^2, with Y \ X = Z
  an irreducible curve, and let z_1..z_k be the singular points of Y. Then the sum of the local
  discriminant groups A(z_1) + ... + A(z_k) embeds in Q/Z, so it is cyclic. (A(z) = coker of the
  resolution intersection matrix, which is H_1(link) when that group is finite.)
  (EX) In the PIN datum (W=(t^3-3t,q), 5|d, 3 does not divide d), let the cusps be (2,n_+) and (2,n_-).
  Then A(z_+-) = Z/(2n_+-/3). So the datum is EXCLUDED whenever n_+,n_- <= 39. This covers every
  admissible cusp at d=10 (n in {3,9,15}) and at d=20 (n <= 37). Both RF cases (i) and (ii) die, and so
  does every other fibre configuration. (CONN, second route, for case (i) only) Every Y_c = pi^-1{x=c}
  is connected. A fibre component C1 = A^1 would be closed in Y and disjoint from Z, which is impossible.
- STATUS: LAT, CONN: AUTHOR-PROOF, unreviewed (standard topology plus lattice algebra, s.1-s.2).
  Local groups: EXACT-COMPUTATION-SCOPED on two independent engines (GAP link_h1*.g, pure-Python
  Reidemeister-Schreier with Smith normal form link_h1_rs.py; they agree for n=3,...,39). n=3 also
  has an algebraic model: the G_4 quotient gives an A_1 point, so A = Z/2. EX is AUTHOR-PROOF,
  CONDITIONAL on PIN (P0)-(P3) at its reviewed scope. RF is NOT used.
- BASE: 6f7457273d3d3a637288bb9f4e9ca7e8e2fbcf12 (main). Writes only this directory.
- CELL: FA/08 R7(v), audit hole H3. FA/17 s.3 R7(v) and s.5 attack 5: smallest instance d=10.
- DEPENDS-ON: PIN (P2): u=0, f=1 (Y\X = Z only); both cusps of W unibranch (2,n) with n = 3 mod 6;
  local A_4 on |O|=4 with 3-cycle meridians. [SA3]/MG, and Theorem A (Z has bijective normalization
  A^1; here only Z != empty is used). Standard: Ramanujam (H_2(V) is free on the boundary components,
  and the form is unimodular), Grauert-Remmert (a germ cover is fixed by its monodromy), Stein
  factorisation. Genus formula for the degree-d rational curve W (s.3).
- CONTROLS (first failing line):
  C x C* pairs and RK maps: source not C^2. Then H^1(X) != 0, the boundary classes are not a unimodular
    basis, and LAT fails at line (U) of s.1.
  fold W=(z^3+wz,w): finite map, so Y = C^2 is smooth, with no missing curve and no singular point.
    EX fails at (L) of s.3 (the fold cusp monodromy is S_3 by transpositions, not A_4 by 3-cycles).
  Danielewski A^2 -> Y_(l+1): target not A^2, so there is no pencil {x=c}, no PIN datum, and no cusp
    germ with the A_4 3-cycle monodromy. EX fails at (L). LAT itself is not contradicted: it only
    restricts singular points on an irreducible complement of C^2.
  Briancon: no mate, so there is no F, no Y and no Z. It fails before s.1.
  3D control (control-normalization.md): the missing set is a surface, and V has dimension 6. H_3 of V
    carries a skew form, and no discriminant-group gluing of point singularities on one boundary
    curve exists. (U) has no analogue, and the decisive step is 2-dimensional: a symmetric
    unimodular H_2 spanned by curves.
  Sanity (consistent, not computed): P(1,a,b) \ {x=0} = C^2. The line {x=0} carries singular points
    of orders a and b, which LAT forces to be coprime. That is exactly the well-formedness condition.
- FIRST GAP: every d with a cusp n > 39 needs |A_n| even. An odd-degree transfer sketch is in s.3,
  but finiteness of H_1 is open there. Fresh independent review of LAT and EX.
- NON-CLAIMS: no JC2 claim; no statement outside the PIN datum; no d > 20 without the n-condition;
  RF (unreviewed) is not needed; the Astra d=10 CAS strata are not duplicated.

## 1. Lemma LAT (Z-link lattice lemma), AUTHOR-PROOF
Let Y~ be a resolution of Y. It is an isomorphism over X, and Gamma_i is the exceptional set over z_i.
Let V be a smooth projective compactification of Y~ (resolve only at infinity). D := V \ C^2 has
irreducible components: those at infinity, the strict transform Zb of Z, and all components of the
Gamma_i. From H_k(V,D) = H^{4-k}(C^2) = 0 for k=2,3, H_2(D) = Z^#D maps isomorphically onto H_2(V).
V is a closed 4-manifold, so the Gram matrix G of the D-components is unimodular. (U)
Gamma_i is compact in Y~ and disjoint from Gamma_j (j != i) and from V \ Y~. So its components meet
no D-component except each other and Zb. Let L_i be the span of the components of Gamma_i. It is
negative definite (Mumford), with A_i = L_i^*/L_i = coker(G_Gamma_i).
Take lambda_i in L_i^* for each i and put lambda = sum lambda_i. Then lambda.E is an integer for
every E in any Gamma_j, and lambda.D_j = 0 for components at infinity. Also
lambda.Zb = sum_i lambda_i.Zb. Define phi_i : A_i -> Q/Z by phi_i(lambda_i) = lambda_i.Zb mod Z. It is
well defined because L_i.Zb lies in Z. If sum phi_i(lambda_i) = 0, then lambda lies in N^*, which is N
by (U). Since N is free on the D-components, every lambda_i lies in L_i. Hence the map
(+)phi_i : (+)A_i -> Q/Z is injective. Finite subgroups of Q/Z are cyclic. QED.
Remark. The sum is cyclic exactly when every A_i is cyclic and the orders are pairwise coprime. Two
A_1 points on Z already fail: E_+ - E_- is 2-divisible, since the rows of G for E_+ and E_- agree mod 2.

## 2. Lemma CONN (case (i), independent second route), AUTHOR-PROOF
Blow up p_y = [0:1:0] to get F_1 -> P^1, whose fibres are the strict transforms of Lbar_c. Let Y' be
the normalization of F_1 in C(X). W has no vertical asymptote (x(t) -> oo), so near q_c on the
exceptional curve E the branch locus is E alone. Y' is then a disjoint union of smooth cyclic germs
over q_c, each carrying one branch of the fibre. Generic Y_c is connected (PIN P0). By Stein
factorisation, Y' -> P^1 has connected fibres, and fibre_c = Y_c u (points over q_c) has as many
connected components as Y_c. So Y_c is connected for every c. In case (i), C1 = A^1 -> L_c is an
isomorphism, hence proper, so C1 is closed in Y. It does not meet Z (C1 lies in X), and it does not meet
C5 (P has no critical points). So Y_c = C1 u closure(C5) is disconnected, a contradiction. Case (ii)
is not reached by CONN: C1bar and C5bar meet at z_w.

## 3. Application EX to the PIN datum
Setup. PIN (P2) gives u=0, and [SA3] gives f=1, so Y \ X = Z. The Z-points z_+ over w (t=-1, x=2)
and z_- over w' (t=1, x=-2) are distinct. Each cusp is unibranch of type (2,n), with n = 2m+1 = 3 mod 6,
and its local monodromy on the Z-orbit O (|O| = 4) is transitive, with meridians acting as 3-cycles.
(L) Local rep is unique. For n = 3, all 24 transitive 3-cycle pairs with aba=bab form ONE
S_4-conjugacy class, and ab is always a 3-cycle (cusp_local_rep.py). For n = 2k+1 = 3 mod 6 we have
k = 1 mod 3. The T(2,n) relation (ab)^k a = b(ab)^k then reads aba = bab if ab has order 3. If ab
has order 1, then b = a^-1. If ab has order 2, the relation is a = b (k even) or aba = bab (k odd,
where the n=3 list shows that ab has order 3). None of these cases is transitive. So the same class
serves every n. By Grauert-Remmert, the germ (Y,z_+-) is determined by n.
Local groups (EXACT, two engines). H_1(link) is finite and equals Z/(2n/3) for n = 3,9,...,39
(link_h1_more.log from GAP, link_h1_rs.log from pure Python; both enumerate every transitive rep).
Controls: n = 5, 7, 11 have no rep, which agrees with PIN. Third route for n = 3: G_4 = SL(2,3) is a
reflection group with degrees 4 and 6. Its discriminant is the cusp u^3 = v^2, and its meridian maps
to an order-3 reflection r. The action on the 4 cosets of H = <r,-1> (order 6) is the rep above. So
(Y,z) = C^2/H = (C^2/<r>)/(+-1) is an A_1 point, and A = Z/2. This agrees with the engines.
Cusp range. W-bar has degree d and is rational. Its only point at infinity is [0:1:0], one branch
with semigroup <d-3,d> (gcd 1 because 3 does not divide d), so delta_oo = (d-4)(d-1)/2. Hence
affine delta = (d-1)(d-2)/2 - delta_oo = d-1, and each cusp has m <= d-2, i.e. n <= 2d-3.
At d=10: n <= 17, so n is in {3,9,15}. At d=20: n <= 37. Both lie inside the verified range.
Conclusion. A(z_+) + A(z_-) = Z/(2n_+/3) + Z/(2n_-/3) contains Z/2 + Z/2, which is not cyclic,
contradicting LAT. The A_6 datum is excluded at d=10 and d=20. Both RF cases fall, together with any
fibre configuration: RF's dichotomy is never used. The input that sees the global source X = A^2 is
(U), the unimodular boundary lattice of C^2 (Ramanujam).
All-d sketch (NOT proved). Put phi(x,y) = (x^k, y), where k = n/3 is odd. phi pulls the (2,3) cusp
back to the (2,n) cusp. A sector argument in a line {y=y0} shows the pulled-back monodromy contains
the three basic (2,3) meridians, so it is transitive, and by (L) it is the datum's rep. So (Y,z_n)
maps with odd degree k onto the A_1 germ. By the transfer, H^1(link_n; F_2) is nonzero. Missing:
finiteness of H_1(link_n), i.e. that the Z/2 lies in coker(G_Gamma). This is the FIRST GAP for
d >= 25 (only cusps with n > 39 need it).

## 4. What this retires and hands on
Retires R7(v) sole-active A_6 at d=10 and d=20, conditional on PIN's reviewed scope, pending fresh
review of LAT/EX. The remaining open part is d >= 25 with a cusp n > 39, which needs the all-d
sketch. LAT is reusable: any R-cell whose normalization has ONE missing curve Z (Y \ C^2 = Z) and two
singular Z-points with non-coprime local class groups dies. Candidates: other R7 sole-active cells
with u=0, f=1. Case (ii) dual-tree setup is s.1: Gamma_+- hang off Zb in the boundary tree of V.
Files: cusp_local_rep.py(.log), link_h1.g(.log), link_h1_more.g(.log), link_h1_rs.py(.log); all < 2 s.

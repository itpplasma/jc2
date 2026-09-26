# Row 8c via Morrow/Ramanujam boundary trees: the (N) leaf is realised on the source side (bb2)

- CLAIM: Source-side data cannot give row 8c, whatever Morrow/Ramanujam argument is used. There is an explicit SNC compactification Xbar of X = A^2_(f,u) with these properties.
  Y := Xbar - B is smooth, and Y - X = M ~ A^1. The boundary B u Mbar is a tree of 12 rational curves (det -1, signature (1,11)).
  Mbar is a leaf with twig [b; a_1,a_2,a_3] = [1; 1,2,4] to a node N. Its canonical coefficients kappa = ord(df^du) are (2,1,-2,-5,-16) on Mbar, E1, E2, E3, N,
  so kappa_Mbar = e-1 with e = 3. Regular functions P, Q on Y have pole orders 0 on Mbar, (2,3) on E1, E2 and E3, and (6,9) = 3(2,3) on N.
  This is exactly the w9r3 (N) leaf: (o, k/g, c) = (3, 7, 4) and s_N = 3 s_1. The chain is not contractible.
  So "X = A^2, Y - X a union of A^1's, boundary tree, adjunction and pole orders => s_N = s_1" is FALSE. The first failing tree is the (N) leaf itself.
- STATUS: REFUTED (the mechanism's implication), EXACT-COMPUTATION-SCOPED (check_tree.py / check_tree.log). The two paths are independent:
  a tree built by blow-ups and adjunction, and an analytic ord of df^du in explicit charts. Row 8c itself stays OPEN. No exclusion is claimed.
- BASE: dceb9de8 (other bb2-* directories untracked; only this directory written).
- CELL: FA/08 row 8c (CAP_hM row 8, o=1 / e_j | k_j), shared gate for R5(ii) hM=1, R6 depth>=2 and sole-active R7.
- MECHANISM: the source compactification tree (Morrow 1973; Ramanujam 1971), plus adjunction kappa_Mbar = e-1, plus the pole-order relations M v = z >= 0 along the twig.
- DEPENDS-ON: Fable (A) dictionary (R/fable-row8c/advice.md, AUTHOR-READING) only to name (o,k/g,c). The counter-model itself is self-contained:
  it shows s_N = 3 s_1 directly for a function regular on Y.
- CONTROLS. C*xC pairs: the boundary form of P1xP1 - (2 fibres + section) has det 0, so the unique solve for kappa (s.2 line "det -1") fails.
  Danielewski A^2 -> Y_(l+1) (review-luna): this is source-side too, so it passes every line here. That is the point: the mechanism is blind to the target.
  Fold cusp W: hM = 0, no Mbar, void. Briancon: no mate. 3D control: no boundary curve tree; s.1 has no analogue. RK maps: the source is not A^2, so s.1 fails.
- FIRST GAP: a proof of o = 1 must use the map F itself. Possible inputs: algebraic independence and dP^dQ = df^du with finiteness of Y -> A^2 of index e along M,
  the corner term u^k w^e of P, or Fable (B). The model pair has P^3 = Q^2, so it passes every twig and node valuation test but is not a Keller pair.
- NON-CLAIMS: no JC2 statement; no review; Morrow's classification is NOT quote-checked. The PDF is not in the repo; RECALLED reference: J. A. Morrow,
  "Minimal normal compactifications of C^2", Rice Univ. Studies 59 (1973), no. 1, 97-112. The construction below does not use it.

## 1. The compactification (explicit)
P^2 with affine coordinates (x',y'), line at infinity L (+1), Gamma = {x'=0} (+1), p = (0,0).
(a) Gamma branch at p: blow up p (Ea), then the corner of Gamma' three times (Eb, Ec, Ed). The monomial weights (v(x'),v(y')) are (1,1), (2,1), (3,1), (4,1).
(b) Branch of the curve y' = 0 at p: blow up (1,2), (1,3), (1,4), (1,5); call the last one E5. On the chart (x',u) with y' = x'^5 u, E5 = {x'=0}.
(c) Blow up a free point of Ed (leaf G), so that N := Ed is a node with neighbours Gamma', Ec, G.
(d) Elementary transformation at L cap Gamma': blow up that corner (E2), then the corner L cap E2 (E1); contract L (now a -1 leaf); blow up a free point of E1 (Mbar).
Then X := Xbar - (all curves except E5) = {x' != 0} u (E5 - E5 cap B4) is the chart A^2_(x',u), so X = A^2_(f,u) with f = x'.
All centres lie in the boundary, or on E5 away from X, so X is unchanged by (c) and (d). Y = X u M with M = Mbar - {pt} ~ A^1 closed in Y, and Y is smooth.
Twig from Mbar: Mbar(-1) - E1(-1) - E2(-2) - E3 := Gamma'(-4) - N. Gamma' carries 4 blow-ups from (a) and 1 from (d).
Other weights (check_tree.log): Ea -3, Eb Ec Ed -2, B2 B3 B4 -2, G -1.

## 2. Invariants (two paths, check_tree.py)
Path 1 builds the weighted tree from the operation list and solves K.E = -2-E^2 on the unimodular boundary lattice. The result is
det -1 and signature (1,11). kappa is Mbar 2, E1 1, E2 -2, Gamma' -5, N -16; Ea -4, Eb -8, Ec -12, B2 -3, B3 -2, B4 -1, G -15.
Path 2 uses no tree data. For each curve E it writes a birational chart (z1,z2) with E = {z1=0}. Examples: Ed is x' = z1^4 z2, y' = z1.
Mbar is a = x'/y' = z1, t = 1/y' = z1^2 (l0 + z1 z2). The path substitutes f = x', u = y'/x'^5 and takes ord_z1 det d(f,u)/d(z1,z2).
Path 2 gives the same kappa on all 12 boundary curves, and kappa(E5) = 0. That is the correct value, since E5 meets X, where df^du has no zeros.
Twig continuants from the Mbar end: o = K(1,2,4) = 3, k/g = K(2,4) = 7, c = K(2,4) - b K(1,2,4) = 4.
This matches the (N) leaf of w9r3: (r,s) = (2,3), e = 3, g = 1, k = 3b+4 = 7, c = (r+s-1)/g = 4.
Adjunction check (Fable): kappa_E1 = be-2 = 1 and kappa_N = -o(r+s)-1 = -16, both reproduced.
Pole orders, with l0 the free point on E1, lambda = f^3 u = t/a^2 the E1 coordinate, P = f^2 (f^3 u - l0)^2 and Q = f^3 (f^3 u - l0)^3.
ord(P,Q) is (0,0) on Mbar, (-2,-3) on E1, E2 and Gamma', and (-6,-9) on N. So P, Q are regular on Y, Q|M has degree 3 = s, and s_N = 9 = o s_1.
The linear relations M v = z along the twig hold with z = 0 on E1..E3, as in Fable's derivation.

## 3. Why the elementary transformation is forced (structure lemma, author proof)
Given any compactification containing the (N) twig with kappa_Mbar = 2, contract Mbar and apply one elementary transformation at the 0-leaf E1.
Then contract E2. The result is a +1 leaf L' with kappa = 2, adjacent to E3(-3) with kappa -5. The linear system |L'| is a birational morphism pi: Xbar' -> P^2 with pi^*(line) = L'.
Every other boundary curve lies over A^2. Only E3 meets L', so pi(E3) is a line Gamma (L'.E3 = 1) and all other boundary curves are pi-exceptional over Gamma.
Hence pi|X is birational and an isomorphism over A^2 - Gamma. So X - pi^-1(Gamma) ~ C x C^*, and pi^-1(Gamma) cap X is a coordinate line {f=0}
(the complement C x C^* forces an irreducible curve ~ A^1; then Abhyankar-Moh-Suzuki, RECALLED).
Birationality then gives pi|X = (f, c f^j u + beta(f)). Comparing ord_L'(df^du) = -3 + j with kappa_L' = 2 gives j = 5 = r+s.
So up to coordinates every realisation of the (N) twig is the affine modification of s.1 with beta arbitrary. The node side can be enlarged freely by further boundary blow-ups.
This lemma is not needed for the refutation (s.1-2 is explicit), but it locates the gap.
The source side of o > 1 is always this degree-5 affine modification, and only the map F can exclude it.

## 4. Consequence for row 8c
Fable (A) is a correct dictionary on this model: o = det of the twig = s_N/s_1. It does not exclude o > 1 on the source side.
The remaining options for a row 8c proof are these:
 (i) Keller input on the twig: with f,u as in s.3, P and Q must satisfy P,Q in C[f,u], {P,Q} = 1, the chart term u^k w^e with e = 3 at Mbar cap E1, and finiteness over A^2.
     Next checkpoint: in the chart of s.1 (beta generic), search for P = f^2 (f^3 u - l0)^2 + (terms of higher v on E1 and Mbar and v_N >= -6), Q likewise,
     with Jacobian 1. That is a finite-dimensional polynomial system at bounded u-degree. A small degree bound is a CAS-sized computation (a finite search, not a proof).
 (ii) Fable (B), the global cusp-monodromy product, which uses the target.
Retire: "the Morrow/Ramanujam tree forces the Mbar-to-node chain to be contractible."

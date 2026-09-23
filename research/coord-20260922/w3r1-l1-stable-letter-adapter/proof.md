# Stable-letter adapter for the one-cusp profile: presentation proved, action not forced, PB fails for every admissible action at d=2,3

Card (Opus author, 23 Sep 2026, base fbceba9a; writes only this directory)
- Claim: (A) For a polynomial curve Gamma with one T(d,d+1) cusp, N=d ordinary nodes and T(d+1,d+2) at infinity, pi_1 of the boundary dW (W = ball minus tube of Gamma) has EXACTLY the C/same-tube presentation. This includes the framing m^(-2N), which is forced by H_1(dW)=Z^(N+1) torsion-free, and the stable letters s_j, which are Lemma P's cycle loops l_p. (B) The model's marked action is NOT forced by the marked retained data. The first differing items are the images of the infinity generators X,Y (3 classes at d=2) and, from d=3 on, node letters with supp a_j != supp b_j. (C) Nonetheless, for d=2,3 EVERY admissible marked action fails PB: b1(dW~) - (2c - chi(Sigma)) is in {+1,-1,-2} (d=2, 36 actions) or {+1,-1,-3,-4} (d=3, 37896 actions). Hence no Keller map with S_F = Gamma, mu = d+2 and rho(m) a transposition exists for d=2,3.
- Status: (A) AUTHOR-PROOF. (C) EXACT-COMPUTATION-SCOPED: exact integer rank (flint) for all actions; GAP Reidemeister-Schreier on one representative per class (7/7 agree). The exclusion is CONDITIONAL on PB (98-handover C5 / 99-round-report, author-level; C/13 accepts it as a conditional suffix) and on review of (A). General d: OPEN.
- Depends on: C/284 (4.2) and C126 (IPWS via C/285, C/126); PB; Lemma P (r2-r5, generation part AP) or Zariski's G_inf -> G onto (r3 section 3) for transitivity; H_1(C^2 minus Gamma)=Z. The reviewed rank theorem (1.1) (C/306) is used only as a code cross-check. It is NOT needed for (C).
- Controls (failing line): Briancon: no mate, so no rho; fails at H1 (section 1). PP (C* x C source): PB fails there (H_1(source)=Z), and so do (3.1)/(4.2), so the "PB target" line of section 4 is unavailable. Fold cusp W=(z^3+wz,w): chi(source)=0, n_1=0, so it fails the cusp count H3 = (4.2). C3: no plane-curve boundary, so section 2 has no analogue. Henon: mu=1, S_F empty. RK D_4 (G1): nonabelian rho, but Omega != A^2 and S_G is smooth. It fails H3 and PB (section 4). B_4: k=2 cusps, outside H0; see section 5.
- First gap: general d. Prove b1 != 2c - chi(Sigma) for EVERY admissible marked action, not only for the model's. The deviation is not always +1 (table in section 4), so the C/same-tube resonance argument alone does not cover it.
- Directory note: the computed task named both l1-stable-letter-adapter/ and w3r1-l1-stable-letter-adapter/. I wrote only in the assigned directory w3r1-l1-stable-letter-adapter/.

## 1. Hypotheses

H0: Gamma = image of a polynomial map t -> (p(t),q(t)) of degrees (d+1,d+2). Its finite singularities are one cusp of topological type T(d,d+1) and N ordinary nodes. Genus gives N = d. The link at infinity is T(d+1,d+2).
H1: F is Keller with S_F = Gamma and mu = n = d+2, and the meridian image rho(m) is a transposition, (12) in the tube frame. So the retained set is R = Fix(12) = {3..n} and |R| = d. This is the "marked retained data" of the C-model.
H2 (forced, C126 via C/284 (4.2) proof): at every node, n_node = 2d - mu = n-4. So both tube-frame branch meridians are transpositions with support in R.
H3 (forced, C/284 (4.2) with k=1): the cusp group has exactly one retained fixed sheet, n_c = 1.
H4 (forced): H_1(C^2 minus Gamma) = Z via lk and rho(m) is odd, so sign rho(g) = (-1)^lk(g). This gives lk U=d+1, V=d, X=d+2, Y=d+1.
H5 (forced): the boundary image is transitive. pi_1(dW) -> G is onto: Lemma P's generators m, K_cusp and l_p all lie in dW, and alternatively G_inf -> G is onto (Zariski).

## 2. The adapter, relation by relation (d arbitrary)

Take Lemma P's tube section N = {f=eps} ∩ tube over Gamma° ∪ (punctured disc at infinity). Choose the base point and all whiskers in N. Then N lies in the tube boundary, which lies in dW.
(g) Generators. m is the fibre of P = S^1 x N-bar. U,V generate the tube-whiskered cusp knot group pi_1(S^3_c minus T(d,d+1)) = K_cusp. X,Y generate the knot group at infinity, whiskered along N's end. s_j is the cycle loop l_p of Lemma P section 3 (tube whisker, then an arc through the node piece, then a tube whisker back). l_p lies in dW because the arc in B_p minus Gamma is homotopic rel endpoints into dB_p minus L_p (conic structure). Model and actual generators coincide.
(r1) U^d = V^(d+1) and X^(d+1) = Y^(d+2): the torus-knot groups (standard).
(r2) m = UV^-1 = XY^-1: the tube-whiskered meridian at every hole is the SAME element m. The reason is that m is central in pi_1(P) (the trivial circle bundle; Lemma T, h_0 = id on N). This is the tube-frame content of C/284 section 3.
(r3) [m, s m s^-1] = 1: the node local group Z^2 = <m, l_p^-1 m l_p> (Lemma T). The convention s <-> s^-1 is a relabelling.
(r4) The central relation L_inf = L_c * prod_j (a_j b_j) * m^e. N is planar with holes (cusp, 2N node circles, infinity). A whisker system can be chosen that realises any cyclic order of the holes, with the two holes of node j adjacent. The boundary circle of N at hole (j,1) is (Hopf longitude) * m^(-1) = a_j m^(-1), and at (j,2) it is b_j m^(-1). The reason is that f = eps has total linking 0 with the local Hopf link, while the Hopf longitude links the other branch once. At the cusp and at infinity, N's circle has linking 0 (C ∩ C_eps = empty), so it is the preferred longitude. Hence e = -2N.
**Lemma F (framing forced, independent of the linking count).** Abelianise with the trivial action: a_j, b_j -> m and L_c, L_inf -> 0. So (r4) reads (2N+e) m = 0. By duality, H_1(dW) = Z ⊕ H^2(W) is torsion-free of rank N+1. Here H^3(W) = 0, the intersection form on H_2(W) vanishes, and b_2(W) = chi(C^2 minus Gamma) = N. So e = -2N is the only possible framing. The check (run_d23.log) gives b1 = N+1 for e = -2N and only N for e = 0 or +2N (d = 2,3).
(sym) s_j is determined only up to s -> m^i s m^j (equivalently a s, s b). These moves are Tietze moves that fix every relation, because [m,a] = [m,b] = 1. So lk(s_j) and sign rho(s_j) are free normalisations.
Conclusion (A): the actual group pi_1(dW), with its tube-frame marking, is the model presentation with the model framing. This part of C/306's missing adapter is supplied. The new ingredient is Lemma P's section N and cycle loops, and Lemma F cross-checks it.

## 3. What the marked data do NOT force (the first difference)

The model stipulates U -> (2..n-1), V -> (1..n-1), X -> (2..n), Y -> (1..n) and s_j -> (1 x_j)(2 y_j). H1-H5 force the following:
- Cusp: at d=2 there are 4 solutions, and U=(23), V=(123) is unique up to conjugation by the centraliser of m. The proof: n_c=1 makes K_cusp transitive on the three non-fixed sheets, which forces U to be a transposition and V a 3-cycle. At d=3 there are 12 solutions.
- Nodes: at d=2, s is forced into the model double coset, since R = {3,4} leaves 1 class. At d>=3, a_j = (s(1) s(2)) and b_j = (s^-1(1) s^-1(2)) need NOT have the same support. The model's edge {x_j,y_j} requires supp a_j = supp b_j. This is the first differing TRANSPORT.
- Infinity: X,Y are NOT determined by local or marked data. They are determined only by the unknown global group. At d=2 the admissible infinity images are the model's (X a 3-cycle, Y a 4-cycle), X = 3-cycle with Y a transposition, and X = 1 with Y = (12). This is the first differing RELATION-LEVEL datum, and it is present already at d=2.
So the adapter "the actual action IS the model action" is false as a deduction from H1-H5. For d=2,3 that does not matter (section 4).

## 4. Exhaustive PB test (d=2,3; EXACT-COMPUTATION-SCOPED)

check_adapter.py enumerates every tuple (U,V,X,Y,s_1..s_N) in S_n satisfying (r1)-(r4) at the permutation level together with H1-H5. Node letters are taken modulo (sym), and the node order is taken into account in (r4). For each tuple it computes:
- c = #orbits on R of the tube image <m, L_c, a_j, b_j>;
- chi(Sigma) = d(1-2N-1) + N(2d-n) + 1 = 1 - nN (this is (3.1));
- b1(dW~) = dim Z^1 - (n-1), from the Fox matrix. The rank is exact over Z (python-flint) and agrees with the rank mod 1000003.
PB target: b1(dW~) = 2c - chi(Sigma) (98-handover C5: H_1(dW~) = Z^c ⊕ H^2(W~), with b_2(W~) = nN - 1 + c).

| d | actions | (c, b1 - target) : count |
|---|---|---|
| 2 | 36 | (1,+1):16 model type; (1,-1):16 X 3-cycle, Y transposition; (1,-2):4 X=1, Y=(12) |
| 3 | 37896 | (1,+1):34560; (2,-1):432; (1,-3):2880; (2,-4):24 |

PB passes: 0 at d=2 and 0 at d=3. The model's +1 class contains the actions with supp a_j != supp b_j (classes_d23.log): the transport difference of section 3 does not remove the excess. The alternative infinity images change the sign of the defect, but they never reach 0.
Cross-checks. (i) Code vs the reviewed formula (1.1): the model action gives nN+1+[N=d] for d=2,3,4 and N=d-1,d,d+1 (9/9, run_d23.log). (ii) Independent oracle: GAP builds the finitely presented group, takes the preimage of a point stabiliser and reads its AbelianInvariants. This is Reidemeister-Schreier and shares no code with the Fox matrix. It agrees on one representative of every class, 7/7 (gap_oracle.log). (iii) Lemma F sanity (trivial cover).
**Corollary (CONDITIONAL on PB and review of section 2).** For d = 2,3 there is no Keller map F with S_F = Gamma of profile H0, mu = d+2 and rho(m) a transposition. Here d=2 is mu=4, a (3,4) curve with A_2 + 2A_1, and d=3 is mu=5, a (4,5) curve with E_6 + 3A_1. Relation to the literature: d=2 overlaps the mu=4 range (Domrina-Orevkov, whose applicability failed review in r3-r6-lit-domrina-oka). This argument is independent of it.

## 5. B_4 and scope

B_4 = (t^3-3t, t^4-2t^2) has two A_2 cusps and one node: k=2, so it lies outside H0. The adapter's section 2 extends verbatim: add a second cusp knot group, and (r4) gains a second L_c factor, with e = -2N forced again by Lemma F. H3 becomes n_1 + n_2 = d+1 (C/284 (4.2)). This packet makes no statement about B_4's actions. Its known failure (Sigma by one, and no C/284 sheet) is not re-derived here.
The argument uses the plane exactly twice: in PB (H_*(source) = H_*(A^2), vanishing intersection form) and in H3 = (4.2)/(3.1) (chi(source) = 1, the pointwise form of budget (B)). Lemma F uses only that Gamma sits in C^2 (H_2(C^2) = 0). PP and RK lack exactly PB and (4.2).

## 6. Stop (first checkpoint) and next

(ii) was not started: (a) holds for the presentation but not for the action, and for d=2,3 the action gap is closed by exhaustion only. Next: a uniform proof for all d that no admissible action meets PB. Route: the rank computation of C/same-tube section 4 goes through with general X,Y. The node equations become M_x = M_y and M_x' = M_y' (two edges per node when supp a != supp b). The infinity torus equations (4.2) change with the cycle type of X,Y. Classifying the admissible infinity images (X^(d+1) = U^d prod(a_j b_j), XY^-1 = (12)) is the first sub-step.
Files: check_adapter.py, run_d23.log, classes_d23.log, gap_oracle.py, gap_oracle.log, reps_d2.json, reps_d3.json.

# Review: Theorem G (R5 case (i): Y smooth, cuspidal M, hM=1) and Prop. D

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Theorem G. Prop. D passes at statement level and is not load-bearing. (3.2) is correct as a reduction; case (ii) and hM>=2 stay OPEN, as the author says.
- SCOPE: coprime irreducible residue-one one-prime cell with non-special infinity (S1 (H1)-(H2)), Y smooth, M unibranch with normalization A^1 (budget (A), IPWS) and at least one cusp, any Puiseux types, any E. Imports: S1 Lemma 1.1 and the S1 end adapter (IPWS), and the rank-one end model at T(r,s). Gordon-Luecke 1989 has a secondary receipt only; primary QC is still owed. That is a literature status, not a defective bridge.
- TARGET: research/coord-20260922/w8r2-r5-singular-stein-trace/proof.md at base d718d245 (file untracked, 63 lines, read in full).
- REVIEWER: Claude Opus, fresh, not the author. No shared scratch.
- ORACLE: review-opus/check_transfer_oracle.py (my own Reidemeister-Schreier chain complex, sympy HNF). It covers every transitive cover of the T(2,3) exterior, mu=2..6 (1977 reps), and of T(2,5), mu=2..5 (385 reps), with h_t -> 1 and m of Keller type (e,1^(mu-e)). Results: (E2) holds in every case, [m_M] has infinite order in H_1(V_0) in every case, and the perturbed relation (rs-1)[m_M]-mu[h] is rejected in every case (negative control). EXACT-COMPUTATION-SCOPED to these cases.
- CONTROLS: fold cusp, punctured plane C*xC, RK words: they fail at G1 (dW_X is not S^3). C3: fails at G2-G3 (no torus theorem or GL in S^5). Briancon: fails at setup (no Y). Henon: vacuous (M empty). Danielewski: fails at (E2) (no T(r,s) end). Smooth M: G3 is empty (P_M is a solid torus), so there is no overclaim.
- DIMENSION-TWO INPUT: G3 (Alexander plus GL in S^3), confirmed.
- FIRST GAP (not in G): case (ii), where Y is singular on M, needs the classification of L_# = S^3_{p/q}(K') with q = mu/g.
- NEXT: primary QC of Gordon-Luecke (JAMS 2 (1989) 371-415). Optionally, a GL-free route for graph knots (see s.3).

## 1. Reconstruction of Theorem G

R1 (source sphere). X = Y\M = A^2 has an SNC compactification V^ (blow up V at the cusps of Mbar, which is possible because Y is smooth). By Ramanujam or S1 Lemma 1.1, the complement of a plumbing neighbourhood of D^ has boundary S^3. Blowing down maps that neighbourhood to a regular neighbourhood of B u Mbar. Regular-neighbourhood uniqueness then splits it as N(B) u N(Delta), with N(Delta) relative to dW_Y. So dW_X = S^3. Valid.

R2 (the missing piece). By budget (A), M is unibranch with normalization A^1, so Delta is a topological disk with cone points cone(K_j) in Milnor balls. Each K_j is the link of a singular irreducible branch, so it is an iterated torus knot of genus delta_j >= 1, hence nontrivial.
- N(Delta) is the union of the B_j and k-1 four-dimensional 1-handles (the bands of the planar Delta' times D^2), so N(Delta) = B^4. The bands run through the product handles, so dDelta is K_# = #K_j in dN(Delta) = S^3.
- The corner torus is T = dN(dDelta) in dW_Y. The meridian of K_# in dN(Delta) and the meridian of dDelta in dW_Y are the same normal circle m_M.
- Therefore S^3 = V_0 u_T P_M with P_M = S^3 \ N(K_#). This matches w8r1 s.4.1 (AP), which this review now reconstructs independently. Valid.

R3 (Alexander plus GL). K_# is nontrivial, so T is incompressible in P_M. Alexander's theorem then makes V_0 a solid torus with meridian alpha, and S^3 = P_M(alpha). GL gives alpha = m_M. Valid, given GL.

R4 (the homological contradiction, re-derived by the reviewer).
- V_0 = E_cover u (retained tubes), where E_cover -> E_t = S^3\N(T(r,s)) is the degree-mu unbranched cover (pi is etale on X).
- Lifts of a regular fibre h_t are regular fibres of the pulled-back Seifert fibration. Each lift has the same degree delta, because the degree is locally constant on the connected regular locus. So tr[h_t] = (mu/delta)[h].
- The lifts of m are m_M (one circle of degree e, since M -> C is birational) together with meridians of the retained components. Pi is etale there, so those meridians have degree 1 and die in V_0.
- [h_t] = rs[m] in H_1(E_t), so rs[m_M] = (mu/delta)[h] in H_1(V_0). This is (E2).
- T_M -> T_t is a covering of degree e with p_*(m_M) = e m and p_*(h) = delta h_t. Intersection numbers scale by the degree, so e (h.m_M) = delta e (h_t.m), and h.m_M = +-delta != 0. This is (E1); it matches paper 03 (7) when delta = 1. The oracle has h_t -> 1, so delta = 1: there the stabiliser of an M-sheet in <m,h_t> is <m^e,h_t>, and (m_M, h) is a basis of H_1(T_M).
- If alpha = m_M, then H_1(V_0) = Z with [h] = +-delta != 0, while (E2) forces (mu/delta)[h] = 0. Contradiction.

Remark (strengthening). Fibre degree one is not needed: the contradiction holds for every delta. An equivalent reading: (E1)+(E2) give Delta(alpha, m_M) = mu/g >= 1, so S^3 = P_M(alpha) would be a nontrivial surgery on the nontrivial knot K_#. GL forbids exactly that. The oracle confirms that [m_M] is never rationally null in V_0.

Plane dependence. The source plane enters at R1 (dW_X = S^3). The target plane enters at the T(r,s) end in S^3. The argument is not dimension-free: R3 uses torus and knot-complement theorems that exist only in S^3.

## 2. Applicability and dependency closure

- Actual carrier. Y is the finite normalizer (the budget's X = C^2 u Z) and M = Z. The only hypotheses used are Y smooth, one missing prime, and the cell's end model. Lemma R is not needed for Theorem G (Y smooth is assumed). Budget (B) is not used.
- End identification. dW_Y must be the branched mu-fold cover of the target S^3_R, branched along T(r,s). This is the S1 end adapter at non-special infinity, IPWS. Special infinity (R6) is outside the scope.
- Unibranch is essential. For a nodal M, N(Delta) would not be B^4. That case is excluded by (A), which is IPWS.
- Closure: (A), S1 Lemma 1.1, the rank-one transfer and Theorem R are IPWS. (E1) and (E2) are re-derived in R4 and oracle-checked. w8r1 s.4.1 is re-derived in R2. GL remains SECONDARY-QUOTED. The reviewer did not re-fetch the primary. The statement used (a nontrivial surgery on a nontrivial knot in S^3 is not S^3) is the standard form of the main theorem.

## 3. Minor notes (no defect)

1. Possible GL-free route, not QC'd: K_# is a connected sum of iterated torus knots, so earlier results cover it. These are Moser 1971 for torus knots and Gordon 1983 (Trans. AMS 275) for satellite and composite knots. This could lower the literature dependency if the primary GL PDF stays unavailable.
2. The author's card says "fibre degree one gives h |-> h_t". It could say that delta is arbitrary (R4); this makes the theorem independent of paper 03 (7).
3. Prop. D, D3: "a slightly smaller sublevel set" should instead be a compact Stein domain that exhausts the Stein W~_t and contains the compact image of X_n(K_cap). The existence of W' and <c1,Sigma> = -(e-1) (computed on Y_reg with Sigma n Sing Y empty) are otherwise correct. BdO (2') was checked at preprint statement level only. Prop. D feeds only the CONDITIONAL Lemma C in the open case (ii).
4. (3.2): L_# = P_M(m_M), P_M = S^3\N(K'), and Delta(m_M, alpha) = mu/g give L_# = S^3_{p/q}(K') with q = mu/g and K_# dual. Correct. Citing GL 1987 for "q >= 2 implies L_# irreducible" gives the right statement form, but it has not been QC'd.

## 4. Status recommendation

Theorem G is INDEPENDENT-PASS-WITH-SCOPE (scope above). It closes the R5 subcell "Y smooth, M cuspidal, hM=1". It becomes unconditional at the literature level once GL passes primary QC (or once the Moser/Gordon route in note 1 is QC'd). Prop. D is AUTHOR-PROOF on QC'd BdO (2'), with note 3. Case (ii) and hM>=2 remain OPEN.

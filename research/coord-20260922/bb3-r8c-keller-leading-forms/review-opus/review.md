# Fresh review of bb3 r8c-keller-leading-forms (Theorem NQ)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE (Theorem NQ (i)-(iii), Lemma N(a), consequence (Q3)).
- SCOPE: the (N) leaf (o,k,c)=(3,7,4), with inputs (r,s)=(2,3), e=3 and ord_Mbar=0 from the w9r3 leaf (IPWS). Also the
  twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N with E1, E2, E3 of boundary valence 2, and F=(P,Q) Keller on X=A^2.
- EXCLUDED: every Keller realisation with z=z'=0, i.e. Fable's pole reading (p_N,q_N)=o(r,s)=(6,9). Also every realisation
  where both branches of (Q3) fail. Two independent routes: (Q1)-(Q2), and the u-degree count of Lemma N(a).
- NOT EXCLUDED: realisations with enough horizontal twig zeros. Row 8c stays OPEN, and so does the (N) leaf.
- DEPENDENCY: the bb2 s.3 structure lemma is AUTHOR-PROOF. I reconstructed the part used here (s.2 below), quoting AMS.
- COMPUTATION: my own GF(p) arc oracle on a different code path (review-opus/oracle.py, oracle.log). It agrees with every claim.
- CONTROLS: the Morrow/Ramanujam model fails only at (Q1) and at Lemma N(a) (J=0). The argument needs the mate and the plane.
- MINOR: the "toric twig" rays for E1 and E2 are not verified and not used. The phrase "horizontal zeros" should read H_P.E_i,
  which includes zero curves through corner points.
- BASE: HEAD 3a495f80. Inputs read: proof.md, check_node.py, check_node.log, bb2-r8c-A-morrow-ramanujam/proof.md.

## 1. Frozen inputs
proof.md (83 lines), check_node.py (70 lines) and check_node.log (5 lines) in research/coord-20260922/bb3-r8c-keller-leading-forms/.
These files are untracked at HEAD 3a495f80. I did not author them. I reran nothing of theirs; the oracle below is mine.

## 2. Reconstruction of the setting (bb2 s.3, the part used)
Contract Mbar, so E1 becomes a 0-curve. Blow up a free point of E1 (new curve H, -1), contract E1 (H becomes 0, E2 becomes -1), then contract E2.
H becomes a +1 leaf L' adjacent only to E3, which is now -3. Its kappa is 2 = kappa_Mbar, because e=3.
|L'| gives pi: Xbar' -> P^2 with pi^*(line) = L'. So every other curve lies over A^2, pi(E3) is a line Gamma, and every other boundary curve lies over Gamma.
Over A^2-Gamma no boundary curve lies over a point, and X contains no complete curve. By Zariski's main theorem, X-pi^-1(Gamma) is isomorphic to C x C^*.
Repair of the bb2 wording: the unit groups agree, O(U)^* = C^* x x'^Z, so x' := x' o pi generates the ideal of the irreducible curve D = X n pi^-1(Gamma).
Its fibres {x'=t}, t!=0, are embedded lines, so AMS (standard) makes f := x' a coordinate. Take u complementary.
Then C[f,f^-1,u] = C[f,f^-1,y'] forces y' = c f^j u + beta(f), and kappa_L' = -3+j = 2 gives j=5. This is sound.
Valence step: E5 closes L0 = {f=0}. It is the (1,5) divisor along the germ y'=beta(x'), which is smooth and transverse to Gamma.
So E5 separates from Gamma' after the first blow-up at q0, and some boundary curve over q0 meets E3. Every q != q0 blown up on Gamma gives a further boundary neighbour of E3.
E3 has only the neighbours L' and N, and E3 has self-intersection 1-4 in Xbar'. So the 4 blow-ups on Gamma are q0 followed by 3 successive corners Gamma' n F_k, and N = F_4.
Hence v_N is the (4,1) monomial valuation in (x', y''=y'-q0). The claim is VERIFIED.

## 3. Decisive steps, reconstructed
(i) beta~ = beta - beta(0) has v_N >= 4 > 1 = v_N(y''), so in_N u = y''/(c x'^5) has weight -19. The initial monomials x'^(i-5j) y''^j are distinct for
distinct (i,j), so v_N(P) = min(4i-19j). For E3 (ord_x'), the coefficients (y'-q0)^j are linearly independent in C(y'). VERIFIED for every beta and c.
(ii) Etale implies quasi-finite, so F cannot contract the affine line L0 in X. If deg_u P(0,u) = d >= 1, the monomial u^d occurs, with v_N = -19d and v_E3 = -5d.
By (i) it cannot cancel, so p_N >= 19d and p_3 >= 5d. VERIFIED.
(iii) div P = sum ord_E P * E + H_P with H_P effective, and (div P).E_i = 0. The self-intersections are -1, -2, -4 and ord_Mbar = 0.
This gives p_2 = p_1+z1, p_3 = 2p_2-p_1+z2 and p_N = 4p_3-p_2+z3. With p_1=2 and q_1=3 the stated closed forms follow. VERIFIED by hand and by oracle D.
(Q3) The inequality conversions are correct: P branch 2z1+z2 >= 3 and 7z1+4z2+z3 >= 13; Q branch 2z1'+z2' >= 2 and 7z1'+4z2'+z3' >= 10.
Lemma N(a): J shifts the (4,-19) weight by +15, so p_N+q_N >= 15. At equality J(in P, in Q) = 1 is forced.
Weight -6 needs j = 2 mod 4 and weight -9 needs j = 3 mod 4, so J has u-degree >= 4 and is never constant. VERIFIED.
The (x',y'') restatement is also correct: the y''-degrees are 2 and 3 mod 4, but J = x'^-5/c needs total y''-degree 1.

## 4. Independent computation (review-opus/oracle.py, log oracle.log, exit 0, under timeout 120)
The code path differs from the author's: pure Python over GF(1000003), with exact Laurent arithmetic along generic arcs.
The N arc is x'=a t^4, y'=q0+b t and the E3 arc is x'=t, y'=y0. No sympy, no blow-up charts.
- A/B: I tested 60 cases with random beta and c. Among them are hostile P that cancel in (x',y''): powers of y'' = c f^5 u + beta~(f), beta~(f) alone, and these plus u.
  The arc order equals min(4i-19j) and min(i-5j) in all 60 cases, with 0 fails.
- Model with GENERIC beta (the author checked the chart only at beta=0): (p_N,q_N) = (6,9) and (p_3,q_3) = (2,3).
- C: the weight residues are j = 2 mod 4 (weight -6, min j 2) and j = 3 mod 4 (weight -9, min j 3). In 200 random forms, J is never constant and always has u-degree >= 4.
- D: the closed forms agree with a Fraction solve of the intersection system for z in [0,3]^3.
- E: 66 automorphism components with d >= 1 satisfy p_N >= 19d and p_3 >= 5d. This is a sanity check only, as in the author's log.

## 5. Applicability and dependency closure
- Applicability. The theorem needs an actual Keller pair whose boundary data realise the (N) leaf with X = A^2 and P, Q regular on Y = X u M.
  It uses only quasi-finiteness on X, the coordinates of s.2, and the twig numbers. It excludes the pole identity, not the leaf.
  Whether the actual row 8c chain forces z = z' = 0 is not claimed, and I do not claim it either.
- Reviewed inputs: the w9r3 corner chart (IPWS: p_1=2, q_1=3, ord_Mbar=0) and AMS (standard, quoted).
- Unreviewed input: bb2 s.3. Its needed content is reconstructed in s.2, with a repaired step (units give reducedness).
  I class it as independently re-derived here for this use only.
- Not used, and not verified: the E1 and E2 rays (-1,3), (0,-1) as monomial valuations in (f,u), which is doubtful for beta != 0.
  Also not verified: the E1-face statement z1 = 2 deg G in s.5.
- Wording: z3 counts H_P.E3 including corner points. In the example P = model + u, the E3-leading coefficient vanishes at the N corner.

## 6. Controls
- Morrow/Ramanujam model P = g^2, Q = g^3. It passes (i) and (iii) with z = 0 (my oracle, generic beta). It fails exactly (Q1), since g|L0 = 0,
  and Lemma N(a), since J = 0. A single function without a mate always contracts its fibres, so the mate is essential.
- The plane is used in two places: AMS and the P^2 morphism |L'|. The 3D control has no boundary curve tree, so the twig relations do not exist there.
- The theorem is an exclusion of a boundary cell, not an invertibility proof. It cannot prove the 3D control invertible.
- Danielewski, C* x C, fold cusp and RK: their failure lines are as stated, at s.1 (no plane target, no pair, or source not A^2).

## 7. Status recommendation
Theorem NQ (i)-(iii), Lemma N(a) and (Q3): INDEPENDENT-PASS-WITH-SCOPE within the scope of the card. bb2 s.3 (the used part) is re-derived here.
Row 8c: OPEN. First gap, as the author states: the (N) leaf with horizontal twig zeros (for example z = (0,3,1)), where the leading forms are dependent.

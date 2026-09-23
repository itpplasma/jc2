# Per-side 4-dimensional Euler identity at row 8c (w11r1, checkpoint 1)

- CLAIM: (Z) Collar vanishing. For every side decomposition that is a product V_i x [R,oo) near infinity, EVERY term of the per-side identity is 0, including the source term
  chi_c(F^-1(W_i)). The per-side 4-dimensional identity over a collar is therefore 0=0 for every o, and it is as blind as the 3D orbifold count of w9r3 s.5. The source unit splits as
  chi_c(A2)=1 = chi_c(F^-1(B_R)) + 0 + 0: all of it lies over the target ball, and the JSJ split does not extend there. (E) is REFUTED as an implication. "o divides a side quantity forced
  coprime to o" has no such side quantity: 1 = L_1 + L_2 with L_i = chi_c(F^-1(W_i)), and only the sum is fixed. Its o-divisible content collapses to the global Z/o argument.
  (U) Uniform lemma (mod l). Suppose a prime l divides o(P~) for every piece P~ over P_1. Then l | mu, l | d_1, and l | e_j for every missing M_j over C_1. If it also holds over P_2,
  then (E1) forces sum_p n_p = 1 (mod l). The remaining hypothesis is a congruence for n_p at the ball points of D (singular points and the points of C_1 n C_2).
  (N) test: the w9r3 leaf (o=3) and its reviewed (1,9) partner (o=9, mu>=27) share l=3. The 4D identity kills neither. The sharper survivor is: every piece has 3 | o => sum_p n_p = 1 (mod 3).
- STATUS: (Z), (U): AUTHOR-PROOF (additivity of chi_c; degree bookkeeping from w9r2 L2 and w9r1 row 7c). Example data: EXACT-COMPUTATION-SCOPED (check_sides.py/.log,
  two paths). Row 8c remains OPEN. No exclusion is claimed.
- BASE: c2cfecf2f213a10038c6764ad8ecce41ae1c5fe8 (clean tree; only this directory is written).
- DEPENDS-ON: (E1) 1 = mu chi(A2-D) + sum_i d_i chi(C_i-Sing) + sum_p n_p (reviewed, R30_Y2 / (B) = Orevkov 1990 L.4.2 form); w9r2 L2 (orbit-wise centrality IPWS: retained o=t,
  missing n=e_j=o_j eps_j); w9r1 row 7c (mu = d_i + sum_{i(j)=i} e_j); w10r3 + review-opus ((3,3) impossible, (1,9) needs mu>=27, IPWS); Milnor fibration at infinity (standard).
- CONTROLS (failing line): C*xC: chi_c(source)=0, so the split line s.1 (2) reads 0 = chi_c(F^-1(B_R)), and (U) is then consistent with any l. The fold (z^3+wz,w): the map is not etale,
  so the fibre count is not constant on the strata of C2-D and s.1 (1) fails (budget (B) fails; chi(CxC*)=0). RK factory: source not A2, chi_c(source)!=1 at s.1 (2).
  Danielewski A2->Y_(l+1): target not A2, chi(Y)=2, so the target term chi(Y-D) replaces 1-chi(D) in s.3, and there is no plane link or JSJ split (s.1 has no V_i).
  C3 control: the link at infinity is S5, and there is no 3-dimensional JSJ split, so there are no sides (s.1 void). Briancon: no mate. Henon: mu=1, D empty, all terms trivial.
- FIRST GAP: (U)'s remaining hypothesis, i.e. l | d_2 chi(C_2-Sing) + sum_p n_p - 1 is false, or all pieces have l | o. Neither is known. The n_p at the ball points are not controlled by any
  infinity datum. Any Euler proof of row 8c needs a free Z/o action on a source region over the ball, and that means rho(h_1) must commute with the C_2-meridians at the points of C_1 n C_2 (s.2).

## 1. Construction and the collar vanishing (Z)
Target. Take R large enough that |z|^2 has no critical points on the strata C2-D, C_i-Sing beyond R, and all points of Sing(D) and of C_1 n C_2 lie in int B_R. Thom's isotopy
lemma then gives a stratified trivialisation (C2-int B_R, D) = (S3_R, L_inf) x [R,oo). Carry the JSJ split S3_R = V_1 u_T V_2 (K_i in int V_i) along it. This gives
W_i^oo = V_i x [R,oo) and W_1^oo n W_2^oo = T x [R,oo). Here C_i n W_i^oo = K_i x [R,oo), C_i n W_(3-i)^oo is empty, and W_i^oo contains no special point.
(1) Stratified fibre formula. F is etale. It is a mu-sheeted covering over C2-D, a d_i-sheeted covering over C_i-Sing (etale, constant fibre count), and has n_p points over p.
Additivity of chi_c over semialgebraic partitions then gives, for EVERY semialgebraic W:
  chi_c(F^-1 W) = mu chi_c(W-D) + sum_i d_i chi_c((C_i-Sing) n W) + sum_{p in W} n_p.            (S_W)
For W = C2 this is (E1). It is the requested per-side identity, and it is a tautology for each region. The source term on the left is the only content.
(2) Split of the source unit. chi_c(A2)=chi(A2)=1 (even-dimensional manifold). Partition C2 = B_R^o u W_1 u W_2 with W_1 = V_1 x [R,oo), W_2 = (V_2-T) x [R,oo).
Strata: W_1-D = (V_1-K_1) x [R,oo), (C_1-Sing) n W_1 = K_1 x [R,oo), and similarly for W_2. Every stratum is X x [R,oo), and chi_c([R,oo)) = 1-1 = 0, so each term of (S_W) is 0:
  1 = chi_c(F^-1(B_R^o)) + 0 + 0,   and indeed chi_c(B_R^o)=1 carries the target side of (E1).
So chi(A2)=1 enters ONLY over the ball. The source ball W_X=B4 of the S3 argument (dW_X=S3) and the collars of the lifted pieces are 4D collars P~ x [0,1) over the 3D pieces.
They have chi_c = chi(P~) chi_c([0,1)) = 0. The free Z/o deck action of h_1 on P~ (w9r2 L2, central on each orbit) gives o | 0 and nothing more.
(3) Consequence for (E). The requested "(boundary/collar correction)" is identically 0, and the requested per-piece divisibility over side 1 holds trivially (o | 0).
No side quantity is forced coprime to o, because a side region with nonzero chi_c must enter the ball (s.2). QED (Z).

## 2. Entering the ball: first undetermined term
Extending W_1 into B_R requires deciding, for every special point p and every arc of C_2, which side it lies on. Separated R7 means C_1, C_2 have distinct points at infinity. Bezout then puts
all deg C_1 * deg C_2 > 0 intersections in the affine plane, so C_1 n C_2 is nonempty, and some p in C_1 n C_2 lies in W_1 or on the interface.
Example (check_sides.py, two paths): C_1: y^2=x^3+1 (type (2,3), end [0:1:0]), C_2: y^3=x^2+1 (end [1:0:0]); lk(K_1,K_2)=9 as in the (N) tuple. Res_y and Res_x both have degree 9, and
the Groebner basis has 9 standard monomials. There are 8 distinct points, one a tangency with local I=2 at (0,1), and both curves are smooth (Groebner). Under the conical Hopf split {|y|>=|x|} u {|x|>=|y|}
(K_1 lies in |y|>|x|), 4 points lie on each side. So C_2 enters the side-1 region inside the ball, and (S_{W_1}) contains d_2 chi_c((C_2-Sing) n W_1) and the n_p of those points.
Globally: chi(D) = -1-1-8 = -10, so 1 = 11 mu - 9 d_1 - 9 d_2 + sum_{8 pts} n_p. (This D is a target model only, not claimed to be some S_F.)
First term not determined by target data: L_1 = chi_c(F^-1(W_1)), for any W_1 meeting the ball. To have o | L_1 one needs a free Z/o deck action on F^-1(W_1). That requires rho(h_1)
central on each orbit of rho(pi_1(W_1-D)), and pi_1(W_1-D) contains the meridians of C_2 at the points of C_1 n C_2 in W_1. The action must also preserve the extending/missing type of
the sheets over C_i (e_j=1 missing sheets have trivial meridian monodromy). (Remark, not used: if W_1 is a thin tube around C_1, h_1 = (longitude at the end of C_1) + rs m_1 need not be central in the circle-bundle group over
C_1 minus points.) If W_1 is thick, it contains C_2 arcs. With W_1 = C2 this is the global centrality, which is false for separated D (w9r1 row 8c: trivial centre).

## 3. How the plane enters (line by line)
- chi(A2)=1 of the source: split per side as 1 = chi_c(F^-1(B_R^o)) + 0 + 0 (s.1 (2)). The lifted tori T~_c in S3=dW_X (L1, L3) cut only the boundary; their 4D collars
  have chi_c 0, so the source unit is not distributed among the pieces P~. How F^-1(B_R^o) splits over a split of the ball is the undetermined L_1 of s.2.
- Budget (B) restricted to one side. Rewrite (E1) with chi(A2-D) = 1-chi(D) and chi(D) = sum_i chi(C_i-Sing) + #P:
  mu-1 = sum_i m_i chi_i^* + sum_p (mu-n_p), with m_i = mu-d_i and chi_i^* = -chi(C_i-Sing) (this is the multicomponent (E1) form of torsion/16).
  On a collar every term is 0. Over one side of the ball it becomes (S_{W_1}), and L_1 is unknown.
- chi(C2-S_F) in the target: chi(C2-D) = 1-chi(D) globally; its collar part is 0 per side. In the example it is 11, split 4|4 in the special points.

## 4. Uniform lemma (U) and its remaining hypothesis
(U) Let l be prime with l | o(P~) for every component P~ of pi^-1(P_1). Then l | mu, l | d_1, and l | e_j for every M_j over C_1.
Proof. mu = sum_{P~ over P_1} deg P~ = sum d(P~) o(P~) (the cover over P_1 has degree mu). A missing torus has index e_j = o_j eps_j (w9r2 L2), and o_j is the o of its piece.
A retained torus has index t = o of its piece (L2), and d_1 = sum of retained indices over dN(K_1) (w9r1 row 7c: mu = d_1 + sum e_j). QED.
If l also divides every o over P_2, then l | d_2, and (E1) mod l gives sum_p n_p = 1 (mod l). With only side 1: 1 = d_2 chi(C_2-Sing) + sum_p n_p (mod l).
Remaining hypothesis for a contradiction: l | (d_2 chi(C_2-Sing) + sum_p n_p - 1) is false. That is a congruence at the ball points. No infinity datum controls it: n_p at a node of D
is not fixed by the local structure (n_p balls plus missing pieces over U_p-D).
Where (U) is weaker than needed: row 8c needs o=1 for the ONE piece containing M_j, but (U) needs l | o on ALL pieces over the side.

## 5. The w9r3 (N) leaf and its (1,9) completion
(N) leaf V~_1 (degree 9, o=3, cap c=4): its 4D collar is V~_1-piece x [0,1), with chi_c = 0. (S_W) over the collar is 0=0 for o=3, exactly as for o=1 (check_sides.log 1A/1B).
The 4D identity does not see o. (3,3) is already dead by w10r3 (IPWS). The (1,9) completion has partner o=9, degree 27j, and mu>=27. The partner collar also has chi_c 0, so it is not killed.
Common factor: o(leaf)=3 and o(partner)=9 share l=3. IF every piece of the completion has 3 | o, then by (U) 3 | mu, d_1, d_2, e_j, and (E1) forces sum_p n_p = 1 (mod 3).
This is a consistent condition, not a contradiction. Sharper survivor: the (N) completion requires mu>=27, and either some piece has 3 not dividing o, or sum_p n_p = 1 (mod 3).
If some P_2-piece has o prime to 3, the side-1 form gives only 1 = d_2 chi(C_2-Sing) + sum n_p (mod 3) when 3 | o on all P_1-pieces.

## 6. Verdict
(Z) settles the per-side question negatively. The 4D per-side Euler identity on the JSJ collar is 0=0, the orbifold count of w9r3 s.5 is its boundary shadow, and chi(A2)=1 sits entirely
over the ball, which the JSJ torus does not split. Option (1) of w9r2/w9r3 cannot prove row 8c in the collar form. Any Euler route must control, at the points of C_1 n C_2,
either the commutation of rho(h_1) with C_2-meridians or n_p mod o. The latter is (U)'s hypothesis. Non-claims: no exclusion, no review, no graph change; JC2 OPEN.

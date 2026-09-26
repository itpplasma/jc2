# Interpolated source BMY: the vacuity lemma fails, and the cost-1 local defect is (b-a)^2 >= 0

Card (Opus frontier author, 23 Sep 2026, base 43f74354; writes only this directory; first checkpoint)
- Claim (a) Step 0 REFUTED: the fold-cusp germ W(z,w) = (z^3+wz, w) gives (C^2, Z + a Sigma) lc for all a <= 1/2, although C_x is an ordinary cusp. Correct form: (X_x, Z_x + S_x) lc, with coefficient 1 also on the Sigma-germs S_x over C_x, <=> C_x smooth.
- (b) Interpolated inequality (sect. 2): 0 <= d sL(a) + sum_i m_i e_i sL(b_i) + sum_x Lhat_x. Here Lhat_x = 3[e_orb(x) - (m_i r_x/r_p) e(p;b_i) - (d_x - m_i r_x/r_p) e(p;a)] + m_i (b_i-a)^2 (Z_i.Sigma)_x. chi(source) cancels identically, so the plane is invisible to this bookkeeping.
- (c) Cost-1 fold point (m=2, d_x=3, S_3): Lhat_x = (b-a)^2 >= 0 EXACTLY on the whole target-lc window a <= b <= 5/6. So at cost 1 the interpolation adds SLACK, not a constraint: dichotomy branch (ii).
- Status: (a) REFUTED, with an exact germ and two lc computations. (b) AUTHOR-PROOF modulo Langer 2003 Thm 0.1, and e_orb(x) = 1/|G_x| at orbifold points (QUOTED-UNCHECKED). (c) EXACT-COMPUTATION-SCOPED at standard coefficients (9 source + 5 target orbifold groups, sympy coset enumeration, with GAP agreeing in orders.g). Cover oracle: |G(q,k)| = q |G_tgt|. check_interpolated_bmy.py prints ALL OK.
- Depends on: w4r1 (**) setting (AP), Theorem A (IPWS), Theorem Sigma chi-form (AP), Theorem L (AP), Langer 2003 (quoted).
- Correction to w4r1 sect. 5: (iii') HOLDS on the fold cusp. Both e(Sigma) and Theorem Sigma move with chi, and the two shifts cancel.
- Controls: fold cusp W satisfies every hypothesis at (a,b) = (2/3,3/4) and obeys the inequality (Lhat = 1/144). It does not fail at any line, because the inequality excludes nothing, and chi(source) never enters (sect. 3). PP fails (H1): T_a is never Q-effective. RK D_4 fails the sect. 2.1 inputs (Z unibranch disjoint A^1, single toric q_inf). C3: the inequality is c_1^2 <= 3c_2 on a surface, with no 3-fold analogue. Briancon: no mate. Henon: mu = 1, Z is empty, so the inequality reads 0 <= sL(a).
- First gap: compute Lhat_x at a cost >= 2 point. The (3,4) point of B_4/L5 has target lct 7/12, so its standard-coefficient window is only b = a = 1/2, where Lhat = 0 identically. A real-coefficient local e_orb (Langer) is needed, and it is unread.
- Flag: no-progress toward exclusion. The result is a scoped negative at cost 1 plus the chi-invisibility fact.

## 1. Step 0 (vacuity lemma): refuted

Germ: X_x = C^2 (z,w), Z = {w+3z^2=0} (m=2, smooth), Sigma = {4w+3z^2=0}, contact (Z.Sigma)_0 = 2, and the branch curve is 4w^3+27u^2 = 0 (resultant checked).
(i) Direct computation. Two blow-ups give log discrepancies 2-1-a (E1) and 3-2-2a (E2) for (C^2, Z + a Sigma). After the second blow-up the configuration is snc (E2 meets E1, Z', Sigma' at three distinct points). So the pair is lc iff a <= 1/2.
(ii) Independent check. Take the double cover t^2 = w+3z^2, branched along Z. A coefficient-1 curve pulls back with coefficient 1 - 2(1-1) = 1, and lc is preserved under finite covers (Kollar-Mori 5.20, standard). The pair becomes (C^2, T + a(L1+L2)), where T = {t=0} and L1, L2 = {2t = +-3z} are concurrent lines. One blow-up gives log discrepancy 2-1-2a, so again lc iff a <= 1/2.
So lc with coefficient 1 on a smooth Z_x does NOT force C_x smooth. The suggested route breaks exactly here. pi_1(X_x \ Z_x) is a QUOTIENT of the index-d_x subgroup H < K_x: the meridians of the Sigma-germs S_x over C_x get filled, because pi is etale there. It is not a subgroup of K_x. On the fold, pi_1(C^2\Z) = Z, while H is the nonabelian index-3 subgroup of the trefoil group.
The correct statement is this. Keller etaleness and Hurwitz give K_X + Z_x + S_x = pi^*(K_B + C_x) near x. By 5.20, (X_x, Z_x + S_x) is lc iff (B_p, C_x) is lc. For a unibranch C_x this holds iff C_x is smooth, and then E_x = 0 by Theorem L. Coefficient 1 on Z therefore carries information only in the limit a -> 1 on Sigma. For a < 1 the constraint is a <= a*_x (a*_x = 1/2 at the fold point), weighed against the global Q-effectivity threshold a_Q(Gamma). The dihedral lc-not-plt case is never needed, because the fold is plt.

## 2. The interpolated inequality (exact)

2.1 Pair. Y and W are as in w4r1. B_c = D_inf^Y + sum_i c_i Zbar_i + a Sigmabar, with c_i = 1 - m_i(1-b_i) and a <= b_i < 1. Hurwitz (w4r1 (i)) gives
  K_Y + B_c = pi^*T_a + sum_i m_i (b_i - a) Zbar_i,   T_b := K_W + D_inf + b Gamma~.
Hypotheses: (H1) T_a is Q-effective, so K_Y + B_c is too. (H2) (Y, B_c) is lc. At infinity and over smooth points of Gamma the local covers are toric or cyclic, so lc holds there (w4r1 sect. 4). At Sigma-points we need a <= lct(Gamma,p). At Z-points x we need (X_x, c_i Z_x + a Sigma_x) lc. For the target we need b_i <= min_p lct(Gamma,p), so that sL(b_i) := 3 e_orb_tgt(b_i) - T_{b_i}^2 >= 0 by BMY on W (T_{b_i} = T_a + (b_i - a)Gamma~ is Q-effective).
2.2 Squares. Using m_i Zbar_i^2 = e_i Gamma~^2 - J_i and the disjointness of the Zbar_i (w4r1 3.1-3.2):
  (K_Y+B_c)^2 = d T_a^2 + sum_i m_i e_i T_{b_i}^2 - sum_i m_i (b_i-a)^2 J_i.   (symbolic check (1))
2.3 Euler numbers. The open part gives e(C^2\Sigma) = mu e(A^2\Gamma). The curves give Sigma° -> Gamma° as a d-sheeted covering, so e(Sigma°) = d(1-R). Also Z_i° -> Gamma° is an e_i-sheeted covering, contributing (1-c_i) e_i(1-R) = m_i e_i (1-b_i)(1-R). Points on coefficient-1 boundary (D_inf, q_inf) are lc and not klt, so their e_orb is 0 on both sides (Langer (0.2.1), quoted by w4r1). Hence
  e_orb(Y,B_c) - d e_tgt(a) - sum_i m_i e_i e_tgt(b_i) = sum_p (n_p-d) e(p;a) + sum_x [e_orb(x) - sum over the shares (m_i r_x/r_p) e(p;b_i)].
2.4 Result. Here L_x := 3[e_orb(x) - (m_i r_x/r_p) e(p;b_i)] + m_i (b_i-a)^2 (Z_i.Sigma)_x.
  0 <= 3e_orb - (K_Y+B_c)^2 = d sL(a) + sum_i m_i e_i sL(b_i) + 3 sum_p (n_p - d) e(p;a) + sum_x L_x.
The Sigma-point terms are local too. The fibre count mu = n_p + sum_{x over p} d_x and sum_{x in Z_i over p} r_x = e_i r_p give n_p - d = sum_{x over p} (m_i r_x/r_p - d_x). The Sigma-point terms can be negative (escapes), and folding them into the x-terms gives
  (***) 0 <= d sL(a) + sum_i m_i e_i sL(b_i) + sum_x Lhat_x,
  Lhat_x = 3[e_orb(x) - (m_i r_x/r_p) e(p;b_i) - (d_x - m_i r_x/r_p) e(p;a)] + m_i (b_i - a)^2 (Z_i.Sigma)_x.
Lhat_x depends only on the local germ (X_x, Z_x, Sigma_x) -> (B_p, Gamma_p) with its data (d_x, m_i, r_x, eps_x, rho_x(G_p)) and on (a, b_i). At b_i = a the germ is an orbifold cover of degree d_x, so e_orb(x) = d_x e(p;a) (Langer Cor 3.7) and Lhat_x = 0. With the global slacks >= 0, (***) can bind only through points where Lhat_x < 0.
2.5 Non-lc points. Where (H2) fails at x, replace Y by the minimal resolution over x with boundary coefficients clamp(1 - A_E, 0, 1). Then K'+B' = nu^*(K+B_c) + Delta_x, so Lhat_x gains -Delta_x^2 >= 0, and e_orb(x) is replaced by the snc Euler count over x. Two warnings. Q-effectivity needs Delta_x >= 0 or an absorbing effective part. The naive snc count adds up to +1 per blow-up with zero coefficients, so this is lossy. At the cost-1 point this step is never needed: b <= 5/6 gives c = 2b-1 <= 2/3, so c + a <= 3/2, which is lc.

## 3. Where the plane enters: nowhere in (***)

Theorem Sigma in chi-form says sum_p [mu - n_p - r_p(mu-d)] = d - chi(source). Together with e(Sigma) = chi(source) - mu e(A^2\Gamma) this gives e(Sigma°) = d(1-R) for every chi (symbolic check (2)). The curve terms of 2.3 cancel for every chi. So (***) is the same statement for every finite normal cover with the same data (Gamma, d, {m_i, e_i}, local germs), including chi = 0 maps such as the fold cusp. Where does chi(source) = 1 enter then? Only through (B)/Theorem L: which local germs and which total cost E = mu - 1 - sum m_i are admissible. An exclusion by (***) would therefore exclude local data that are equally impossible for chi = 0 covers, unless it is fed a (B)-specific count. This also corrects w4r1 sect. 5: (iii') holds on the fold (e_orb_src = 0 = e(p;a) + 0 - e(p;a)).

## 4. The cost-1 model point: Lhat_x = (b-a)^2 exactly

Data: C_x is an ordinary cusp, r_p = r_x = 1, m = 2, d_x = 3, eps_x = 1, rho_x = S_3, J_x = (Z.Sigma)_0 = 2, and X_x = C^2 is smooth. Standard coefficients are a = 1-1/k and b = 1-1/l with l even, so that c = 1-2/l = 1-1/q with q = l/2 is standard on Z. The target-lc window is b <= 5/6, so l is in {4, 6} and 2 <= k <= l.
Local orbifold groups. The local e_orb at a quotient orbifold point is 1/|G_x| (QUOTED-UNCHECKED); at lc non-klt points it is 0.
  target: G_tgt(n) = <a,b | aba=bab, a^n>, orders 6, 24, 96, 600 for n = 2..5; (2,3,6) is Euclidean, so e = 0 there;
  source: G(q,k) = <x,y | (xy)^2=(yx)^2, x^q, y^k>, the T(2,4) link group of Z and Sigma. The orders are
  (2,k): 8, 18, 32, 50 for k = 2..5; (3,k): 18, 72, 288, 1800.
Independent oracles, all exact:
(O1) The q-fold cover t^q = w+3z^2, branched along Z, is an orbifold cover. It sends Sigma to {4t^q = 9z^2}. For q=2 this is two transversal lines, with group Z/k x Z/k, so |G| = 2k^2. For q=3 it is a cusp, so |G| = 3|G_tgt(k)|. Every row matches.
(O2) At a = b = 3/4, pi is an orbifold cover of degree 3, and |G(2,4)| = 32 = 96/3.
(O3) GAP (orders.g) and sympy coset enumeration give identical orders.
The values fit e(p;beta) = (5-6beta)^2/24 and e_orb(x) = (3-2c-2a)^2/8 = (5-4b-2a)^2/8 exactly at every data point. In each case the numerator is the squared log discrepancy of the central exceptional curve. Then
  Lhat_x = 3[(5-4b-2a)^2/8 - 2(5-6b)^2/24 - (5-6a)^2/24] + 2(b-a)^2*2 = -3(b-a)^2 + 4(b-a)^2 = (b-a)^2.
The identity is symbolic. It was also checked pointwise at all 8 standard pairs (a,b) with b in {3/4, 5/6}: values 1/16, 1/144, 0, 1/9, 1/36, 1/144, 1/900, 0.
Reading. The Euler deficit -3(b-a)^2 is exactly outweighed by the escape cross term m(b-a)^2 J_x = 4(b-a)^2. So raising the Z-weight above the pullback weight makes the cost-1 point contribute POSITIVE slack. On the fold control, at (a,b) = (2/3, 3/4) (T_a is Q-effective there: w4r1), (***) reads 0 <= sL(2/3) + 2 sL(3/4) + 1/144. It holds, with no tension, as it must for a real surface pair.

## 5. Dichotomy at the checkpoint

- Cost 1 (fold germ): branch (ii). Lhat_x >= 0, and it grows quadratically in b-a, not negatively in cost_x. No bound E <= K(Gamma) comes from cost-1 points.
- Structural reason to expect (ii) in general, not proved. Lhat_x vanishes at b = a (orbifold cover), and on the fold it is a nonnegative quadratic. If Lhat_x >= 0 held for every admissible germ, then (***) would follow from target BMY alone and would be vacuous. Since chi(source) is invisible (sect. 3), (***) could only become useful through a germ with Lhat_x < 0 that is forced by (B).
- Retirement statement (scoped). The interpolated source BMY gives no information at cost-1 points, and none from the plane. The route stays alive only if some cost >= 2 germ allowed by Theorem L has Lhat_x < 0, with |Lhat_x| growing at least linearly in cost_x.
- (d) not reached. At the (3,4) points of B_4/L5, lct = 7/12. With m = 2 the only standard b is 1/2, which forces a = b and Lhat = 0. Real coefficients need Langer's real-coefficient local e_orb. The quadratic "central log discrepancy squared" form seen here is a conjecture for that case, not evidence.

## 6. Next decisive test (owner: next author)
Compute Lhat_x for the cost-2 germ (w, z^4+wz) (branch (3,4), m=2, r=1, eps=2, d_x=4; excess-cost table) and the cost-3 germ (w, z^5+wz). Use real coefficients, taking Langer's local e_orb from a READ source (Langer 2003 sect. 3, or Kollar et al., Flips and Abundance ch. 10). Replay the orbifold points with the O1-type cyclic-cover oracle. If Lhat >= 0 on both, retire the BMY route with the reason in sect. 3 plus nonnegativity. If Lhat < 0, test linear growth in cost against d sL(a) + (mu-d) sL(b). Note that mu - d = sum_{x over p} m_i r_x/r_p is itself local at each p, so the global slack can be charged to one point.
Files: proof.md, check_interpolated_bmy.py (sympy, 1 run, ALL OK), orders.g (GAP, same orders).

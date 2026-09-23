# Fresh review: w11r2 row-8c source Bezout size (I1'), (E1') and the (N)/(1,9) mu=27 structural list

- CLAIM REVIEWED: (I1') cl(A_1).cl(A_2) = L*delta, delta = d_1+d_2-mu, and M_j.cl(A_{3-i(j)}) = L. Local form: i_p(delta-n_p) = I_Z(p) >= 0.
  (E1') delta = 1 + sum_{q in Z} a_q, with n_p = sum_beta d_beta - mu(br_p-1) - sum_{q in Z_p} a_q. Structural list for the (N) leaf with partner (1,9) at mu=27:
  {(d_1,e|C_1,d_2,e|C_2)} = {(24,(3),9,(18)), (8,(3,8,8),9,(18))}; the second has delta=-10 and dies, leaving d=(24,9), one missing curve per side (e=3, e=18), delta=6, sum a_q=5.
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (I1'), M_j.cl(A_{3-i})=L, (E1') with its n_p formula, and the structural list. Two text defects, neither fatal (s.4).
- SCOPE: k=2, f_j=1, Y normal, Z = disjoint A^1 missing curves (Theorem A), C_i^nu = A^1. Intersections at singular Z-points use the Cartier pull-back F^*C_i
  (equivalently Mumford's pairing), so I_Z(p) is a nonnegative sum of rationals whose total is an integer. The smooth-Y local values (n_p = delta at transverse points,
  a=0 at nodes, 1 <= a <= e-1 at cusps) hold only where Y is smooth at the Z-points involved. The upper bound a <= e-1 holds for any normal Y.
  The structural list is valid under the inputs named in DEPENDS-ON. The D-level "60 configurations" place each singular point OFF the other curve (s.5).
- BASE: dceb9de8c2c929e70d6afdd3412b3ab1ae6afa08. The w11r2 files have been unchanged since 15837cbd. The author states base f5ce21e4.
  Frozen sha256 prefixes: proof.md 9b25dbe88abd, check_system.py 7ee0bbe868ba, check_system.log 0de074beeee2, check_D.py f807ba63141c.
- CELL: FA/08 row 8c (central fibre degree o=1, e_j | k_j), (N) leaf ((2,3)|(2,3), e=3, o=3, c=4) with partner (1,9) at mu=27.
- MECHANISM: the local projection formula for the finite map F^: Y -> A^2 (Cartier pull-back against curves), plus Euler additivity of (E1) split into branches.
- DEPENDS-ON: Theorem A (IPWS); row 7c mu = d_i + sum e_j with f_j=1 (AP); (E1) (IPWS, Orevkov L4.2); w10r3+review-opus (o_2=9, partner degree divisible by 27; IPWS);
  w9r2 L2 (retained t=o), which I re-derived; missing-torus rule o = e/gcd(e,r+s-1) (w9r3 (S), AP, not re-derived; the author's DEPENDS-ON line omits it);
  the orbifold RH on the base of the cable space (annulus plus one cone of order 3, which I re-derived from the (3,2)-cable at infinity).
- CONTROLS (failing line): C*xC: chi(X)=0, so the general form delta = chi(X) + sum a_q loses the "1+" (s.2). My Whitney oracle is exactly this chi(X)=0 case.
  Fold cusp W=(z^3+wz,w): all identities hold with chi(X)=0 (oracle_whitney.log), and it dies only at "1+". Danielewski A^2->Y_(l+1): no plane target and no L, so s.1(a) is void.
  Briancon: no mate, no F^. The 3D control: the branch set is a surface, no curve pair and no L, so s.1 is void. RK maps: Theorem A and (B) fail, so there are no disjoint A1 M_j (s.1(b)).
- FIRST GAP (not in this packet's claims): the identities are o-blind, and the uniform o=1 lemma for row 8c stays OPEN. For the consumers, mu>=54 and the placements in s.5 remain.

## 1. (I1') and M_j.cl(A_{3-i}) = L: reconstructed
F^*C_2 is Cartier on the normal surface Y. For any curve Gamma not in its support, the local projection formula holds over each p:
sum_{q over p}(F^*C_2.Gamma)_q = (C_2.F^_*Gamma)_p. For Gamma = M_j with i(j)=1, f_j=1 and M_j = C_1^nu, every branch of C_1 at p is hit once, so F^_*M_j = C_1 near p.
Because M_j is disjoint from all M_{j'} over C_2, near M_j we have F^*C_2 = cl(A_2). Summing over p gives M_j.cl(A_2) = L. For Gamma = cl(A_1), F^_* = d_1 C_1.
This gives d_1 L = cl(A_1).cl(A_2) + sum_{i(j')=2} e_{j'} L = cl.cl + (mu-d_2)L, so cl(A_1).cl(A_2) = L*delta.
The local form (s.1(c)) also checks. Over p: sum_{q in Z_p}(F^*C_1.F^*C_2)_q = i_p(mu-n_p), since F is etale at the n_p X-points. Expanding F^*C_i and using disjointness of the M's,
together with sum_{q over p}(M_j.F^*C_{3-i})_q = i_p, gives i_p(mu-n_p) = I_Z(p) + i_p(2mu-d_1-d_2). OK.
With Y smooth at a Z-point over a transverse p, U_q is toric-smooth, (u,v) -> (u^e,v). The non-M branch lies in X, so cl(A_1) is absent at q, I_Z(p)=0 and n_p = delta. OK.

## 2. (E1'): reconstructed
Each Z-point q lies on exactly one smooth M_j germ, and that germ maps onto a single branch beta_0. Over a nearby generic point of a branch beta != beta_0, every point of U_q lies in X
and is unramified, so a_{q,beta} = deg_q. Over beta_0, a_{q,beta_0} = deg_q - e_j =: a_q. Therefore sum_beta d_beta = br_p n_p + sum_q [(br_p-1)deg_q + a_q] = n_p + (br_p-1)mu + sum_q a_q.
Substitute chi(D) = 2 - sum(br_p-1) and d_i chi(C_i - P) = d_i(1 - sum_{p in C_i} br_{p,i}) into chi(X) = mu chi(A2-D) + sum d_i chi(C_i-P) + sum n_p.
This gives chi(X) = delta - sum a_q, so delta = 1 + sum a_q for a Keller source. This holds for any normal Y. OK.
The smooth-Y local values also check. At a node, the second germ at q lies in X, so deg_q = e and a=0. At a cusp, a=0 would make U_q - M_j (group Z, since the link is S^3 and M_j is an unknot)
a finite cover of the trefoil complement, which is impossible, so a >= 1 needs Y smooth. For a <= e-1 (any normal Y): a generic line section surjects on pi_1,
so the Milnor fibre is connected and chi = (e+a) - 2(e-1) <= 1.
The survivor arithmetic re-checks: 243 - 240 - 81 + 79 = 1, with n_node = 48-27 = 21, n_cusp = 9-5 = 4 and sum i_p n_p = 54 = 9*6.

## 3. Structural list: independent oracle (oracle_struct.py / .log)
The oracle uses a different code path from check_system.py. (i) Gluing: it enumerates every index-N sublattice of H_1(T) = Z^2 in Hermite normal form and reads off the orders of
h_1=(2,3) and h_2=(3,2) (det -5), with no divisibility rule. (ii) Core lifts: a degree-n lift of the order-3 exceptional fibre has fibre degree n/gcd(n,3). A lift of local base degree 1
therefore needs 3 not dividing o, and a lift of base degree 3 is always allowed. (iii) RH is run at genus 0 and genus 1. (iv) The inner tori are R (t=o, re-derived: h = l+6m against <m, t l>)
and M(e) with e/gcd(e,4) = o.
Results: T~ with (o_1,o_2)=(3,9) at N=9 is realisable. The Q options are exactly {R9,M18} and {M9,M18}, each with outer base degrees [1,2]; genus 1 gives no Q.
At T~' (N=18, o_2=9), the achievable o_1 are {2,6,18}, which agrees with L4. The list after d_2 >= 1 is exactly {(24,(3),9,(18)), (8,(3,8,8),9,(18))}, so it agrees with the author.
All d_2=0 rows also have delta<0. mu = d_i + sum e_j holds on every row. delta = 6 for the survivor.

## 4. Defects (non-fatal)
(D1) s.4 says "T~' carries R18 or R6^3". The piece R18 is impossible: it has o=18 and B=1, so it needs a core lift of base degree 1 with 3 | o, and the oracle gives rh_b(18,1) = empty.
Only R6^3 (one core lift of base degree 3, cone 1, b=4) occurs. check_system.core_lifts ignores this constraint and over-generates. The (d,e,delta) data used downstream are unchanged.
(D2) The DEPENDS-ON line omits the w9r3 (S) missing-torus rule o = e/gcd(e,r+s-1), which fixes the M kinds (M18 over P_2, M8 over P_1).

## 5. Scope note for the consumers (w11r3 cusp-orbit and Puiseux (X27))
check_system.py only enumerates singular points off the other curve. Its comment says that on-curve placements are "listed separately", but no code does this.
So "60 configurations" is exhaustive only for that placement. My reviewer's sketch (AP, not a verdict item) reduces the on-curve case to the enumerated one.
Take a Z-point on a cusp branch through which a smooth branch of C_{3-i} also passes. The smooth branch's sheets in U_q lie in X and are unramified, so its meridians act trivially, and U_q
is a cover of the ball branched only along the cusp, so LC applies unchanged. At a node on the other curve, n = 9+9+24-54 < 0. The smooth-Y (X27) conclusion is therefore unaffected:
C_2 must be cuspidal, and e=2a gives a(M18)=9 > 5. The consumers should still state this placement explicitly.

## 6. Not reviewed; non-claims
s.1(e) (cap-core linking), s.3's o-entry remarks, s.5's B_3 question (settled by the w11r3 cusp-orbit review) and check_D.py's realisation of D are not needed by the consumers and were not reviewed.
No exclusion is claimed here, and there is no graph or PLAN change. Row 8c, the (1,9) partner at mu>=54, R5-R7 and JC2 remain OPEN.
Effect: the w11r3 (X27) smooth-Y exclusion at mu=27 loses its w11r2 condition within the scope above. The coordinator decides the status.

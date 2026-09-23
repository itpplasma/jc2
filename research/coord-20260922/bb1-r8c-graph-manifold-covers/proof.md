# Row 8c by finite covers of graph manifolds: S3 alone does not force o=1 (bb1, checkpoint 1)

- CLAIM: (C) REFUTED as stated. Local claim: S3 total space plus a cover compatible with the JSJ torus T imply fibre degree o=1 on every lifted piece over the Seifert piece
  that contains h. Explicit counter-model B: the target is the R7 (2,3)|(2,3) link exterior E=P_1 u_T P_2 of D={x^2=y^3} u {y^2=x^3}. The universal cover of
  N_A = E(K_1 capped along F_*lambda=-h_1+4m_1, K_2 meridian-filled) = S3/O* (|pi_1|=48). Its restriction to E is a degree-48 cover. It has six missing tori over K_1
  (e=8, o=2, f=1, cap = lift of the Keller cap slope) and twelve retained tori over K_2 (t=4). The total space is S3, every piece over P_1 has o=2, and T lifts compatibly.
  (U) Uniformly capped covers never close. If every torus over both K_i is missing, no finite cover is S3, because N(sigma_1,sigma_2) contains an incompressible torus.
  (S) With the hypothesis that each K_i carries a missing torus (C_i in D), the search is exhaustive for index <=7: 14393 subgroup classes, 1157 with admissible R/M types and M over both,
  exactly ONE S3 closure (degree 5). Both of its missing tori have e=2 and o=1. The claim therefore survives here in the only form still relevant.
- STATUS: (C) EXACT-COMPUTATION-SCOPED counter-model: GAP Size=48 and ord h_1=2, cross-checked by Python H_1 of the lifted chain complex. (U) AUTHOR-PROOF. (S) ECS
  (GAP LowIndex, with an independent Python H_1/torus-type replay of all degree-5 candidates). Row 8c remains OPEN.
- BASE: 15837cbd (dirty tree; only this directory written). CELL: FA/08 row 8c (shared blocker of R6 depth>=2 and R7 multi-active).
- MECHANISM: Neumann-style cover theory (a cover = piece covers glued along matching torus lattices; o is constant per piece, as in w9r2 L2), realised as
  permutation representations of pi_1(E) with Keller fillings: retained means m fixes the sheet, fill m; missing means sigma=h^-1 m^(r+s-1) fixes the sheet, fill sigma.
- DEPENDS-ON: w9r3 (S) (the cap projects to -h+(r+s-1)m, independent of e and b; AP+ECS). w10r3 (T) + review-opus (orientation l=-h, lk(h,K)=+rs; IPWS). w9r1 row 7c
  (mu=d_i+sum e_j). D = pi(Y\X) (every C_i in D carries a missing prime). Seifert and Haken facts: standard.
- CONTROLS (failing line): C*xC: dW=S1xS2, so "total space S3" (s.1 test) fails and H_1 has free rank. Danielewski A2->Y_(l+1): the target is not A2, there is no
  plane link, and pi_1(E) of s.1 does not exist (s.1 line 1). Fold cusp W=(z^3+wz,w): not etale, so there is no unbranched cover of E and the R/M dichotomy
  of s.1 fails (the branch curve is a third ramified type). Briancon: no mate. 3D control: no 3-manifold at infinity, s.1 void. RK maps: source not A2, dW_X!=S3, s.1 test void.
- FIRST GAP: a proof that a MIXED closure (missing tori over both K_i) forces o=1 on missing pieces, or a mixed S3 cover with o>1 at index >=8. The 3D input
  alone is refuted by B, so any proof must use "every C_i is in D", or the 4D identity (F), or both.

## 1. The target group and its checks (group.g, checks.g, checks.log)
V_x={|y|<=|x|}, V_y={|x|<=|y|}, T={|x|=|y|}, l_x=arg x loop, l_y=arg y loop. K_1=C_1 n S3_R is a regular orbit of the weight (3,2) action in V_x. The
core U_x is exceptional of order 3. P_1=V_x\K_1 is the mapping torus of the 3-punctured y-disk under rotation by 4pi/3 (base point at y=0):
pi_1(P_1)=<a_0,a_1,a_2,t | t^-1 a_k t = a_(k+1)>, with l_y=a_2a_1a_0, l_x=a_0^-1a_1^-1 t (derived by homotoping the fixed-y loop, and checked by
l_x^3 l_y^2 = t^3 = h_1 in F_3 x| Z), m_1=a_0, h_1=t^3. P_2 is its image under the swap (x,y)->(y,x), which is complex linear and so preserves orientation.
Gluing identifies l_x, l_y. The checks are exact (GAP):
- H_1(E)=Z^2, h_1=6m_1+9m_2, h_2=9m_1+6m_2 (lk=rs=6, lk(K_1,K_2)=9, both positive as in w10r3 s.2);
- both meridians filled gives the trivial group (S3);
- K_2 meridian-filled with cap sigma_1=h_1^-1 m_1^4 on K_1 gives a group of order 48 with H_1=Z/2 (binary octahedral, S2(2,3,4));
- with the mirrored sign h_1 m_1^4 one gets H_1=Z/10, so the sign convention is visible and is the reviewed one;
- both caps give H_1=Z/7+Z/11.

## 2. Counter-model B (C)
The Keller cap slope on dN(K) projects to sigma=-h+(r+s-1)m (w9r3 (S), w10r3 (T)). Hence sigma.h=(r+s-1)(m.h), and the cap has cone r+s-1 downstairs.
Filling K_1 by sigma_1 gives a Seifert space over S2(2,3,4) (the cones are r, s and r+s-1), which is spherical. Let N_A be E with K_1 capped and K_2
meridian-filled. Then pi_1(N_A)=O* of order 48 (GAP), and its universal cover is S3. Restricted to E this is a degree-48 cover in which:
- every torus over K_1 has sigma lifting with degree 1 (missing, f=1). Its index is e=ord(m_1)=8. Its fibre degree is o=ord(h_1)=2, equal to e/gcd(e,4) as w9r3 (S) predicts.
- every torus over K_2 has m lifting (retained), with t=ord(h_2)=4.
- the lifts of T are tori with lattice ker(pi_1 T -> O*). Pieces over P_1 are Seifert with o=2 on all their tori (L2).
Replay (xcheck.py, xcheck.log): regular permutation representation, the 8 relators hold, torus data K1: 6 x (M, e=8, o=2), K2: 12 x (R, t=4),
H_1(filled cover)=0 by Smith form of the lifted chain complex. So S3 total space, JSJ-compatible covering, and a missing piece with o>1 coexist.
Why B is not of the relevant type: over K_2 there is no missing torus, so by row 7c mu=d_2 and F is proper over C_2; then C_2 is not in D. B is the irreducible
sector (D=C_1) with an extra proper curve, and there the reviewed global argument (o | every term of (F), C/31) excludes it. That is exactly where the
4D input enters: B passes every 3D test (S3, the lattices, and L1-L4 of w9r2) and fails only (F).
Lesson: graph-manifold cover theory with an S3 total space cannot prove o=1. The Seifert piece containing h may be covered with fibre degree 2 inside S3.

## 3. Uniform caps never close (U)
Suppose every torus over K_1 and K_2 is missing. Then every filling is a lift of sigma_i, and the filled cover is an honest finite cover of N_B=E(sigma_1,sigma_2).
In N_B, P_i u cap_i is Seifert over D2(3,4): the core cone is 3 and the cap cone is r+s-1=4. It is not a solid torus, so its boundary T is incompressible.
Two such pieces glued along T give an incompressible torus, and pi_1(N_B) is infinite and torsion-free. A finite cover of N_B then has infinite pi_1 and is not S3.
Hence every S3 source mixes R and M tori on at least one K_i. The universal-cover construction of s.2 (which needs a finite pi_1 of a uniform filling) can
therefore never produce the relevant type. The general (r_i,s_i) case runs the same way whenever both core cones and both r_i+s_i-1 are >=2, which always holds.

## 4. Exhaustive small-index search with missing tori on both components (S) (search.g, search7.log)
I enumerated all conjugacy classes of subgroups of index 2..7 of pi_1(E) (GAP LowIndexSubgroupsFpGroup on the simplified 3-generator presentation).
For each class I computed the <m_i,h_i>-orbits on sheets. Every orbit must be R (m fixes it) or M (sigma fixes it, orbit >=2), and each K_i needs >=1 M.
I then filled by lifts g c g^-1 (c=m or sigma) and computed H_1 of the filled subgroup, simplifying the presentation whenever H_1=0.
Counts: 14393 classes; 1169 have admissible torus types; 1157 of these have M over both K_i; 1 has H_1=0. That one (degree 5) simplifies to the
trivial group, so it is S3. Its torus data: K1: (M,e=2,o=1), (R,t=1), (R,t=2,o=2); K2: (R,t=2,o=2), (M,e=2,o=1), (R,t=1).
Replay: xcheck.py recomputes all 6 degree-5 M-on-both candidates from exported permutations without GAP. The same single one has H_1=0; the other five have H_1=Z/12+Z/192.
So, for the (2,3)|(2,3) target and mu<=7, every mixed S3 closure has o=1 on its missing tori. This is consistent with row 8c and is not a proof.
Budget arithmetic (by hand, not a test of existence): chi(A2-D)=5, chi(C_i-Sing D)=-5 (6 points in C_1 n C_2). (F) gives sum_p n_p=1-5(E_1+E_2-mu)=6 at mu=5.
This is not violated. The degree-5 closure is a 3D-at-infinity configuration, NOT a counterexample candidate: there is no polynomial map, and the Stein and R7 consumers were not run.
The R7 owners could use it as a test object.

## 5. Why Neumann's theory gives no more, and the splice attempt
Cover theory reduces an S3 cover to per-piece Seifert covers glued along equal torus lattices. S3 imposes L1/L3 (tree; leaves are solid tori). B shows that
these allow o>1 as soon as one component is uniformly retained. Attempt: replace one retained solid-torus lift V~ of V_y in B (outer lattice <l_x, 4 l_y>) by a
filled P_2-cover X with a missing torus and the same meridian l_x~. Riemann-Hurwitz on the base (chi_orb = -2d/3 + R + sum eps_j/4, with R + sum eps_j = d, and d = gcd(q,3))
leaves only d=3, R=2, one missing torus with eps=1: a disk with one cone 4, a solid torus with |mu_X.h~|=4. But in that case o_X=q/3 and |l_x~.h~_2| = 3 o_X/q = 1, so the meridians differ and the replacement is
not S3 by this route (and q=4 is not divisible by 3, so even d=3 is unavailable in B). This is the concrete form of the first gap. A proof must show that mixing on K_2
destroys the o=2 structure over P_1; the only visible handles are "C_i in D" and (F).

## 6. Verdict
Refuted: the topological local claim (S3 + JSJ-compatible cover => o=1 on the h-piece). Counter-model B is explicit and exact (o=2, degree 48).
Proved: uniformly capped covers never give S3 (U). Exact evidence: every mixed S3 cover of index <=7 of the (2,3)|(2,3) target has o=1 on its missing tori (S).
Row 8c: OPEN. Next test: extend (S) to index 8-12 by gluing P_1- and P_2-piece covers along matching lattices, which avoids a full LowIndex enumeration.
Alternatively, prove that a mixed K_2 forces o | (every P_1-side term of (F)).
Non-claims: no exclusion, no review, no graph change. JC2 remains OPEN.

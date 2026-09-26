# Row 8c source Bezout size identities; the (N) leaf with partner (1,9) at mu=27 SURVIVES (w11r2, checkpoint 1)

- CLAIM: (I1') For k=2 separated components, Y normal, f_j=1 and disjoint missing curves (Theorem A): closure(A_1).closure(A_2) = L*delta, delta:=d_1+d_2-mu,
  and M_j.closure(A_{3-i(j)}) = L for every missing M_j. Locally, i_p(delta-n_p) = I_Z(p) >= 0. For Y smooth, n_p = delta at every transverse point.
  (E1') (E1) is equivalent to delta = 1 + sum_{q in Z} a_q. Here a_q >= 0 counts the own-component retained sheets that converge to the missing point q; this is the
  two-component Theorem Sigma. A cusp forces a_q in [1,e_j-1]; nodes and transverse points force a_q=0.
  (N) at mu=27: the combined system (pieces with RH/L2/L4, then (I1'), (E1'), n_p>=0) FORCES d_1=24, d_2=9, one missing curve over each C_i (e=3 over C_1,
  e=18 with o=9 over C_2), C_2 cuspidal, delta=6, sum a_q=5. It is FEASIBLE: an explicit survivor has 9 transverse points with n_p=6, C_1 nodal with n=21,
  and the C_2 cusp with a=5, n=4. (1,9) is NOT killed at mu=27. The identities do not involve o, so they cannot force o=1 by themselves.
- STATUS: AUTHOR-PROOF (s.1-3) + EXACT-COMPUTATION-SCOPED (check_system.py path A enumeration; path B raw (E1) recomputation, 0 mismatches;
  hand derivation s.4; check_D.py realises the target D). Row 8c OPEN. No exclusion is claimed.
- BASE: f5ce21e4bc2bc64cfbb0c4f0b7fa8722d6a446de (clean tree; only this directory written).
- DEPENDS-ON: Theorem A (IPWS; Z = disjoint A1 curves); w9r1 row 7c (mu=d_i+sum e_j, AP) and f_j=1; (E1)/(B) (IPWS, Orevkov L4.2); w10r3+review-opus (o_2=9;
  a partner of o=9 has degree divisible by 27, IPWS); w9r2 L2/L4 and the g=0 RH leaf rule (AP, as used in w9r3); local projection formula for finite maps (standard).
- CONTROLS: C*xC: chi(source)=0, so (E1') reads delta = sum a_q and delta=0 is allowed (fails at s.2, line "1+"). The disjoint-A1 input also fails (s.1 (b)).
  RK factory: Theorem A and (B) fail (registry l.217), s.1(b) and s.2. Danielewski: no target plane, so there is no L=C_1.C_2: s.1 (a).
  C3: D is a surface, with no curve pair and no L: s.1 void. Briancon: no mate. Henon: D empty, vacuous. l=+h: s.1-3 are orientation-free, and only s.4 uses o_2=9 (l=-h).
- FIRST GAP: nothing here links o to n_p or a_q. For this survivor, the decisive local question is whether a smooth cusp germ model with e=18, a=5 exists. That needs a
  transitive B_3-action on 23 points with sigma_1 of type (18,1^5) and a smooth branched cover (link S3). The uniform lemma needs an o-sensitive input.

## 1. Source Bezout (I1) and its size form (I1')
Set-up: F etale, Y the normalisation of the target in the source function field, F^: Y -> A2 finite of degree mu, Y-X = Z = disjoint M_j = A1 (Theorem A).
In the row-8c cell f_j=1, so F^_*M_j = C_{i(j)}. Pullback: F^*C_i = cl(A_i) + sum_{i(j)=i} e_j M_j, with F^_* cl(A_i) = d_i C_i.
(a) The plane target gives L := C_1.C_2 = sum_p i_p = lk(K_1,K_2), with every point affine (R large).
(b) Local projection formula over p: sum_{q over p} (F^*C_1.Gamma)_q = (C_1.F^_*Gamma)_p. Take Gamma=M_j with i(j)=1, sum over all p, and use M_j n M_j' = empty:
    M_j.cl(A_2) = L. Each missing cap over K_1 therefore carries cap cables of dA_2 of total winding exactly L. Symmetrically, cl(A_1).M_j' = L.
    Take Gamma=cl(A_1): d_1 L = cl(A_1).cl(A_2) + L sum_{i(j')=2} e_j' = cl(A_1).cl(A_2) + L(mu-d_2). Hence cl(A_1).cl(A_2) = L delta.
(c) (I1) exactly: A_1.A_2 (in X) = sum_p i_p n_p, because F is a local isomorphism at each of the n_p points. This equals lk_{dW_X}(dA_1,dA_2), where dA_i includes the cap cables (W_X=B4).
    The difference cl.cl - A.A is I_Z = sum of local intersections of the closures at Z-points. Locally at p: i_p(mu - n_p) = sum_{q in Z_p} (F^*C_1.F^*C_2)_q
    = i_p(mu-d_1) + i_p(mu-d_2) + I_Z(p), so i_p(delta - n_p) = I_Z(p) >= 0. This is the non-transverse analogue.
(d) rho level at a transverse p (C_1, C_2 smooth and transverse). pi_1 = Z<m_1,m_2>, and orbits correspond to points over p. Y smooth makes each orbit toric-smooth,
    (u,v) -> (u^a,v^b). An X-point has a=b=1 with both branches retained. So n_p = |Fix m_1 n Fix m_2| minus the common fixed sheets on an e=1 missing curve.
    A Z-point on M_j (j over C_1) has a=e_j and b=1, with the other branch in cl(A_2) (not a missing curve, by disjointness). Counting the retained sheets over the C_2-branch:
    d_2 = n_p + sum_{j over C_1} e_j, so n_p = delta. Without smoothness, n_p = delta - sum_{q in Z_p} a_q (s.2).
(e) Cap-core size (AP, sign convention not fixed): J_j = dnu, where nu is a normal disk to M_j at a generic point. Then lk_{dW_X}(J_j, dA_i) = +-e_j if i=i(j), else 0.
    Proof: pair Sigma = S - nu (S in W_X, dS=J_j) with F^*C_i. F^_*Sigma is closed in B4, so Sigma.F^*C_i=0, and Sigma.M_j' = -delta_jj'.

## 2. (E1) as a two-component Theorem Sigma (E1')
At p in P, let br_p be the number of branches of D. Over each branch beta, d_{i(beta)} = n_p + sum_{q in Z_p} a_{q,beta}, and mu = n_p + sum_q deg_q.
For q on M_j over the branch beta_0: a_{q,beta} = deg_q for beta != beta_0 (only M_j is missing in U_q), and a_{q,beta_0} = deg_q - e_j =: a_q.
With chi(D) = 2 - sum_p (br_p - 1) (C_i^nu = A1), (E1) becomes delta + sum_p eps_p = 1, where eps_p = n_p + mu(br_p-1) - sum_beta d_beta = -sum_{q in Z_p} a_q.
So delta = 1 + sum_q a_q >= 1, and n_p = sum_beta d_beta - mu(br_p-1) - sum_{q in Z_p} a_q.
The general-k form is sum d_i - (k-1)mu = 1 + sum a_q. For k=1 this is Theorem Sigma (R/gluing-two-branch, sum Delta = d-1).
Local values (Y smooth): transverse point: a=0 and n=delta. Node of C_i: a=0 and n = 2d_i-mu.
Cusp of C_i: if a_q=0, U_q\M_j (group Z) would be a finite cover of the trefoil complement, which is not virtually cyclic. So a_q >= 1.
The Milnor fibre of l.F^ at q has chi = (e+a) - 2(e-1) = 1-mu_M, so a <= e-1.

## 3. Consequences valid for every row-8c configuration with k=2 (AP)
d_1+d_2 >= mu+1. Every transverse point of C_1 n C_2 has n_p = delta >= 1. d_i >= 1 whenever L > 0 (by M_j.cl(A_{3-i}) = L).
A nodal C_i needs 2d_i >= mu. A cuspidal C_i contributes at least h_i (the number of missing curves over it) to delta-1.
None of these involves the fibre degree o. o enters only through d_i = sum (t over retained tori) with t = o, and through the missing-torus rule o = e/gcd(e,r+s-1).

## 4. Checkpoint: the (N) leaf with partner (1,9) at mu=27
Inputs: (r,s)=(2,3) on both sides, L=9. Leaf over P_1: degree 9, o=3, inner tori R(t=3), R(t=3), M(e=3, c=4). Core images (1,0),(0,1),(-2,-9),(-9,-2).
Q~ over P_2 has degree divisible by 27, so it is the whole P_2-cover.
Hand derivation (path B of the structural part):
- Q~: o=9, base degree 3. The core lift is single (cone 1). RH: -2 = 2 - b, so b=4. The inner base degrees (R9:1, M9:1, M18:2, since o(18)=18/gcd(18,4)=9) sum to 3, and
  the outer tori are T~ (1) plus base degree 2. So Q~ has inner {M18,R9} or {M18,M9} and outer {T~, T~'} with deg T~'=18. {M18,M9} has d_2=0, contradicting s.3. So d_2=9,
  and the only missing curve over C_2 is M18 (e=18, o=9, c=2).
- P_1-side piece at T~': degree 18, L4 gives (d_1,o_1) in {(1,18),(3,6),(9,2)}. RH (g=0) admits o=18 {R18}, o=6 {R6^3} and o=2 {M8,M8,R2} (the script found the last one).
  delta = d_1+9-27 >= 1 forces d_1 >= 19. {M8,M8,R2} gives d_1 = 6+2 = 8 and dies. The other two give d_1 = 24, m_1 = 3, delta = 6.
- (E1'): sum a_q = 5. A node of C_2 would need 2*9 >= 27, which fails, so C_2 is cuspidal and the M18-point there has 1 <= a <= 17 and a <= d_2 = 9.
Path A (check_system.py) enumerates the pieces (RH, L2, L4) and the D-configurations (node/cusp, partitions of i_p, a_q ranges), and imposes s.1-2. It finds 60 feasible configurations,
all with (d_1,d_2) = (24,9) and C_2 cuspidal. For each one, path B recomputes (E1) from the raw Euler data: 0 mismatches (check_system.log).
Explicit survivor: C_1 = (t^2+1, t^3-t) is nodal at (2,0). C_2 = (u^3+2, u^2+3) is cuspidal at (2,3). There are 9 distinct transverse points (check_D.py/.log).
With n_p = 6 at each of them, n_node = 21 and n_cusp = 4 (a = 5): (E1) gives 243 - 240 - 81 + 79 = 1, and the Bezout sum is 54 = L*delta with I_Z = 0.
Verdict: the integer system is FEASIBLE. (1,9) at mu=27 survives, and the survivor is sharper: d=(24,9), one missing curve per side (e=3 and e=18), T~' carries R18 or R6^3, and
the cusp of C_2 carries a=5.

## 5. Uniform lemma: not obtained; exact first gap
The conjecture "(I1)+(I2)+(E1)+(T) force o=1" is not proved by this route. (I1') and (E1') are o-blind. The (T) leaf equation involves the windings, and s.1(e) gives
exact cap-core linkings with the whole of dA_i, but their componentwise split is again sign-free (w11r1 s.2).
Decisive next falsifier for this survivor: the local cusp model with e=18 and a=5. It needs a transitive rho: B_3 -> S_23 with rho(sigma_1) of cycle type (18,1^5), whose filled
branched cover is S3 and in which the 18-cycle lifts to an unknot mapping with degree 1. If no such model exists, the survivor dies; other cusp splits (C_1 cuspidal too) remain in the log.
Novelty: grep of the atlas and registry for Bezout, n_p and intersection number found only Oka-Sakamoto (QC) and Theorem Sigma (k=1). The k=2 size identity cl.cl = L delta,
n_p = delta and M_j.cl(A_{3-i}) = L appear to be new here (AUTHOR-PROOF, unreviewed).
Non-claims: no review, no graph change, no exclusion; row 8c, R6 depth>=2 and R7 multi-active stay OPEN; JC2 remains OPEN.

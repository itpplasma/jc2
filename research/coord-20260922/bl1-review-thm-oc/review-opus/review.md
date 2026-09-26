# Fresh review of bb7 Thm OC, its Corollary, the (O) re-check and the bl1 review (review-opus)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (O) and Thm OC(a)-(c). The Corollary's logic passes: the route is retired as CIRCULAR. I agree with bl1.
- SCOPE: a Keller pair (P,Q) with JF=k!=0 that realises the row-8c (N) leaf (3,7,4) in the NQ setting: X=A^2_(f,u) inside Y=X u M, M=Mbar-pt,
  twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, v_N monomial (4,-19) on C[f,u], and 03 corner chart (0) with (r,s,e,k)=(2,3,3,7) and A0(0)!=0.
  All z, z', p_N and deg_u P are covered; A0 may be constant or not. For no D in {E1,E2,E3,N} is F_* ord_D a positive multiple of v_c.
- NOT AN EXCLUSION: this is a no-go for one route. The leaf, chart universality and row 8c remain OPEN.
- FIRST BAD BRIDGE: none. One non-load-bearing defect: bl1 s.3 and check_oc.py (2) use the E1 ray (-1,3) as universal. The registry's
  C_20260923_ROW8C_E1_FACE_CORNER_DEFECT_CONTROL (IPWS) refutes that ray; a(E1)=2 still holds by the chart Jacobian (s.2 below).
- DEPENDS-ON (as recorded): NQ s.2(i) (IPWS), 03 chart (0) (IPWS), twig self-intersections (bb2/NQ), cr1 (V) (QUOTED-CHECKED; I re-derived it).
- CONTROLS: the torus monomial pair realises exactly the forbidden N-over-3v_c configuration, and OC(c) fails there only at "exponents >= 0"
  (the source lacks the plane). Morrow/Ramanujam fails at the Keller line (no mate, J=0). 3D: no twig or 2x2 grading, so OC is local only.
- ORACLES (mine, new code paths): oracle_a.py (sympy, exact) and oracle_b.py (GF(p) plus integer census). Both exit 0 with ALL PASS; logs in this directory.
- BASE: dd735ccc. Input sha256 prefixes: bb7 proof.md a52f009b, bl1 review.md 6990e18a, check_oc.py cd9e3017. I wrote only in review-opus/.

## 1. What was reconstructed independently
(V) derivation. Near the generic point of D -> D', F^*t' = unit*t^o. Then F^*(dt'^ds') has t-order o-1 (char 0). Writing the
source form df^du and the target form dP^dQ in log-discrepancy form gives a(D) + ord_D JF = o a(D'). The formula was checked on explicit maps
(oracle_a A3): phi_e(t,c)=(t^-2e, c t^-3e) realises e*v_c with 1+ord Jac = -5e for e=1,2,3, and psi(t,c)=(t^4 c, t^-19) realises v_N with -15.
A3 also checked on random h(P,Q) that ord_t phi^*h equals the (-2,-3)-monomial value. So a(v_c)=-5 and a(N)=-15 are confirmed by a route
different from the toric sum alpha+beta.
OC(a). deg(M->C_1) divides deg P|M=2 and deg Q|M=3, so M -> C_1 is birational. C_1 has one place at infinity and one characteristic
exponent, 3/2. Its node is v_c(h) = ord_{s=inf} h(s^2,(q3+xi)s^3) with xi generic, i.e. monomial (-2,-3) in (P,Q). This needs only A0(0)!=0.
OC(b)-(c) use only a(v_c)=-5, v_c(P)=-2 and v_c(Q)=-3, so the theorem does not depend on the node reading beyond this definition.

## 2. Twig thinness without toric rays (oracle_a A1-A2)
Chart (0) gives det d(P,Q)/d(u,w) = 9 u w^2 for every A0(u). With k df^du = 9uw^2 du^dw and du^dw a unit form on the chart:
a(Mbar)=1+2=3 (this equals e_M=3, as (V) predicts over the affine curve C_1) and a(E1)=1+1=2.
Adjunction K.E+E^2=-2 with K = sum (a-1)E gives, for an interior member, the sum of its neighbours' a = (-E^2) a. It then yields a(E2)=-1, a(E3)=-4
and a(N)=-15. This agrees with NQ(i) (1-5, 4-19), which is an independent input. The Mbar leaf equation a(E1) = 1*a(Mbar)-1 closes the chain.
So (a_Mbar, a_E1, a_E2, a_E3, a_N) = (3, 2, -1, -4, -15). Only -15 lies in -5*Z_{>0}, which proves OC(b). E1 need not be monomial.

## 3. OC(c), the decisive line
Suppose F_* v_N = o v_c. By (V), -15 = -5o, so o = 3 and (v_N(P), v_N(Q)) = (-6,-9). The components of J(P_a,Q_b) have weight a+b+15 >= 0,
so the weight-0 part of J = k is J(in P, in Q) = k. Every weight -6 monomial f^i u^j with i >= 0 or j >= 0 lies in g^2 (f^19 u^4)^N, where g = f^4 u.
Every weight -9 monomial lies in g^3 (f^19 u^4)^N. Hence J(in P, in Q) is divisible by f^19 u^4 and has no constant term. This is a contradiction.
Oracle B1 checks this exhaustively over pairs in a box under four exponent regimes. A constant is impossible for the plane, for u-Laurent and
for f-Laurent exponents, and possible only on the torus.
Torus control (B1): P = f^-11 u^-2 and Q = f^12 u^3 have J = -9 (constant). They give v_N(P^a Q^b) = 3 v_c(P^a Q^b) for all a,b, and a(N) = -15 = 3a(v_c).
So N does lie over 3v_c there. OC(c) breaks exactly at "P, Q in C[f,u]", where the plane (both exponents >= 0) is used. The bl1 remark that
f-exponents >= 0 suffice is correct; j >= 0 also suffices.
(V) pins o = 3. Without (V), o >= 3 would leave the AM-stuck case, so OC(c) makes genuine use of (V) (bl1 s.4 remark confirmed).

## 4. (O) re-check by the sqrt route (oracle_b B2)
Q comes from one global linear solve over GF(1000003): J(P,Q) = k + (positive weight), with in Q = beta u^3. This differs from the author's
level-by-level integration. P = alpha u^2 plus 6 random terms of weight in (-34,30]. Then s = sqrt P is a truncated series.
For 5 random seeds and the graded control: each in(R) of the Step-1 loop is a pure u-power, the steps are j = -1..3, v(R) = 23,
in R = -(k/2alpha) f/u, and gamma_3 != 0. P*Nm is computed as an exact polynomial, so v(Nm) = v(P*Nm)+38 = -34 and gcd(38,57,34) = 1, i.e. o_N = 1.
Limits: finite field, one box, and P-weights above -34. My first box (weights down to -38) was too small for three seeds. Those seeds were
reported as inconsistent and are not counterexamples; the box was enlarged first, and after the weight restriction all seeds pass.
(O) needs only in_N P, in_N Q and v(J-k) > 0. OC(c) subsumes it, since p_N = 38 != 6.

## 5. Corollary, retirement, and the bl1 correction
S = "every Keller realisation has F_* v_N = o v_c". By OC(c), S holds iff the leaf has no Keller realisation. So "(O) + node-location lemma =>
3|p_N" is circular: its middle lemma is equivalent to the conclusion. Retire it as circular, not as false. The ledger sentence in bl1 s.8 is accurate.
bl1's correction to "NOT RETIRED" is right. The adjacency statement A (the h~-piece node lies on the twig) implies emptiness through OC.
Emptiness implies A vacuously. So A is the RED cell restated in JSJ language, with no reduction. It can remain a target formulation,
e.g. for a topological proof via w9r3 (S), but it must not be booked as progress or as a sub-lemma.
Unreviewed readings (not used by OC or the Corollary): bb7 s.2(d) (N' at 80/19); bb7 s.3 "S cannot come from the source data alone";
bl1's sentence "a proof of A must itself use J = const". The Morrow/Ramanujam point supporting it is heuristic.

## 6. Dependency closure and applicability
OC applies to an actual plane Keller pair only through the NQ setting (bb2 structure lemma: pi|X = (f, c f^5 u + beta(f)), twig, chart (0)).
Chart universality ((b1) in FA/14 s.3) is OPEN, so OC says nothing about realisations outside that chart. Inside it, a(E_i) needs only
chart (0) and the self-intersections; a(v_c) needs only deg(P|M, Q|M) = (2,3); OC(c) needs NQ(i) monomiality of v_N and P, Q in C[f,u].
(V) is QUOTED-CHECKED (FJ11). I re-derived the d(F,nu) = 0 form and did not reopen the quote. No input changed at dd735ccc (hashes above).
Registry grep: Thm OC, (O) and the node-location route have no entry, so there is no duplicate claim. C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER
already closes p_N = 38 in-chart, and OC adds no exclusion.

## 7. Card (10 lines)
1. OBJECT: bb7 (O)-check, Thm OC(a)-(c), Corollary; bl1 review of the same.
2. VERDICT: INDEPENDENT-PASS-WITH-SCOPE (fresh Opus reviewer, neither the author nor bl1). This is a route no-go, not an exclusion.
3. SCOPE: Keller realisations of the (N) leaf (3,7,4) in the NQ setting with chart (0), A0(0)!=0, all z, z', p_N, deg_u P.
4. RESULT: no twig divisor E1-E3, N satisfies F_* ord_D = o v_c. The node-location route to 3|p_N is retired as CIRCULAR.
5. KEY LINE: (V) gives o = 3 at N, so (p_N,q_N) = (6,9) and in P, in Q lie in g^2, g^3 * C[f^19u^4], so f^19 u^4 divides J(in P, in Q), which cannot equal k.
6. DEPENDS: NQ(i) IPWS; chart (0) IPWS; twig self-intersections; (V) QUOTED-CHECKED.
7. DEFECT: the E1 ray (-1,3) in bl1 s.3 and check_oc (2) is refuted (IPWS registry); a(E1)=2 survives via the chart Jacobian 9uw^2.
8. CONTROL: torus pair f^-11u^-2, f^12u^3 realises N over 3v_c; OC fails exactly at the plane hypothesis. Morrow/Ramanujam fails at J = 0.
9. ORACLES: oracle_a.py and oracle_b.py, ALL PASS (EXACT-COMPUTATION-SCOPED, finite boxes); check_oc.py rerun here: ALL PASS.
10. OPEN: the leaf itself, chart universality (b1), the in-chart tail (b2). The adjacency statement A equals the RED cell and is not a reduction.

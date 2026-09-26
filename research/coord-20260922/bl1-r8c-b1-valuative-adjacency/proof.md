# Row 8c (b1): the whole (N)-leaf twig maps into one direction at v_c, so no extension of v_c lies on the twig (bl1)

MECHANISM (one line): a path along the twig in the source valuative tree at infinity of A^2, the Keller change of variables (V) (and its log form
delta(w)=a(w)-w(P)-w(Q)>=0), and pole bounds from the twig intersection numbers show that F_* never meets v_c on [E1,N].
F_*(E1) lies in the direction lambda=A0(0)^3 at v_c, so the whole twig maps into that direction.

- CLAIM (Theorem TD). Every Keller realisation of the (N) leaf (o,k,c)=(3,7,4) (all z, z', p_N, AM-stuck or not) satisfies the following. (i) No
  valuation on the closed twig segment [E1,N] of the source tree lies over v_c: neither the vertices E1,E2,E3,N nor any quasi-monomial valuation
  at a corner E_i n E_(i+1). (ii) For every w in [E1,N], F_* w lies in the direction T_lambda of v_c at the point x=lambda:=A0(0)^3 of E_c. Hence
  3w(P)=2w(Q) and w(P^3-lambda Q^2)>3w(P). (iii) Consequences: (p_D,q_D)=h_D(2,3) for D=E1,E2,E3,N. The twig zero counts are z=2m, z'=3m
  (m in N^3). The initial forms satisfy in_N P=c m_N^2 and in_N Q=c' m_N^3, with c^3=lambda c'^2 and h_N>=7. (iv) At bb2 chart scope (v_E2=-deg_u):
  deg_u Q=(3/2)deg_u P, the leading u-coefficients are c phi(f)^2 and c' phi(f)^3, g=gcd(d,n)=d/2 and r=2. So odd d is excluded, and so is
  d=12 with g=4. With the two-output box (IPWS, chart): h_N>=59.
  NO-GO (the requested implication). "Some extension w of v_c is the twig node adjacent to Mbar, or lies on the twig" is FALSE for every Keller
  realisation, by (i). Proving it is exactly as hard as excluding the (N) leaf. This extends Thm OC (Cor) from the twig vertices to the whole
  twig segment, and at E1-E3 and on the edges it does not use OC.
- STATUS: TD (i)-(iii): AUTHOR-PROOF on IPWS inputs; (iv) AUTHOR-PROOF at chart scope. EXACT-COMPUTATION-SCOPED arithmetic and control oracle
  (check_td.py, check_td.log, exit 0). No review. It excludes only the non-proportional sub-class; the (2:3)-proportional residual stays OPEN.
- BASE: dd735ccc (origin/main at c492bd5b/471bded6, which change no dependency). Only this directory is written. The task text named bb8-...; the harness
  assigned bl1-..., which is used here.
- CELL: FA/08 row 8c, (N) leaf (3,7,4), AM-stuck (b): (b1) chart universality / JSJ-adjacency reading; (iv) sharpens (b2) (FA/15 s.3).
- DEPENDS-ON: w9r3 corner chart Q=u^-3, P=u^-2(A0(u)+u^7 w^3), A0(0)!=0 (IPWS via NQ); twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N with boundary
  valence 2 and the pole identities (NQ s.3 / bb4 Lemma P derivation, IPWS); a-values from a(Mbar)=e_M=3 by adjunction (cr1 (T), re-derived in
  check_td). NQ(ii) (IPWS; max(p_N,q_N)>=19) only at the vertex N. (V) (QUOTED-CHECKED, cr1 s.1; here re-derived in log form). Thm OC is NOT
  needed: its content at N is NQ(ii). Chart scope (v_E2=-deg_u, NQ s.1) only for (iv).
- CONTROLS (line where each fails):
  - Graded C x C* pair P0=u^2, Q0=u^3+lam f/u. It has no Mbar, no E1 anchor, and no pole identities (u^-1 is regular), so it fails at the s.1 anchor
    and at Step 1. It SATISFIES the conclusion: its E2, E3, N analogues lie in T_1. Its unique v_c-extension is the (f,u)-monomial (-4,-1), beyond the
    root, off the twig (check_td Part B).
  - Morrow P=g^2, Q=g^3: J=0, so F_*w is not a valuation of C(P,Q). It fails at Steps 2-3 (F_*w a valuation; rank and (V)), and the conclusion holds vacuously.
  - Danielewski A^2->Y_(l+1) (review-luna): no target (P,Q) and no v_c; void at the s.1 anchor. Fold W=(z^3+wz,w): JF is not constant, so the s.1 identity for delta fails
    (ord JF enters); it fails at Step 2.
  - Briancon: no mate. RK and C* x C pairs: the source is not A^2, so there is no twig and there are no pole identities (Step 1).
  - 3D control (docs/control-normalization.md): no twig. Step 1 uses that removing v_c disconnects a tree (directions = points of the curve E_c).
    In dimension 3 the directions at a divisor form a surface, and a path can go around.
- FIRST GAP: TD says where the extensions of v_c are NOT. Wherever they are, F maps the twig component into T_lambda. The residual is exactly the
  (2:3)-proportional, Morrow-shaped N-data, and both controls realise that shape. An exclusion must use an input that the controls lack, beyond TD.
  In the graded control the extension is on the (f,u)-monomial line beyond the root. Locating it in general (for example on [E2,root]) is open.
- NON-CLAIMS: no exclusion of the (N) leaf, no JC2 statement. (iv) is chart-scoped. The brute-force check re-verifies the arithmetic, not the
  geometric inputs.

## 1. Setting and the target-side direction
X=A^2 (source) and Y=X u M. Xbar is a smooth compactification of X whose boundary contains the SNC chain Mbar-E1-E2-E3-N (self-intersections
-1,-1,-2,-4; E1,E2,E3 meet no other boundary curve). P,Q are in O(Y), and J(P,Q) is a nonzero constant. p_D=-ord_D P and q_D=-ord_D Q.
Target: v_c is the (-2,-3)-monomial valuation in (P,Q) (Thm OC(a)); a(v_c)=-5. On its divisor E_c, the functions e:=P/Q and x:=P^3/Q^2 are toric
coordinates, since the exponent matrix [[1,-1],[3,-2]] has det 1. E_c={e=0}, with P=x/e^2 and Q=x/e^3.
Direction set. For lambda in C*, T_lambda := {nu : nu(e)>0, nu(x-lambda)>0}. These are the valuations centred at the point (0,lambda) of E_c.
For nu in T_lambda: nu(x)=0, so 3nu(P)=2nu(Q), and nu(P^3-lambda Q^2)>3nu(P).
Anchor. In the corner chart, v_E1=ord_u. v_E1(e)=1>0 and x-lambda=(A0(u)+u^7w^3)^3-A0(0)^3 has ord_u>=1. So F_*v_E1 is in T_lambda.
Log discrepancy. a(w)=1+ord_w(df^du). Since dP^dQ=J df^du with J constant, delta(w):=a(w)-w(P)-w(Q)=1+ord_w(dP/P ^ dQ/Q). If F_* ord_D=o v_c,
then (V) gives a(D)=-5o, and ord_D P=-2o, ord_D Q=-3o, so delta(D)=0.

## 2. Proof of TD
Step 0 (the path). Let w_tau, tau in [0,3], run through the three corner families at E1nE2, E2nE3 and E3nN. At a corner xi with local equations
t1 (for E_i) and t2 (for E_(i+1)), w_(s,t) is the monomial valuation with w(t1)=s and w(t2)=t, where (s,t)=(1-tau',tau'). Consecutive families
agree at the vertices. For each G in C[X], tau -> w_tau(G) is continuous. Indeed G=t1^(-g_i) t2^(-g_(i+1)) h with h regular at xi, and w(h)
is a minimum of finitely many linear forms over the Newton polygon of h. The conditions defining T_lambda are strict inequalities between such
functions, and they are scale-invariant.
Step 1 (P has a pole along the whole path). At xi write P=t1^(-p_i) t2^(-p_(i+1)) g. Here g|_{E_i}=t2^m*(unit) with m=(H_P.E_i)_xi<=z_i, where
H_P is the horizontal zero divisor. So w(P)<=-s p_i-t(p_(i+1)-z_i). The twig relations (div P).E_i=0 with m0=ord_Mbar P=0 give:
p_2-z1=p_1=2; p_3-z2=2p_2-p_1>=p_2>=2; p_N-z3=4p_3-p_2>=3p_3>=6. Hence w_tau(P)<0 for all tau. The same bound holds for Q, with q_1=3.
Step 2 (no point of the path lies over v_c). Suppose F_* w=o v_c with w on the path. If (s:t) is irrational, w has rational rank 2, while o v_c
has rank 1. Finite extensions preserve rational rank, so this is impossible. So w is divisorial, with (s,t) coprime, a(w)=s a_i+t a_(i+1),
a=(2,-1,-4,-15), a(w)=-5o and w(P)=-2o.
 [E1,E2]: -2o<=-2(s+t), so o>=s+t. Also 2s-t=-5o<=-5(s+t), so 7s+4t<=0: impossible.
 [E2,E3]: -2o<=-(s+t)p_2<=-2(s+t), so o>=s+t. Also -s-4t=-5o, so 4s+t<=0: impossible.
 [E3,N]: -2o<=-p_3(s+3t)<=-2(s+3t), so o>=s+3t. Also -4s-15t=-5o, so s<=0. Hence w=N, o=3 and (p_N,q_N)=(6,9). This contradicts NQ(ii).
 The vertices are the endpoint cases, with exact pole orders (check_td Part A, 757001 cases, one survivor: N with z=0 and o=3).
 Hence F_*w is never a multiple of v_c on the path. (delta>0 on edges is NOT claimed: horizontal zeros at a corner lower it.)
Step 3 (the crossing lemma). Let B={tau : w_tau not in T_lambda}. B is closed, and 0 is not in B. Suppose B is nonempty, and let tau*=min B and
nu=F_* w_tau*. nu is a valuation because F is dominant. By continuity from the left, nu(e)>=0, nu(x)=0 and nu(x-lambda)>=0, so nu>=0 on C[e,x].
If nu(e)=0, then nu(P)=nu(x)-2nu(e)=0, which contradicts Step 1. So nu(e)>0 and nu is centred on E_c. Since tau* is in B, nu(x-lambda)=0.
Two cases remain.
(a) The centre is the generic point of E_c. Then nu dominates the DVR at E_c, so nu=c ord_(E_c)=c v_c. This contradicts Step 2.
(b) The centre is (0,x0) with x0!=lambda. For tau<tau*, nu_tau(x-lambda)>0 gives nu_tau(x-x0)=0. So
    w_tau(P^3-x0 Q^2)-2w_tau(Q)=0 on [0,tau*), and it is >0 at tau*. Since P^3-x0 Q^2 lies in C[X], this contradicts continuity.
Hence B is empty, which proves (ii). (i) is Step 2. (iii): at every vertex, 3p_D=2q_D. With p_2=2+z1, q_2=3+z1' (ord_Mbar Q=0),
p_3=2p_2-2+z2, q_3=2q_2-3+z2', p_N=4p_3-p_2+z3 and q_N=4q_3-q_2+z3', this gives 3z_i=2z'_i for each i. At N, in_N P^3=lambda in_N Q^2 in the graded ring (a UFD), so in_N P=c m^2 and in_N Q=c' m^3.
h_N>=7 follows from NQ(ii). (iv): at chart scope v_E2=-deg_u, so (deg_u P,deg_u Q)=h_2(2,3) and in_E2 gives the leading u-coefficients.
Since d does not divide 3d/2, Q is already u-minimal: n=3d/2, g=d/2 and r=2 (compare bb7 Thm T: d=8, g=4, n=12, A=c alpha^2 agree).

## 3. First checkpoint (controls), what is retired, what remains
Graded control (check_td Part B, exact). v_c has a unique extension: the (f,u)-monomial (-4,-1), with e=1, f=2, a=-5, J(in P, in Q)=-2lam!=0.
Walking the monomial line (a,-1) from E2 (a=0), the first weight to leave T_1 is exactly a=-4, and it is that extension. This is the
crossing lemma in action. No other point on the walked segment has delta=0 and ratio 2:3.
Morrow (bb2): P^3=Q^2 identically. F is not dominant, v_c has no extension, and every twig valuation satisfies (ii) vacuously.
Inequality used: delta(w)>=0 with equality iff F_*w is (P,Q)-monomial, the linear a-values on twig edges, and the pole bounds of Step 1.
The pole bounds need the compactified A^2 source (the twig). The graded control escapes at Step 1 (no Lemma P), and Morrow at Step 2/3 (J=0).
RETIRED (exact implication): "the extensions of v_c located via A, alpha and key polynomials force some w onto the twig (the JSJ-adjacency
reading of w9r3 (S)), which then excludes the (N) leaf by OC". Its premise is false for every Keller realisation (TD(i)). Any proof of the
premise from leaf data must derive a contradiction from Keller, so it is equivalent to closing the leaf. This supersedes the vertex-only
retirement in bb7 s.3.
NOT RETIRED: excluding the (2:3)-proportional residual with a Morrow-shaped N form, h_N>=7 (chart: h_N>=59, n=3d/2). Also the location of the
extensions off the twig.

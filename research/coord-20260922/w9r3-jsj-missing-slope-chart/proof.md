# Missing-cap slope at fibre degree o>1 and the L3 leaf condition (w9r3, checkpoint 1)

- CLAIM: (S) At a missing torus T_M with f=1 and corner chart Q=u^-s, P=u^-r(A0+u^k w^e), k=eb+r+s-1, gcd(r,s)=1, the cap meridian is lambda=nu-b m in the integral basis
  (nu=u-circle d0, m=w-circle h0) of H_1(T_M), for EVERY fibre degree o. With g=gcd(e,k)=gcd(e,r+s-1): o=e/g, eps=g, closed fibre lift h~=(k/g)m-o nu (primitive),
  lambda=((r+s-1)/e) m-(1/o) h~ over Q, cap cone order c=|lambda.h~|=(r+s-1)/g>=1 (never a fibre-slope filling). At o=1 this is lambda=a m-h, a=(r+s-1)/e (w9r1 (ii)).
  Consequence: o>1 <=> e does not divide r+s-1. (N) The requested implication "lambda makes the L3 leaf condition fail at o>1" is FALSE at the level of L1-L4 + chart:
  first surviving tuple (r,s)=(2,3) (partner (2,3), Delta=5), e=3, k=3b+4 (any b), beta=0, lambda=nu-b m, o=3, eps=1, c=4, realised by an explicit degree-9 cover of the
  cable space whose filled piece is a LEAF SOLID TORUS (base disk, one cone 4). The o-weighted per-side orbifold Euler count is a tautology independent of o (s.5).
- STATUS: (S) AUTHOR-PROOF on reviewed chart inputs + EXACT-COMPUTATION-SCOPED (check_slope.py, 12792 cases, two code paths, 0 mismatches). (N) EXACT-COMPUTATION-SCOPED
  local counter-model (check_leaf.py: explicit permutations). Cell row 8c stays OPEN; option (2) of the w9r2 gap is closed NEGATIVELY; e_j | k_j not derived.
- BASE: deb9326f (dirty tree; only this directory written).
- DEPENDS-ON: 03-marked-collar-repair s.2-3 eqs (0),(6)-(9) (IPWS at SP1-SP4 via review-marked-cap; hM-free by CAP_hM rows 5-7e, w7r3 adapter s.1, IPWS);
  w9r2 L1-L4 (AP); w9r1-R7 s.2 (i)-(iv); A1 chart-tail dictionary (IPWS: g_chart=alpha; smooth Y gives g_chart=1, empty arm, so the chart IS eq. (0)).
- CONTROLS (failing line): C*xC: dW=S1xS2, L1 and L3 fail (s.6); chart (0) exists but S3 does not. Danielewski A2->Y_(l+1): no plane link, no chart at infinity,
  s.1 void. RK G1: source not A2, row 4 (dW_X=S3) fails, so L3 fails. Witness W (w8r3): f=2, no Mbar/cap, eq. (0) needs f=1 (row 2d), so lambda is undefined there (s.6).
  C3: no 3-manifold at infinity, s.1 void. Briancon: no mate. Henon: mu=1, D empty.
- FIRST GAP: the 4-dimensional per-component Euler identity 1=mu chi(A2-D)+sum_i d_i chi(C_i-Sing)+sum_p n_p restricted to the pieces over one side (terms divisible by o(P~)),
  i.e. option (1) in its 4-dimensional (not orbifold) form; plus, for R6 depth>=2, a corner chart with non-coprime (r,s) (03 Lemma A needs gcd(r,s)=1).

## 1. Chart data (smooth Y) and scope
Cell 8c in R7 (Y smooth, M_j=A1, f_j=1). By the reviewed A1 chart-tail dictionary, the cyclic chart at a missing point has order g_chart=alpha(arm); smooth Y means g_chart=1
and an empty arm (alpha,beta_tail)=(1,0), so the chart is the corner (0) of 03: Mbar={w=0}, B={u=0}, Mbar^2=-b, Q=u^-s, P=u^-r(A0(u)+u^k w^e), k=eb+r+s-1.
CAP_hM rows 5-7d make (0), the tube equations eta=u^k w^e (row 7c) and the disk cap Delta_j (row 7d) hold for each j independently (hM-free). Only row 7e used "e | k";
we redo 7e without it. Here (r,s) are the pole orders on the component E1 of B meeting Mbar_j; in R7 separated (both k=2 and sole-active) E1 lies over the place of
C_i and (r,s)=(r_i,s_i), coprime; Lemma A (root separation) uses gcd(r,s)=1. For R6 at depth>=2 the pole orders on E1 are not coprime (e.g. (8,12)), Lemma A fails as
written, and (S) is NOT claimed there; see FIRST GAP.
Fibre. By Lemma A (3), the weighted action (r,s) pulled back to the original tube is one negative u-turn with eta fixed. In R7 separated this is the fibre h_i of the
cable space V_i\N(K_i) on dN(K_i): the (r_i,s_i) Seifert fibration of S3 with exceptional U_x,U_y restricts to the cable-space fibration (w9r1 (iii)).

## 2. The slope without e | k (proof of (S))
On T_M={|u|=eps,|w|=rho} take nu=d0 (positive u-circle), m=h0 (positive w-circle). The covering T_M -> target torus in (l,m_K) coordinates (l=u-loop, eta fixed;
m_K=eta-loop) is nu -> l+k m_K, m -> e m_K (eta=u^k w^e): index e lattice Lambda=<l+k m_K, e m_K>, L2 with beta=0. Target fibre h=-l.
(i) Fibre lift. t(-l) lies in Lambda iff t k = 0 mod e, so o=e/g, g=gcd(e,k); preimage h~=(k/g)m-o nu, primitive since gcd(k/g,e/g)=1. Orbits of h on Z^2/Lambda all
have length o, number eps=g (L2). Since k=eb+(r+s-1), g=gcd(e,r+s-1).
(ii) Cap meridian. 03 (8) is derived from the degree -b normal frame of the closed disk Delta=Mbar minus its infinity disk (w_f=u^b w) and the relative surgery of Lemma B;
it never uses the fibre lift. So lambda=nu-b m holds for all o (the step "e | k" in 03 s.3 enters only (7)->(9)). Primitive (nu-coefficient 1).
(iii) Coordinates. nu=((k/g)m-h~)/o, so lambda=(k/e-b)m-h~/o=((r+s-1)/e) m-(1/o)h~. Intersection: det[(1,-b),(-o,k/g)]=k/g-bo=(k-be)/g=(r+s-1)/g=:c.
(iv) o=1: g=e, h~=(k/e)m-nu=h, lambda=a m-h with a=(r+s-1)/e integer: exactly 03 (9) = w9r1 (ii). Cone c=a. (Agrees with L2's c=|xk+ye|/eps at x=1,y=-b.)
(v) c>=1 always (r+s-1>=4), so the cap is never a fibre-slope filling; c=1 iff (r+s-1) | e (then o=e/(r+s-1), possibly >1).
Check (check_slope.py, check_slope.log): path A closed formulas; path B brute force (smallest multiple of -l in Lambda, its preimage, orbit count on Z^2/Lambda, integer
determinant). r<=8, s<=12 coprime, e<=24, |b|<=6: 12792 cases, 0 mismatches; 2080 cases o=1 all give lambda=a m-h as integer vectors; 10712 cases o>1 (845 with c=1).

## 3. The leaf condition at o>1 survives: first tuple (proof of (N))
L3 constrains only BASE data of leaves (w9r2 s.4 invariance); (S) adds the cap cone c=(r+s-1)/eps_j. A piece over V_1 is a leaf solid torus iff b_out=1,
b_in+N_core=d+1 (RH, g=0) and at most one cone >1 among core cones s_1/delta_k (delta_k | s_1, sum delta_k=d) and caps c_j (retained fills are regular).
Tuple (smallest (r,s); e minimal with o>1 for (2,3)): C_1 of type (r_1,s_1)=(2,3), core cone 3; missing M_j with e=3, k=3b+4, g=gcd(3,4)=1, o=3, eps=1, c=4.
Piece P~ over P_1=V_1\N(K_1) of degree 9: base degree d=3, fibre degree 3; inner tori: the missing torus (n=3, eps=1) and two retained tori (t=3=o, eps=1);
one core lift, delta=3 (core cone 3/3=1); one outer torus (n=9, d_1=3, o_1=3). RH: 2g=2-1-3-1+3=0. Filled base: disk with the single cone c=4: a solid torus LEAF.
Realisation (check_leaf.py, check_leaf.log): pi_1(P_1)=<q,c,h | h central, c^3=h^(-bp)> (bp in {1,2}, both tested); sheets Z/3 x Z/3, h:(i,f)->(i,f+1),
c:(i,f)->(i+1,f+tau_i), sum tau=-bp, q:(i,f)->(i,f+a_i). All 54 choices: relations hold, action transitive, o=3 on every torus, inner tori (3,3,1) x3, outer (9,3,3),
core one lift. a_i=0 gives the retained lattice <m,3l>; a_i=-1/k=2 (mod 3) gives the missing lattice <3m,l+km> for every b (section framing absorbed by the free a_i).
Retained t=3 is legitimate: the meridian fixes retained sheets and h cycles them, so t=o (MP s.1 "length one" is a CONSEQUENCE of o=1, not an input).
L4 across T (partner (2,3), Delta=5, n=9): partner (d_2,o_2) in {(1,9),(3,3)} satisfy d_1 | Delta o_2 and d_2 | Delta o_1.
Other small o>1 tuples: (3,5), e=2 (o=2, c=7); (2,5) or (3,4), e=4 (o=2, eps=2, c=3); (2,3), e=8 (o=2, c=1, cap regular).
Not constructed: the closure of this piece into a full cover of E with the P_2-side pieces and a closed S3, and (B) for the whole configuration.
So (N) is a LOCAL counter-model to option (2), not a counterexample candidate.

## 4. Where the plane, (B) and (F_red) enter
PLANE: S3=dW_X (row 4, chi(A2)=1) enters L1/L3; the chart (0) and the cap disk Delta_j come from the plane source (Mbar_j=P1 with one end, C/126). Neither sees o.
(B)/(F_red): row 8c in the irreducible case uses 1=mu chi(A2-C)+d chi(C-Sing C)+sum_p n_p with o | every term (MP s.1). It bounds e_j only through
sum_j e_j=mu-d<=mu-1 (w9r2 L2 and (F): mu-1=e+sum Delta_y). For D=C_1 u C_2 the identity has a term per component and o_i is per piece; this is the unsupplied step.
The local tuple of s.3 uses neither (B) nor (F); they can only enter through a global count.

## 5. Per-side Euler count (option (1)) on the tuple
3-dimensional (orbifold) form. For pieces P~ over V_1 with filled bases, sum_P~ o(P~) chi_orb(filled base P~) = mu chi_orb(filled V_1 base)-sum_j e_j(1-1/(r_1+s_1-1)),
since o d = n, retained o*1=t, cap o_j/c_j=o_j eps_j/(r+s-1)=e_j/(r+s-1). This is an identity for EVERY o: the orbifold count is blind to o_j (at the tuple, if P~ is the
whole preimage of V_1: 9/3-3*3/4=3/4=o*chi_orb=3*1/4, check_leaf.log). With eps- or unit weights the count is not determined by target data, so there is no identity
to violate. Hence option (1) can only work in the 4-dimensional form of the FIRST GAP (the Euler identity of the source A2 split along the solid tori bounded by T~_c).

## 6. Controls
C*xC: dW=S1xS2; lifted tori can be nonseparating (L1) and incompressible tori exist in no S3 argument (L3 fact (i) fails); the slope (S) is local and holds, but L3 is void.
Danielewski etale A2->Y_(l+1): target not A2, no plane link, no chart (0) at infinity: s.1 fails at its first line. RK G1: source not A2, row 4 fails, dW_X not S3.
Witness W (w8r3): f=2 and end-level; (0) requires f_j=1 (row 2d: Mbar_j=P1 with pole orders exactly r,s) and a closed disk Delta_j; W has neither, so lambda is not
defined there and W neither applies to nor refutes (S)/(N). C3: no 3-manifold at infinity. Briancon: no mate. Henon: D empty, vacuous.

## 7. Verdict
Proved: explicit slope lambda=nu-b m, c=(r+s-1)/gcd(e,r+s-1), o=e/gcd(e,r+s-1), reproducing lambda=a m-h at o=1 (two paths, exact). Refuted at L1-L4+chart level: the leaf
condition does not force o=1 (explicit degree-9 leaf, (2,3), e=3). Consequence: e_j | k_j (row 8c) needs the 4-dimensional per-side Euler identity (option (1) proper),
not the cap slope. Non-claims: no exclusion, no review, no graph change; R6 depth>=2 slope not claimed (non-coprime corner). JC2 remains OPEN.

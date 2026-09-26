# bn3: C42 (G=42, (84,126)) is empty: single-root lower face, auxiliary start 1/3, pole 2 against 6th powers

| Card | |
|---|---|
| Claim | On the exact original-plane common TD/T chart (row 8c (b2), E1 contract nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental; same contract as bn2 C45), the d=24 cell C42 (deg_u=(24,36), deg=(84,126), A0=(12,30), printed chain (16/3,10),(11/6,3), (m,n)=(3,2)) contains no Keller pair. With C45 (Opus IPWS) and G44 (Luna IPWS) this leaves only C48a-e at d=24. |
| Status | AUTHOR-PROOF (s.1-4), composing reviewed pieces (C45 s.3 argument verbatim at b=3a); NOT reviewed. Face, auxiliary and clause arithmetic: EXACT-COMPUTATION-SCOPED, two routes (`check_c42.py/.log`). Regression (s.5): AUTHOR-PROOF lemma + finite arithmetic (`regress.py/.log`). |
| Base | 21e466b8 (HEAD = origin/main at start). No git writes. |
| Cell | FA/08 row 8c (b2), exact common chart, d=24, g=12, G=42: cell C42 of bn1-chart-d24-cell-list-pole-return (census IPWS in bn2-review-d24-cell-list). |
| Mechanism | GGHV Thm 2.20 (8),(13) at t=0 force the lower face x^4(xy^3-alpha)^20 (fully determined, no free factor); GGV Thm 2.6 auxiliary is unique with st(F)=(1/3)(30,12), so q=3; Cor 7.4 at theta' gives 6th powers; E1 pole v_(1,-3)=2 is not divisible by 6. |
| Depends on | bn1 cell list + chain (AP+ECS, IPWS by bn2-review-d24-cell-list); d22-corner s.3 (u,f+lambda) adapter (IPWS); common-chart-lower-power-pole-low s.2 shear/monomial nu (Luna IPWS); bn2 C45 s.3 split-positivity step (Opus IPWS); GGHV 1708.07936v1 Thm 2.20 pp12-13 and Prop 3.2 p20 (read here); GGV 1401.1784v3 Rem 2.5, Thm 2.6 p8, Prop 7.3/Cor 7.4 p41 (read here). |
| Trust points | [ALG] printed complete chain for A0=(12,30) (sec.6 p28 table, length 2); E1 chart contract at d=24, imported at the filter/C45 scope. No upper face, slope-one theorem, beta4=0 or second chain step is used. |
| Control: C*xC pairs | Fail at s.1: not polynomial on A^2; no standard (2,3)-pair, no Thm 2.20 lower face. |
| Control: Danielewski A^2->Y_(l+1) (danielewski-general/review-luna) | Fail at s.1: no polynomial output pair (P,Q) on A^2, so no Def 4.3 pair and no E1 chart. |
| Control: fold cusp W=(z^3+wz,w) | Fails s.2: [P,Q]=3z^2+w not in K^x; Thm 2.6 and Cor 7.4 unavailable. |
| Control: Briancon, RK maps | Briancon: no mate, fails s.2 (Thm 2.6 needs [P,Q] in K^x). RK: rational on Omega, fails s.1. |
| Control: 3D (control-normalization.md) | Fails s.2: no two-variable Newton polygon, auxiliary or Cor 7.4; the argument is plane-specific. |
| Hostile controls | Multichart family (row8c-multichart-support-low): critical point, no mate, fails the [H,K] in K^x input of s.2-3. Bracket-x G44 pair: [p,q]=-x, fails the same input (and has no E1 pole). Toy H=Y^4(X^3Y-alpha)^20+X^2: eta face + omega value 2, W'=(2,0) not in 6Z^2, hence no mate: consistent, the mate is essential. |
| First gap | None found for C42 at this scope. Open: C48a-e (s.5 hints only), d>=26, chart admission. |

## 1. Orientation reconciled; the lower face (Thm 2.20, both orientations)

[ALG] sec.6 (p27) lists only cases satisfying (3.17) and says the others "can be obtained by swapping m with
n". Prop 3.2 (p20) shows (3.17)/(3.18) only record WHICH of P,Q has st=(k/l,0) at the final type-I corner.
The printed (3,2) therefore means: the table's first polynomial is our Q (deg 126, en10=3A0=(36,90));
our (P,Q) with deg (84,126) is the swapped standard (2,3)-pair with the same chain, since every A_i is
normalized (A_i=(1/m)st(P_i)=(1/n)st(Q_i)). Clause arithmetic in both orientations (`check_c42.log`):
* (6): A0=(1/2)en10(P)=(1/3)en10(Q)=(12,30).
* A1=(16/3,10) is non-integral, so (7) (II.a, A1=A0' in N x N0) fails and (8) applies: l1=lcm(rho0,1).
  2A1=st(P1) lies on the (rho0,sigma0)-line of en=2A0, so (rho0,sigma0) is orthogonal to A0-A1=(20/3,20):
  (rho0,sigma0)=(3,-1) in I, l1=3.
* (2.5) with m=2: (16/3,10)=(k0/2,0)+(m_lambda/2)(1/3,1), so m_lambda=20, k0=4, 2|20.
  With m=3 (printed orientation, applied to Q): m_lambda=30, k0=6, 3|30. Normalized start (2,0) in both.
* (13): l0=1<l1=3, so t=0: (A0,(3,-1)) is a type IIb regular corner of (P,Q) itself, A0' the last lower corner.
  bn1's objection "length 2, so (13) does not apply" is wrong: t depends on l1, not on the chain length.
Face: ell_(3,-1)(P)=x^4 p0(z), z=x^(1/3)y, en=(24,60), so deg p0<=60; P in L(1) gives p0(z)=q(z^3).
The root lambda has multiplicity 20 in p0; z->z^3 is unramified at lambda!=0, so s-alpha (alpha=lambda^3) has
multiplicity 20 in q while deg q<=20. Hence, with NO free factor (unlike C45's s1):

    ell_(3,-1)(P) = c x^4 (xy^3-alpha)^20,    ell_(3,-1)(Q) = c' x^6 (xy^3-alpha)^30,

(Q from ell(P)^3 ~ ell(Q)^2: bracket weight 12+18-2>0). Check: (13)'s v_(1,-1)(st)>0 allows st in
{(4,0),(5,3)}; (2.5) picks (4,0), consistent.

## 2. Swapped edge and the auxiliary start: q=3, F unique

Swap (X,Y)=(y,x)=(f+lambda,u). Face Y^4(X^3Y-alpha)^20, support (3k,4+k), k=0..20; eta=(-1,3) in V_>0,
v_eta(P)=12 (the "eta weight 12" of bn2 s.5: confirmed). Rem 1.8: st_eta=(1,-1)-max endpoint, st(P)=(60,24),
st(Q)=(90,36), common normalized start (A,B)=(30,12), B<A, in Z x N.
Thm 2.6: F in L(1)=C[X^+-1,Y] is eta-homogeneous of weight 2, so F=X^-2 phi(t), t=X^3Y, phi polynomial.
Since ell=cG^4 with G=Y(t-alpha)^5, [F,ell]=ell iff [F,G]=G/4. In coordinates (X,t) the bracket gains the
factor X^3 and the equation becomes, with g=t(t-alpha)^5,

    3 phi' g - 2 phi g' = g/4.

Top degree: a(3N-12)=0 unless N<=1, so deg phi=4 or <=1. The t^0 term gives phi(0)=0, and phi=at is the
monomial F=aXY, excluded by Rem 2.5 (P not monomial, rho+sigma=2). Integrating (substitution s=t/(t-alpha))
gives the unique solution

    phi = -(1/(4 alpha^3)) t (t-alpha) ((9/14)t^2 - (3/2)alpha t + alpha^2),   F = XY(...), polynomial,

support (1,1),(4,2),(7,3),(10,4). F is unique (difference of two solutions commutes with G^4, has weight 2,
and G is not a power; weight(G^j)=3j!=2). Hence st(F)=(10,4)=(1/3)(30,12): p=1, q=3, qm=6.
The "naive start ratio 1/3" of bn2 s.5 is therefore the actual one.
Two routes (`check_c42.log`): (A) own Fraction-dict Laurent bracket, generic ansatz j=0..12 (X^-2 allowed),
own Gaussian elimination, three random rational alpha: rank 13/13, consistent, f_0=0, support j=1..4,
st(F)=(10,4). (B) sympy with symbolic alpha: closed form satisfies [F,ell]=ell and the ODE identically;
evaluated at alpha=12 it also satisfies the equation in route A's arithmetic (coefficients -1/10752, 5/1344,
-5/96, 1/4), so the unique A-solution equals B.

## 3. Theorem: C42 is empty (C45 s.3 rerun at eta weight 12)

Shear exactly as in the reviewed filter s.2 / C45 s.3: Z=Y-c1X^-1-c2X^-2, c1=-beta4, c2=-(beta3+lambda beta4).
Then nu(X)=-1, nu(Z)=3 with transcendental residue (cell-independent; C45 review oracle (B) covers general
beta4, lambda), nu is monomial on L(1) in (X,Z), H(X,Z)=P, K=Q as functions, [H,K]=[P,Q] in K^x. The
correction weights 1, 2 (=a, 2a) are below v_eta(Z)=3 (=b), so eta initial forms are unchanged (s.1-2 apply
to (H,K), and the unique F of s.2 is THE Thm 2.6 auxiliary of (H,K)). Degrees: v11 unchanged (84,126); the
Z^24 row of H is X^60Z^24 (X>=60 by the eta face, X<=60 by degree 84), so Z-degrees (24,36). Cor 7.4
hypotheses at eta with m=2,n=3,l=1: eta in Dir(H) (face not a monomial), v_eta=12>0; (1/2)st(H)=(1/3)st(K)
=(30,12) in Z x N; 12<30; st(F)=(1/3)(30,12).
Pole: omega=(1,-3)=-eta, v_omega(H)=-nu(P)=2 (monomial nu). W' := omega-maximal vertex with largest
Z-exponent, omega(W')=2. Every eta-face point has omega-value -12 (`check_c42.log`), so W' is off the face and
rotating counterclockwise from omega there is a first genuine edge theta' with omega<theta'<eta, W' an
endpoint. Split positivity (C45 s.3, reviewed): on [(0,1),eta] directions x eta+y(0,1), x,y>=0, have value
>= 12x+24y>0 at (60,24); on [theta',(0,1)] directions a omega+b(0,1), value at W'=(i,j) is 2a+bj>=2a>0, or 24
when a=0. So v>0 on [theta',eta], theta' in Dir(H) and I1=[(0,-1),eta], rho~<=theta'<eta, and Cor 7.4 gives
ell_theta'(H)=R^6, R in L(1). Vertices of Newt(R^6)=6Newt(R) lie in 6Z^2, so 6 | omega(W')=2 (3|2 already
fails). Contradiction. QED. (Q: 9 | 3 likewise, unused.)

## 4. What the cell used and did not use

Used: printed chain entries A0, A1 only (the second step (11/6,3), l2=6, never enters); clause (7)/(8)/(13);
Thm 2.6 existence; Cor 7.4; E1 pole 2. Not used: upper face (bn1's w-top tie j=20,21 is irrelevant), slope-one
transfer (precondition 2G=4d fails at C42 anyway), beta4=0, reciprocal polynomiality, any face-root equation.

## 5. Regression: reusable lemma (the form requested; the d-uniform length>=2 lemma is the connector's)

Lemma SLE (swapped lower edge + pole 2). Let H,K in C[X^+-1,Z] with [H,K] in K^x, v11 and v01 ratios 2:3,
nu monomial with v_(1,-3)(H)=2. Let eta=(-a,b), a>=1, 2a<b, be a genuine edge of H with v_eta(H)>0,
(1/2)st_eta(H)=(1/3)st_eta(K)=(A,B) in Z x N, B<A, and let the actual Thm 2.6 auxiliary satisfy
st(F)=(p/q)(A,B), p/q reduced, q>1. If no eta-face point has (1,-3)-value 2, there is no such pair.
Proof: s.3 verbatim (2a<b keeps the shear below eta; the split cones have openings 161.6deg and <90deg for
any eta in the open second quadrant; qm>=4>2). Alignment on the weight-(b-a) line of F gives
p/q=(b-a)/(bB-aA) whenever F exists and is not the (1,1) monomial.
Remark: at A=3g, B=g (filter hypothesis (A)), q=1 iff g(b-3a) | (b-a), which is exactly the reviewed filter's
condition (B); so Lemma SLE contains the filter's b>3a case and C45's b=3a case.
Regression (`regress.log`, inputs = printed [ALG] chains, t-th corner via (13)):

| cell | eta | w_eta | (A,B) | p/q | qm | verdict | reviewed status |
|---|---|---|---|---|---|---|---|
| C42 d24 | (-1,3) | 12 | (30,12) | 1/3 | 6 | empty | this packet |
| C45 d24 | (-1,3) | 6 | (33,12) | 2/3 | 6 | empty | excluded, Opus IPWS: agrees |
| G44 d22 | (-1,4) | 22 | (33,11) | 3/11 | 22 | empty | excluded, Luna IPWS: agrees (filter t=3, 11 not dividing 3) |
| G28 d14 (F9) | (-2,7) | 14 | (21,7) | 5/7 | 14 | empty | reviewed d<=22 table; no conflict |
| G32 d16 (F22) | (-1,4) | 16 | (24,8) | 3/8 | 16 | empty | no conflict |
| G33 d18 (F17) | (-1,3) | 6 | (24,9) | 2/3 | 6 | empty | no conflict |
| G36 d18, t=1 | (-1,3) | 6 | (24,9) | 2/3 | 6 | empty | no conflict |

No reviewed result asserts any of these cells nonempty, and the (1,-3)=2 line meets each face line only at
Z-exponent > 2B (for (A): 2g+2a/(b-3a)). Hostile controls are NOT excluded: the multichart family and the
quadratic-field bracket-x pair violate [H,K] in K^x (critical point; [p,q]=-x), which is the first hypothesis
of Thm 2.6/Cor 7.4; the toy of the card shows edge + pole 2 without a mate is consistent.
HINT, not claimed (another packet owns C48): the same arithmetic at the t-corner gives q=3 for C48a,b,e and
q=4 (filter case (A), eta=(-1,4)) for C48c,d; the t-clauses ((7) vs (8) at integral A1) are unverified here.

## 6. Files and non-claims

`check_c42.py/.log` (clause arithmetic both orientations; routes A and B; A-vs-B coefficients), `regress.py/.log`.
All runs timeout 120, local. Written only in this directory. Non-claims: no C48 exclusion, no d>=26 statement,
no chart admission, not JC2. Consumer: with C48a-e closed the exact chart floor becomes even d>=26.
Review ask: a fresh reviewer reconstructs s.1 (t=0 via l1=3), s.2 (uniqueness and deg phi=4), and the reuse of
the C45 s.3 shear/positivity at w_eta=12.

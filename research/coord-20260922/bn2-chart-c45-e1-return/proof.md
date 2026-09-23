# bn2: C45 (G=45, (90,135)) is empty: the actual E1 pole 2 against the lower-edge power 6

| Card | |
|---|---|
| Claim | On the exact original-plane common TD/T chart (row 8c (b2), contract of C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL and of the Luna-IPWS lower-edge filter), the d=24 cell C45 (deg_u=(24,36), deg=(90,135), A0=(12,33), chain -> (11/3,8)) contains no Keller pair. Side results: the bn1 face ell_(3,-1)(P)=cU^2(UV^3-a)^22 is FALSE (Thm 2.20 clause (8) forces multiplicity 16), and the top form is the monomial u^24 f^66 (alpha=0). |
| Status | AUTHOR-PROOF (s.1-3), composing reviewed pieces; not reviewed. Auxiliary-locus computation (s.4, not used by the exclusion): EXACT-COMPUTATION-SCOPED, two engines agree. |
| Base | 94a2552d (read at HEAD 7a64bc9b, which changes only a rule file). No git writes. |
| Cell | FA/08 row 8c (b2), exact common chart, d=24, g=12, G=45: cell C45 of bn1-chart-d24-cell-list-pole-return. |
| Mechanism | GGHV Thm 2.20 (8),(13) fix the lower (3,-1) edge; GGV Thm 2.6 auxiliary has start ratio 2/3, so Cor 7.4 gives 6th powers; after the reviewed E1-centre shear the actual pole is v_(1,-3)=2, not divisible by 6. This is the lower-edge filter mechanism at its boundary b=3a, with a new positivity split. |
| Depends on | bn1 cell list (AP+ECS, review running); d22-corner s.3 adapter (u,f+lambda) (IPWS); common-chart-lower-power-pole-low s.2 shear/valuation (Luna IPWS); power-pole-filter.md s.1-2; GGHV 1708.07936v1 Thm 2.20 pp12-14; GGV 1401.1784v3 Def 1.5, Not 1.6, Rem 1.8, Def 4.3, Thm 2.6, Prop 7.3/Cor 7.4 (read here). |
| Trust points | [ALG] printed complete chain for A0=(12,33) (bn1); E1 chart contract at d=24 (as in the filter: nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental). No slope-one theorem, beta4=0, upper root or reciprocal polynomiality is used. |
| Control: C*xC pairs | Fail at s.1: not polynomial on A^2, so no standard (2,3)-pair and no Thm 2.20 lower edge. |
| Control: Danielewski A^2->Y_(l+1) (review-luna/review.md) | Fail at s.1: no polynomial output pair (P,Q) on A^2, hence no Def 4.3 pair and no E1 chart. |
| Control: fold cusp W=(z^3+wz,w) | Fails s.2: [P,Q]=3z^2+w is not in K^x, so Thm 2.6 and Cor 7.4 do not apply. |
| Control: Briancon, RK maps | Briancon: no mate Q, fails s.2 (Thm 2.6 needs [P,Q] in K^x). RK: rational on Omega, fails s.1. |
| Control: 3D (control-normalization.md) | Fails s.2: no two-variable Newton polygon, no Cor 7.4; the argument is plane-specific. |
| Hostile controls (pole-return line) | Multichart family P_N=S^2-y+y^N: has actual E pole 2 but a critical point, so no mate; fails at the Cor 7.4 input of s.3 (6Z^2 lattice unavailable). Bracket-x pair: [P,Q]=-kappa x, fails the same input; it also has no E1 pole. Toy H=Y^2q(X^3Y)+X^2 has the eta edge and v_(1,-3)=2 with winning vertex (2,0) not in 6Z^2: no mate. |
| First gap | None found for C45 at this scope. Open: C42 and C48a-e (connector's uniform lemma; see s.5). |

## 1. The lower edge (Thm 2.20 clause check, redone)

By d22-corner s.3 (valid for every even d): in (x,y)=(u,f) the pair is a (2,3)-pair in the sense of GGV Def 4.3
([P,Q] in K^x; v11 and v10 ratios 90:135=24:36=2:3; en_10(P)=(24,66), v_(1,-1)=-42<0), and Prop 5.20 gives a
translation y->f+lambda making it standard. Write (U,V)=(x,y)=(u,f+lambda). Apply Thm 2.20 with the printed
complete chain ((A0,A0'),A1), A0=(12,33), A1=(11/3,8), so j=0, l0=1.
* (6): A0=(1/2)en_10(P) and (A0,(rho0,sigma0)) is type II; en_(rho0,sigma0)(P)=2A0.
* (7) (type II.a) would give l1=1 and A1=A0' in N x N0 (proof text, [1] Rem 5.8): impossible, 11/3 is not integral.
* (8) (type II.b): l1=lcm(rho0,1); en is kept and 2A1=st(P1) lies on the same face, so (rho0,sigma0) is orthogonal to
  A0-A1=(25/3,25) and lies in I=](1,-1),(1,0)]: (rho0,sigma0)=(3,-1), l1=3. With ell_(3,-1)(P)=x^(k0)p0(z), z=x^(1/3)y,
  (2.5) reads (11/3,8)=(k0/2,0)+(m_lambda/2)(1/3,1), so m_lambda=16 and k0=2.
* (13): l1=3, so t=0; A0' is the last lower corner, (A0,(3,-1)) is type IIb, and v_(1,-1)(st(P))>0 (proof, p13).
Monomials of the face are x^(2+b/3)y^b with 3|b (P in L(1)), 0<=b<=66; v_(1,-1)>0 forces b_min<3, so st(P)=(2,0),
A0'=(1,0), p0(0)!=0. Thus ell_(3,-1)(P)=x^2 q(t), t=xy^3, deg q=22, q(0)!=0, and q has a root alpha=lambda^3!=0
of multiplicity EXACTLY 16 (z->z^3 is unramified at lambda!=0). Weight 6+9-2>0 kills the leading bracket, so
by Prop 2.1(2b) ell(P) is an even power up to scalar and every nonzero root of q has even multiplicity:

    ell_(3,-1)(P) = c U^2 (UV^3-alpha)^16 s1(UV^3)^2,  deg s1=3, s1(0)s1(alpha)!=0,
    ell_(3,-1)(Q) = c' U^3 (UV^3-alpha)^24 s1(UV^3)^3.

The bn1 face (UV^3-alpha)^22 would need m_lambda=22 and gives A1=(14/3,11), not the printed (11/3,8)
(`check_c45.log` (i)). So bn1 s.4 "s.1 transfers numerically" is false as stated; A0'=(1,0) is right.

## 2. The auxiliary start: q=3 for every admissible s1

Swap to (X,Y)=(V,U). The face becomes Y^2 q(X^3Y) with endpoints (0,2),(66,24); eta=(-1,3) is in V_>0
(sum 2), v_eta(P)=6>0. By Rem 1.8, st_eta = the (1,-1)-maximal endpoint: st(P)=(66,24), st(Q)=(99,36),
common normalized start (33,12), 12<33. By Thm 2.6(1) the auxiliary F lies in L(1)=C[X^+-1,Y], is
eta-homogeneous of weight 2 and solves [F,ell]=ell. Weight-2 monomials are X^(3j-2)Y^j, j>=0, so
F=cX^-2+XY h(X^3Y), h polynomial. The t^-1 term of the equation is -4c q(0), so c=0. On XY t^k the top
bracket coefficient is (6k-42) q22 (`check_c45.log` (ii)); k=0 alone is impossible (Rem 2.5: F=lambda XY
forces a monomial face). Hence deg h=7, st(F)=(22,8)=(2/3)(33,12): p=2, q=3, qm=6. This holds for EVERY
s1 and needs no knowledge of which s1 occur.

## 3. Theorem: C45 is empty

Put Z=Y-c1X^-1-c2X^-2, c1=-beta4, c2=-(beta3+lambda beta4), exactly as in the reviewed filter s.2. Then
nu(X)=-1, nu(Z)=3, res(X^3Z)=res L-beta2-2lambda beta3-lambda^2 beta4 is transcendental (for beta4=0,
`check_c45.log` (iii) re-derives it), and H(X,Z)=Pbar(X,Z+c1X^-1+c2X^-2), K likewise, lie in L(1), are
equal to P,Q as functions, and have [H,K]=[P,Q]. The correction weights 1,2 are below the eta weight 3 of Z,
so eta initial forms are unchanged. Ordinary degree <1 keeps ordinary and Z-degrees (90,135),(24,36) and the
row Z^24 (only X^66Z^24: X>=66 by the eta face, X<=66 by degree). So (H,K) meets every Cor 7.4 hypothesis
at eta with m=2, n=3, l=1, and any Thm 2.6 auxiliary of (H,K) solves the same face equation, so s.2 gives qm=6.

Pole. Since nu is monomial on L(1) in (X,Z) (filter s.2 / power-pole s.2), omega=(1,-3) gives v_omega(H)=-nu(P)=2.

Winning vertex. Let W' be the vertex that maximizes directions just counterclockwise of omega; omega(W')=2.
Every point of the eta face has -i+3j=6, i.e. omega-value -6, so W' is not eta-maximal. Rotating
counterclockwise (the GGV order on I1=[(0,-1),eta], Def 1.5), W' stays maximal up to a first genuine edge
theta' with omega<theta'<eta, and W' is an endpoint of that edge. Note omega=-eta, so the filter's cone
argument (eta and omega) is unavailable here. Positivity is split instead:
* on [(0,1),eta] every direction is a nonnegative combination of (0,1) and eta, positive at (66,24) (values 24, 6);
* on [theta',(0,1)] every direction is a(1,-3)+b(0,1), a,b>=0, contained in the 161.6-degree cone; its value at W'
  is at least 2a>0 when a>0, and v_(0,1)(H)=24 when a=0.
So v>0 on [theta',eta] and theta' is in Dir(H) and I1, hence rho~<=theta'<eta and Cor 7.4 gives
ell_theta'(H)=R^6 with R in L(1)=C[X^+-1,Z]. Newt(R^6)=6 Newt(R), so its vertices, W' among them, lie in 6Z^2,
and 6 | omega(W')=2. Contradiction. QED (Q gives 9 | 3 in the same way; it is not needed.)

Upper face (the requested checkpoint, now moot). Before the shear, [(1,1),eta] is positive at (66,24). If the
top form were not a monomial, (1,1) would be an edge and the top form a 6th power; its lowest u-exponent would be
24-6k. In the E1 chart the u^k coefficient of sum b_j L^j has degree <=2+4k+2(24-k)=50+2k, so the top form
has u-exponent >=20 and k=0. Hence alpha=0 and P_top=c u^24 f^66, Q_top=c' u^36 f^99 (bn1 Remark (i) is true).
Remark (ii)'s residue step and the single-root upper face are not needed: the shear uses beta3, beta4 directly.

## 4. Side computation: which lower faces pass the auxiliary test (not used in s.3)

Normalize alpha=1, s1=t^3+at^2+bt+c. The polynomial auxiliary exists iff (a,b,c) lies in a zero-dimensional
scheme of length 41 (saturated by c(1+a+b+c)). Its c-eliminant factors as (729c+1)*(deg 20)*(deg 20). The only
rational point is s1=(t-1/9)^3, i.e. q=(t-1)^16(t-1/9)^6. Engine A (`aux45.py`: triangular solve and 2x2
minors, oracle = bn1's h for s1=(t-1)^3, reproduced; `aux45_gen.py` then Singular `aux45_solve.sing`, log
`aux45_singular.log`, ideal in `aux45_surface.txt`). Engine B (`aux45_fp.py 37`): the full 12x8 system is
Gaussian-eliminated over F_37 for all 37^3 triples. Its solvable set equals V(J) mod 37 (7 points), and the
rational point passes (`aux45_fp.log`). So the auxiliary alone does not exclude C45; the pole argument does.
(A first Singular run used sat(...)[1], i.e. one generator, and wrongly showed a surface. Engine B caught
this; the corrected run is the one logged.)

## 5. Extension notes (not attempted: the uniform length>=2 lemma is the connector team's)

* The argument needs only: a genuine swapped lower edge eta=(-a,b) with a,2a<b, the Cor 7.4 start conditions,
  q>1 for the actual auxiliary, and W' off the eta face. Then qm | 2 fails for every q>1 (m=2). For b>3a this is
  the reviewed filter. For b=3a it is s.3 here, with the split positivity argument.
* C42 (A0=(12,30), A1=(16/3,10)): A1 is non-integral, so A0 is type IIb and l1=3, t=0, and clause (13) DOES
  apply despite chain length 2. bn1's stated C42 obstruction (length 2) is therefore suspect. (8) gives
  m_lambda=20, k0=4, st=(4,0), a single-root face x^4(t-alpha)^20. The printed (m,n)=(3,2) orientation must be
  reconciled with deg ratio 2:3 before reusing s.2-3; the eta weight would be 12 and a naive auxiliary start
  ratio 1/3. Unverified; for the connector.
* C48a/C48e start with a (1,0) transition (integral A1), and C48b-d with (4,-1). Their t and last lower corner
  must be recomputed from (7)/(8); not done.

## 6. Files and non-claims

`check_c45.py/.log` (clause arithmetic, auxiliary degree and c=0, E1 shear residue), `aux45*.py`, `aux45_solve.sing`,
logs as above; all runs under timeout 120 locally. Written only in this directory.
Non-claims: no exclusion of C42/C48; no arbitrary row-8c chart admission; no d>=26 statement (needs the table
beyond degree 150); not JC2. Consumer: with C42 and C48a-e also closed, the exact chart floor becomes even d>=26.

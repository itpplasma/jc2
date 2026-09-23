# bn3: C48a-e are empty: the last lower corner forces q>1 against the actual E1 pole 2

| Card | |
|---|---|
| Claim | On the exact original-plane common TD/T chart (row 8c (b2); contract of C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL, of the Luna-IPWS lower-edge filter and of the Opus-IPWS C45 packet), none of the d=24 cells C48a-e (G=48, deg=(96,144), deg_u=(24,36), A0=(12,36)) contains a Keller pair. |
| Status | AUTHOR-PROOF (s.1-3), composing reviewed pieces; not reviewed. Clause and auxiliary arithmetic EXACT-COMPUTATION-SCOPED, two routes agree (s.4). |
| Base | 21e466b8 (origin/main as assigned). No git writes. |
| Cell | FA/08 row 8c (b2), exact common chart, d=24, g=12, G=48: cells C48a-e of bn1-chart-d24-cell-list-pole-return (IPWS cell list). |
| Mechanism | Mechanism (i) only. GGHV Thm 2.20 (7),(8),(13) give t and the last lower corner. C48c,d: first corner is IIb, face cY^6(X^4Y-a)^18, eta=(-1,4), start (72,24)=(6g,2g), so the reviewed filter excludes them (t=3, g=12 does not divide 3). C48a,b,e: a IIa step first, then a IIb (3,-1) corner, eta=(-1,3). The auxiliary gives q=3, so the C45 split positivity gives 6 dividing 2. |
| Depends on | bn1 cell list (+ bn2-review-d24-cell-list IPWS); d22-corner s.3 adapter (u,f+lambda) (IPWS); common-chart-lower-power-pole-low (Luna IPWS: s.1 auxiliary, s.2 shear); bn2-chart-c45-e1-return s.2-3 (Opus IPWS); GGHV 1708.07936v1 Thm 2.20 pp12-14 and GGV 1401.1784v3 Thm 2.6, Prop 7.3, Cor 7.4 p41 (both read here). |
| Trust points | Completeness of the printed [ALG] chains for A0=(12,36) (G0=48 is inside the degree-150 scope). The E1 chart contract at d=24 (nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental), imported at the filter/C45 scope. Mechanisms (ii) and (iii) were not needed and were not run. |
| Control: C*xC pairs | Fail at s.1: not polynomial on A^2, so no standard (2,3)-pair and no Thm 2.20 chain. |
| Control: Danielewski A^2->Y_(l+1) (review-luna/review.md) | Fail at s.1: no polynomial output pair on A^2, so no Def 4.3 pair and no E1 chart. |
| Control: fold cusp W=(z^3+wz,w) | Fails at s.2: [P,Q]=3z^2+w is not in K^x, so Thm 2.6 and Cor 7.4 do not apply. |
| Control: Briancon, RK maps | Briancon has no mate Q, so it fails at s.2 (Thm 2.6). RK maps are rational on Omega and fail at s.1. |
| Control: 3D (control-normalization.md) | Fails at s.1-2: no two-variable Newton polygon, no Thm 2.20 chain, no Cor 7.4. |
| Hostile (pole line) | Multichart P_N=S^2-y+y^N and the toy H=Y^2q(X^3Y)+X^2 have pole 2 but no mate. They fail at the Cor 7.4 input of s.3. The bracket-x pair has [P,Q]=-kappa x and fails at the same input. |
| First gap | None found at this scope. Remaining open d=24 cell: C42. Its first IIb corner equals C48e's (s.5), but it is not claimed here. |

## 1. Lower corners from Thm 2.20 (coordinates (x,y)=(u,f+lambda), standard (2,3)-pair)

Under the d22-corner s.3 adapter, (P,Q) is a standard (2,3)-pair in (u,f+lambda) with en_10(P)=2A0=(24,72).
v_(1,-1)=-48<0 there. Clause facts used: (5)-(8) at each step, and (13) (types IIa before t, IIb at t;
(P_i,Q_i)=(P,Q) for i<=t; A_t' is the last lower corner; v_(1,-1)(st_(rho_t,sigma_t)P)>0; (rho_t,sigma_t)!=(1,0) for a standard pair).
A IIa step (7) needs A_(i+1)=A_i' in N x N0. A IIb step (8) at l_i=1 needs (2.5):
A_(i+1)=(k_i/2,0)+(m_lambda/2)(-sigma_i/rho_i,1), where 2|m_lambda, and m_lambda is a root multiplicity of p_i(z), z=x^(1/rho)y.

Since P is in L(1), the (rho,-1)-face through en=(e1,e2) consists of x^(k+j/rho)y^j with rho|j. So p(z)=r(z^rho) and
deg r=e2/rho. The rho conjugates zeta*lambda (lambda!=0) share the multiplicity, which gives **m_lambda<=e2/rho**.

| cell | step 0 | step 1 | t | IIb data (k,m_lambda) | last lower corner | P-face ell (x,y) |
|---|---|---|---|---|---|---|
| C48a | (1,0), A1=(12,33): IIa (IIb barred at (1,0)) | (3,-1), A2=(11/3,8) not integral: IIb | 1 | (2,16) | A1'=(1,0), st=(2,0) | c x^2 q(xy^3), deg q=22 |
| C48b | (4,-1), A1=(9,24): IIb would need m_lambda=48>72/4=18, so IIa | (3,-1), A2=(11/3,8): IIb | 1 | (2,16) | A1'=(1,0), st=(2,0) | c x^2 (xy^3-a)^16 |
| C48c | (4,-1), A1=(21/4,9) not integral: IIb | - | 0 | (6,18)=18=72/4 | A0'=(3,0), st=(6,0) | c x^6 (xy^4-a)^18 |
| C48d | same first step as C48c | - | 0 | (6,18) | A0'=(3,0), st=(6,0) | c x^6 (xy^4-a)^18 |
| C48e | (1,0), A1=(12,30): IIa | (3,-1), A2=(16/3,10): IIb | 1 | see below | A1'=(2,0) (P-side st=(4,0)) | c x^4 (xy^3-a)^20 |

The st column: v_(1,-1)>0 on the face line leaves j<rho*k/(rho-1): j=0 for C48a,b, j in {0,4} for C48c,d, and j in {0,3}
for C48e (P-side, k=4). Then (1/m)st in N x N0 forces j=0, because (7,4)/2 and (5,3)/2 are not integral. For C48c,d the multiplicity 18 equals
deg r, so r is the single root power (w-a)^18. For C48b the same holds with 16=deg r=48/3.
C48e is printed only with (m,n)=(3,2). Apply Thm 2.20 to the standard (3,2)-pair (Q,P) (with [Q,P]=-[P,Q] in K^x):
(1,0) is IIa with st_10(Q)=(36,90). At (3,-1), (2.5) with m=3 gives k=6 and m_lambda=30=90/3, so
ell(Q)=c'x^6(xy^3-a)^30. The weight sum 12+18=30 differs from rho+sigma=2, so Prop 2.1(2b) makes ell(P) and ell(Q) powers of one R
in ratio 2:3, and ell(P)=c x^4(xy^3-a)^20. Read as a (2,3)-chain with m=2, the same step also gives
(k,m_lambda)=(4,20) and the same P-face. The conclusion does not depend on the orientation.
The later chain entries (A2 of C48c,d, A3 of C48e) are not used.

## 2. Swap, auxiliary start q (GGV Thm 2.6(1), Rem 1.8, Rem 2.5)

Put (X,Y)=(f+lambda,u). The P-face becomes ell_eta(P)=cY^s q(X^rho Y) with eta=(-1,rho), deg q=N, q(0)!=0.
Its start is the (1,-1)-maximal endpoint S=(rho N, N+s); the normalized start is S/2. Thm 2.6(1) gives a
POLYNOMIAL-in-L(1) eta-homogeneous F of weight rho-1, [F,ell]=ell. Its monomials are c X^(1-rho) and XY h(X^rho Y).
The t^-1 coefficient kills c, because q(0)!=0. The top coefficient of [X^(1+rho K)Y^(1+K), X^(rho N)Y^(N+s)] is
(1+rho K)(N+s)-(1+K)rho N, so K=(rho N-N-s)/(rho s) or K=0. K=0 (F=XY) is barred by Rem 2.5, since the face is not a monomial.

| cell | rho,s,N | S | v_eta(P) | K | st(F) | p/q | qm |
|---|---|---|---|---|---|---|---|
| C48a | 3,2,22 | (66,24) | 6 | 7 | (22,8) | 2/3 | 6 |
| C48b | 3,2,16 | (48,18) | 6 | 5 | (16,6) | 2/3 | 6 |
| C48c,d | 4,6,18 | (72,24) | 24 | 2 | (9,3) | 1/4 | 8 |
| C48e | 3,4,20 | (60,24) | 12 | 3 | (10,4) | 1/3 | 6 |

The C48a face is exactly the C45 face (the same endpoints and degree). The C45 review already notes that only the endpoints feed s.2-3.

## 3. Theorem: C48a-e are empty

**C48c, C48d.** The edge eta=(-1,4) is genuine, and b=4>3a=3. Its start is st_eta(P)=(72,24)=(6g,2g). Prop 2.1(2b) at weight
24+36!=3 gives st_eta(Q)=(108,36)=(9g,3g). This is hypothesis (A) of common-chart-lower-power-pole-low on the same original
outputs, source frame, E1 contract, d=2g=24 and degree ratio 2:3. Its conclusion (B) needs t=(b-a)/(b-3a)=3 to be divisible by g=12,
which fails. The filter's "eta=(-1,4) excluded for g>=4" is exactly this case, and s.2 reproduces its q=g/gcd(g,t)=4.

**C48a, C48b, C48e (b=3a).** Repeat bn2-chart-c45-e1-return s.3 verbatim with the table's data. Take the shear
Z=Y-c1X^-1-c2X^-2 with c1=-beta4 and c2=-(beta3+lambda beta4) (filter s.2). The correction weights 1,2 are below v_eta(Y)=3.
So ell_eta, ell_(1,1), the Z-degrees (24,36), the ordinary degrees (96,144), [H,K]=[P,Q] and the actual F are all unchanged.
The Cor 7.4 hypotheses at eta hold for (H,K) with l=1, m=2, n=3. First, eta is in V>=0 and in Dir(H), and v_eta>0 (table).
Second, (1/2)st(H)=(1/3)st(K)=S/2 is in Z x N (Prop 2.1(2b)). Third, b<a/l (12<33, 9<24, 12<30). Finally, st(F)=(p/q)S/2 with q=3.
Since nu is monomial on L(1) in (X,Z), v_omega(H)=-nu(P)=2 for omega=(1,-3)=-eta. Every eta-face point has
omega-value -v_eta(H) (-6, -6 or -12), and this differs from 2. So some Dir(H) direction lies strictly inside (omega,eta); let theta' be the first
one. Let W' be the omega-maximal point with the largest Z-exponent; it is an endpoint of the theta' face. Positivity
on [theta',eta] splits in two:
* On [(0,1),eta] every direction is alpha*eta+beta*(0,1) with alpha,beta>=0. Its value at S is v_eta(H)alpha+S_2 beta>0,
  since S_2 is 24, 18 or 24.
* On [theta',(0,1)] every direction is a*omega+b*(0,1) with a,b>=0 (the cone spans 161.6 degrees). Its value at W' is >=2a,
  because the Z-exponent is >=0; for a=0 the value is deg_Z H=24.
So rho~<=theta'<eta in Prop 7.3, and Cor 7.4 gives ell_theta'(H)=R^6 with R in L(1). Then W' lies in 6Z^2,
so 6 divides omega(W')=2. This is a contradiction. The extra edges that C48a,b,e have between eta and (0,1), or at (0,1), lie inside the positive
interval and receive the same 6th-power conclusion. The argument never assumes they are absent. QED.

Upper faces, beta4, slope-one theorems, reciprocal polynomiality and the G44 upper root are not used. Mechanism (ii)
(G44 E1 pole return) and mechanism (iii) (the G3 slope-one transfer and the d=24 coefficient contract) are therefore not needed, and
they were not run. Consequently the (80,120) control of (iii) is not engaged.

## 4. Computation (all under timeout 120; logs in this directory)

Route A, `routeA_clauses.py` -> `routeA.log`: closed forms with Fractions. For each step it records the direction and the IIa/IIb decision,
including the conjugate-orbit bound. It then gives (k,m_lambda), st, the last lower corner, the P-face in (X,Y), K and st(F), q, and
the pole or filter verdict. All five cells print EXCLUDED.
Route B, `routeB_brute.py` -> `routeB.log`, independent of route A's formulas. (1) It brute-forces all directions with
|entries|<=20 orthogonal to A-B, all (k,m_lambda) with k<=200 and m_lambda<=300 satisfying (2.5), and all face lattice points and st
candidates. It reproduces every row of the s.1 table, including C48b's inadmissible IIb (6,48). (2) It solves [F,ell]=ell exactly
over the FULL Laurent ansatz of eta-weight rho-1 (c0 X^(1-rho) included, j<=14) with sympy.diff for alpha=1. The results:
C48b st(F)=(16,6); C48c,d (9,3); C48e (10,4); C48a-face (C45's rational point) (22,8). In every case c0=0, there is no free parameter,
and a solution exists, so the auxiliary itself is consistent and the pole is what excludes. (2b) For three random degree-22 q, the
top-coefficient scan over K in 0..40 returns only K=7.
The two routes agree in every cell.

## 5. Consumer, extension note, non-claims

Consumer: with C45 (Opus IPWS), G44 (Luna IPWS) and this packet, C42 is the only open d=24 cell of the exact common
chart. Extension (hint only, not claimed): C42 has A0=(12,30) and a first step (3,-1) to (16/3,10), which is IIb at t=0.
Clause (8) gives the same data as C48e's step 1: m=3 on Q gives (6,30), and m=2 on P gives (4,20). The same face x^4(xy^3-a)^20, S=(60,24),
q=3 and pole 2 then apply, with deg=(84,126) in place of (96,144). This would give the chart floor even d>=26, subject to its own
review and to the unchanged E1 contract at d=24. Non-claims: no C42 exclusion; no d>=26 cells (they need [ALG] beyond degree 150);
no arbitrary row-8c admission; not JC2.

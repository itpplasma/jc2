# Fresh independent review: bn3 C48a-e (G=48, (96,144), A0=(12,36)) are empty

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE for s.1-3 (all five cells C48a-e excluded). s.4 computations re-run and cross-checked by my own oracle. s.5 (C42 hint) is not reviewed. |
| Scope | Exact original-plane common TD/T chart, d=24, g=12: (P,Q) is a standard (2,3)-pair in (u,f+lambda) (d22-corner s.3), and A0=(12,36) carries one of the five GGHV p.28 chains. E1 contract: nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental. |
| Frozen input | Base 21e466b8; HEAD at review 1b498de2 (no dependency dir changed). The packet is untracked. sha256 prefixes: proof.md 002c6f9f, routeA_clauses.py 89288d20, routeB_brute.py 5c7060e2, routeA.log 46b41ebc, routeB.log 9b9d71c4. |
| Reviewed deps | d22-corner s.3 standard pair (IPWS). Lower-edge filter C_20260923_ROW8C_ORIGINAL_LOWER_EDGE_DENOMINATOR_FILTER (Luna IPWS). C45 s.2-3 split positivity (Opus IPWS). bn1 cell list (bn2-review-d24-cell-list IPWS). Primary sources read directly: GGHV 1708.07936v1 Thm 2.20 pp.12-14, p.20 (3.17)/(3.18), p.27-28 tables; GGV 1401.1784v3 Rem 1.8, Rem 2.5, Thm 2.6, Prop 2.11(5), Prop 7.3, Cor 7.4. |
| Trust points | [ALG] completeness for max deg 144<=150. The five chains agree with GGHV p.28, which I checked against the PDF. The E1 chart contract at d=24 is imported at the filter/C45 scope and is not re-derived here. |
| First bad bridge | None in s.1-3. |
| Minor defects | (i) The proof does not cite GGHV p.27 ("only (3.17) cases listed; (3.18) cases by swapping m,n"). That sentence is the real reason both C48e orientations are needed, and the proof does treat both. (ii) C48b has an unused second route, noted in s.1 below. |
| Oracle | review-opus/oracle.py -> oracle.log uses exact Fractions, its own dict polynomials, bracket and Gauss solver, and no sympy. The author's scripts re-run byte-identical to routeA.log and routeB.log. |
| Controls | Each listed control fails at a real gate: the polynomial standard pair (Thm 2.20) or [P,Q] in K^x (Thm 2.6/Cor 7.4). In the toy Y^4(X^3Y-1)^20+X^2, the C48e face together with pole 2 yields nothing without the mate. |
| Consumer | With C45 (IPWS) and this packet, C42 is the only open d=24 cell of the exact chart. This is not JC2 and not arbitrary row-8c admission. |

## 1. Lower corners (s.1), reconstructed from GGHV Thm 2.20
Clause (2.5) reads A_(i+1)=(k_i/(m l_i),0)+(m_lambda/m)(-sigma/rho,1), with m | m_lambda. A IIa step keeps l_(i+1)=l_i and
(P_(i+1),Q_(i+1))=(P_i,Q_i), and requires A_(i+1)=A_i' in N x N0. Clause (13) together with its proof (p.13) gives, at the greatest t with l_t=1,
a IIb corner of the ORIGINAL (P,Q), A_t' as the last lower corner, v_(1,-1)(st)>0, and (rho_t,sigma_t)!=(1,0).
The directions come from A_i-A_(i+1): C48a,e (1,0) then (3,-1); C48b (4,-1) then (3,-1); C48c,d (4,-1). Findings:
- The (1,0) steps must be IIa, because a standard pair cannot have a IIb corner at (1,0). So in C48a and C48e, t=1 and l_1=1.
- C48b step 0: in IIb, k=6 is fixed by the face line, and (2.5) needs m_lambda=48. Since P is in L(1), p(z)=r(z^4) with deg r=18,
  so m_lambda<=18. Hence the step is IIa, with A1=(9,24) integral, and t=1.
- In every cell k equals v_(rho,sigma)(face)/rho: C48a,b and C48e give 2 (and 6 on the Q side), C48c,d give 6. The (2.5) values
  are (k,m_lambda)=(2,16), (2,16), (6,18), and (4,20) with m=2 or (6,30) with m=3. They satisfy m | m_lambda.
- st: I need v_(1,-1)>0 on the face line, rho | j, and (1/m)st in N x N0 (proof p.13, citing [1] Rem 5.8). This gives st=(2,0), (2,0),
  (6,0), and (4,0) (Q side (6,0)). C48b, c, d and e have m_lambda=deg r, so they have single-root faces.
- Orientation of C48e. By GGHV p.27, a (3.18)-case (2,3)-pair carries a chain printed as (3,2). The m=2 reading and the (Q,P), m=3
  reading give the same P-face x^4(xy^3-a)^20, since ell(Q)^2 is proportional to ell(P)^3. A0=(12,36) admits only these five chains in either orientation.
- Second route for C48b (my addition, not needed). Its IIa (4,-1) edge is genuine, since A0!=A0'. Swapped, it runs from (48,18) to (72,24),
  and its (1,-1)-max start is (72,24)=(6g,2g). This is filter hypothesis (A) with eta=(-1,4): t=3 and 12 does not divide 3.
Oracle (A) substitutes y->y+x^(-1/rho) into each face as an actual bivariate expansion and reads the new start/m. It reproduces the printed A_(t+1)
(11/3,8), (11/3,8), (21/4,9) and (16/3,10), the last in both m=2 and m=3. A multiplicity-18 face at (4,-1) gives (21/4,9), not (9,24).

## 2. Auxiliary (s.2), reconstructed
Swap to (X,Y)=(f+lambda,u). The face is Y^s q(X^rho Y) with eta=(-1,rho). Rem 1.8 on V>0 puts st at the (1,-1)-max endpoint.
The weight-(rho-1) Laurent monomials are X^(1-rho) and X^(rho(j-1)+1)Y^j. The bracket [X^(1-rho),Y^s t^n] is (1-rho)(n+s)Y^s t^(n-1),
so the t^-1 term forces c0=0 (s>0, q(0)!=0). The top coefficient on X^(1+rho K)Y^(1+K) is (1+rho K)(N+s)-(1+K)rho N. This forces K=0,
which Rem 2.5 excludes because the face is not a monomial, or K=(rho N-N-s)/(rho s). The values are 7, 5, 2 and 3. By Prop 2.11(5) (s>0) F is unique, so this is the Thm 2.6 F.
So st(F)/(S/2) is 2/3, 2/3, 1/4 and 1/3, and q=3, 3, 4 and 3. Oracle (B) uses the full Laurent ansatz and an exact solve, and reproduces all
four with c0=0 and kernel 0. C48a was run at the C45 rational point q=(t-1)^16(t-1/9)^6. With a random s1 the C48a face has no auxiliary,
which is consistent with the C45 s.4 locus; C48a is then empty by Thm 2.6 alone.

## 3. Exclusion (s.3), reconstructed
C48c,d: filter (A) holds verbatim. The data are X=f+lambda, Y=u, deg_Y=(24,36)=(2g,3g), degree ratio 2:3, a genuine eta=(-1,4) (b=4>3a),
st_eta(P)=(72,24)=(6g,2g), and st(Q)=(108,36) by Prop 2.1(2b) (60!=3). Then (B) needs 12 | 3, which fails. The filter's s.1 value t=3 matches my K=2.
C48a,b,e (b=3a): I checked the C45 argument hypothesis by hypothesis against GGV p.41.
- Shear. Z=Y-c1X^-1-c2X^-2 has correction weights 1,2<3 and (1,1)-weights -1,-2<1. So the eta faces, the (1,1) faces (96,144),
  the Z-degrees (24,36) and [H,K]=[P,Q] are all preserved, and H,K lie in C[X^+-1,Z].
- Cor 7.4 at eta. eta is in V>=0 and in Dir(H), with v_eta(H)=6, 6, 12. The normalized starts are (33,12), (24,9), (30,12),
  in Z x N, and b<a (12<33, 9<24, 12<30). The start of F is (2/3), (2/3), (1/3) times these, and p,q are coprime.
- Position of W'. Monomial nu gives v_omega(H)=2 for omega=(1,-3)=-eta. The eta-face omega-values are -6, -6, -12, not 2,
  so the CCW end W' of the omega face is off the eta face, and a first edge theta' lies in (omega,eta).
- Positivity. On [(0,1),eta] the value at S is v_eta*alpha+S_2*beta (S_2=24, 18, 24). On [theta',(0,1)] every direction is
  a*omega+b*(0,1), a cone of 161.6 degrees; its value at W' is >=2a, and 24 when a=0. The extra edges of C48a,b,e
  (the (0,1) row, and the (-1,4) edge of C48b) lie inside [(0,1),eta] and do not matter. So rho~<=theta'<eta.
- Conclusion. Cor 7.4 gives ell_theta'(H)=R^6 with R in C[X^+-1,Z]. Then W' lies in 6Z^2, so 3 | omega(W')=2. Contradiction.
  In the (Q,P) reading of C48e (m=3), q=3 and qm=9 would need to divide v_omega(K)=3, which also fails (oracle).

## 4. Dimension-two content and controls
The decisive inputs are all planar: the Thm 2.20 chain of a polynomial plane standard pair, the Jacobian auxiliary (Thm 2.6, two variables),
Newton-edge power propagation (Cor 7.4), and the actual E1 divisor of the original plane. The 3D control has no two-variable Newton polygon
and fails at s.1-2. C*xC, Danielewski and RK have no polynomial standard pair on A^2 and fail at s.1. The fold cusp and Briancon fail the
[P,Q] in K^x gate of Thm 2.6/Cor 7.4. The multichart P_N, the C45 toy and the C48e-face toy Y^4(X^3Y-1)^20+X^2 have the eta edge and
v_omega=2 with W'=(2,0) outside 6Z^2. All three lack a mate and stop exactly at Cor 7.4. So the argument fails exactly where a control lacks the plane pair or the mate.

## 5. Non-claims
The C42 extension hint (s.5) is not reviewed. The d>=26 cells are outside [ALG] scope, and arbitrary row-8c chart admission is not addressed. Not JC2.

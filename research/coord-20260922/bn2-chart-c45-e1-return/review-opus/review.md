# Fresh independent review: bn2 C45 E1 return (G=45, (90,135)) is empty

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE for s.1-3 (the C45 exclusion). s.4 is an unused side computation, spot-checked. s.5 is not reviewed. |
| Scope | Exact original-plane common TD/T chart, d=24, cell C45 as printed by [ALG]: standard (2,3)-pair in (u,f+lambda), A0=(12,33), complete chain (11/3,8). Filter E1 contract: nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental. |
| Frozen input | HEAD 7a64bc9b; packet untracked. sha256 prefixes: proof.md 84fe1706, check_c45.py 01fd4b62, aux45.py aa828ec1, aux45_fp.py e069d15b, aux45_gen.py 392ea887, aux45_solve.sing df0278d1. |
| Reviewed deps | d22-corner s.3 (2,3)-pair and Prop 5.20 translation (IPWS). Lower-edge filter s.2 shear and monomial nu (Luna IPWS). bn1 cell list (fresh IPWS, bn2-review-d24-cell-list, printed-table trust, uncommitted). |
| Trust points | [ALG] table completeness for the C45 chain (G0=45 lies inside the transport-checked range). The E1 chart contract at d=24, imported at the filter's contract scope and not re-derived here. |
| First bad bridge | None in s.1-3. |
| Minor defects | check_c45 (iii) covers beta4=0 only; my oracle (B) covers general beta4 and lambda. The s.3 "upper face" argument (degree bound 50+2k) is opaque; the lemma is vacuous once C45 is empty, and (C) below gives a two-line proof. |
| Oracle | review-opus/oracle.py and oracle.log: Fraction dict bracket and own elimination, no sympy solve. Author's check_c45.py and aux45_fp.py 37 rerun and match their logs byte for byte. |
| Controls | Every listed control fails at a real gate: polynomial standard pair (Thm 2.20) or [P,Q] in K^x (Thm 2.6/Cor 7.4). The toy Y^2q+X^2 shows that edge plus pole 2 alone yields nothing without the mate. |
| Consumer | Removes C45 from the d=24 list. C42 and C48a-e stay open, so the chart floor is not yet even d>=26. Not JC2. |

## 1. Lower edge (s.1), reconstructed from GGHV 1708.07936v1 Thm 2.20 (pp12-14, read)
A1=(11/3,8) is not integral, so (7) (II.a: A1=A0' in N x N0) fails and (8) applies: l1=lcm(rho0,1).
By (8), en is kept and 2A1=st(P1) lies on the same (rho0,sigma0)-face, so (rho0,sigma0) is orthogonal
to A0-A1=(25/3,25), giving (3,-1), which lies in I. Then (2.5): (11/3,8)=(k0/2,0)+(m_lambda/2)(1/3,1),
so m_lambda=16, k0=2, 2|16. l1=3 gives t=0 in (13). The t-th corner is the starting triple, and
GGV Rem 6.3 (read) gives v_(1,-1)(st_(3,-1)P)>0. The face line is 3i-j=6 with 3|j, so st=(2,0)
and the face endpoints are (2,0),(24,66). Squareness (Prop 2.1(2b), exponents 2:3) gives
q=(t-alpha)^16 s1^2 (up to a scalar). bn1's exponent 22 contradicts (2.5) (it would give A1=(14/3,11)). Confirmed.
Only the endpoints (0,2) and (66,24) of the swapped face feed s.2-3; the multiplicities 16 vs 22 do not.

## 2. Auxiliary (s.2), reconstructed
Rem 1.8 on eta=(-1,3) in V_>0 gives st=(1,-1)-max endpoint, so st(P)=(66,24) and st(Q)=(99,36), normalized (33,12), 12<33.
Weight-2 Laurent monomials are X^(3j-2)Y^j: F=cX^-2+XYh(X^3Y). By hand, [X^-2,Y^2t^m]=-2(m+2)Y^2t^(m-1),
so the t^-1 term is -4cq(0) and c=0. [XYt^k,Y^2t^22] has top coefficient 24(3k+1)-66(k+1)=6k-42, so deg h is 0 or 7.
For deg h=0, Rem 2.5 would need q to be a monomial, which fails since q(0)!=0. So st(F)=(22,8)=(2/3)(33,12), q=3, qm=6.
Oracle (A) allows deg h<=12 and solves linearly. For q=(t-1)^16(t-1/9)^6 and q=(t-1)^22: solvable,
c=0, deg h=7, kernel 0. For five random s1: unsolvable. This is consistent with s.4's zero-dimensional locus.

## 3. Exclusion (s.3), reconstructed against GGV 1401.1784v3 Prop 7.3/Cor 7.4 (p.41, read)
Shear: Z=u+beta4X^-1+(beta3+lambda beta4)X^-2. Oracle (B), own truncated series with general beta4 and lambda,
gives Z=(L-b2-2lambda b3-lambda^2 b4)z^3+O(z^4), so nu(Z)=3 with a transcendental residue. The correction weights 1,2 lie below 3,
so l_eta and l_(1,1) are preserved and the Y-degrees (24,36) are unchanged. [H,K]=[P,Q] (Jacobian 1). H,K lie in L(1).
Cor 7.4 hypotheses at (rho0,sigma0)=eta: eta in V>=0 and in Dir(H), v=6>0; (1/2)st(H)=(1/3)st(K)=(33,12) in Z x N; 12<33;
st(F)=(2/3)(33,12). Monomial nu gives v_omega(H)=2 for omega=(1,-3).
Order: I1=[(0,-1),eta] runs counterclockwise from 270 to 108.4 degrees and contains omega at 288.4 degrees.
W' is the omega-maximal support point with the largest Z-exponent. Every eta-face point has omega-value -6,
not 2, so some Dir(H) direction lies strictly inside (omega,eta). Let theta' be the first one.
W' maximizes on (omega,theta') and is an endpoint of the theta' face.
Positivity on [theta',eta]:
- On [(0,1),eta], directions are x*eta+(y-3x)(0,1) with x,y>=0, and the value at (66,24) is 6x+24(y-3x)>0.
- On [theta',(0,1)], directions are a*omega+b(0,1) with a,b>=0 (Z-exponent>=0), and the value at W' is >=2a, or 24 when a=0.
So rho~<=theta' (the definition of rho~ as a min in Prop 7.3), and Cor 7.4 at theta' gives l=R^6 with R in L(1).
Its vertices lie in 6(Z x N), so 6|omega(W')=2 (already 3|2 fails). Contradiction. The split is valid exactly
because omega=-eta: the filter's cone argument is unavailable at b=3a, and this proof correctly does not use it.

## 4. Side results and non-used parts
- Top form monomial (alpha=0): vacuous after s.3. Independent proof (oracle (C)): the support lies in the strip
  -6<=i-3j<=2, so the top-degree points have u-exponent 22, 23 or 24. A 6th power (Cor 7.4 at (1,1), positive) forces 24 only.
- s.4: I did not re-derive the length-41 scheme or the (729c+1)(20)(20) factorization. I only reran F_37 (match). Unused by s.3.
- s.5 (C42 clause (13) applies; C48 corners): NOT reviewed. The C42 (m,n) orientation is flagged by the author as unreconciled.

## 5. Dimension-two content and controls
The decisive steps are the plane Jacobian auxiliary (Thm 2.6, polynomial/Laurent in two variables), the Newton-edge
power propagation (Cor 7.4), and the actual E1 divisor on the original plane. The 3D control has no 2-variable Newton
polygon and fails at s.2. C*xC, Danielewski and RK fail at s.1: there is no polynomial standard pair for Thm 2.20. The fold cusp and Briancon
fail the [P,Q] in K^x gate of Thm 2.6. The multichart P_N and the toy H=Y^2q(X^3Y)+X^2 have the pole 2 but no mate,
and they fail exactly at Cor 7.4. The argument therefore stops where each control lacks the plane polynomial pair or the mate.

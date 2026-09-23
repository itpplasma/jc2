# Fresh independent review: bn3 C42 (G=42, (84,126)) swapped-edge E1 return

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE for s.1-3 (the C42 exclusion). Lemma SLE (s.5) passes as a conditional lemma with its stated hypotheses. The regression table and the C48 hints are consistency data, not evidence. |
| Scope | Exact original-plane common TD/T chart, d=24, cell C42 as printed by [ALG]: standard (2,3)-pair in (u,f+lambda), A0=(12,30), complete chain starting A1=(16/3,10). E1 contract as in the filter and C45: nu(P)=-2, u=z^3L-z^5beta(1/z), deg beta<=4, res L transcendental. |
| Frozen input | HEAD 079ed549 (packet base 21e466b8; the commits in between do not touch any dependency). Packet untracked. sha256 prefixes: proof.md 3026fe7f, check_c42.py df67fd67, check_c42.log 8c2055d9, regress.py 5cef6f4b, regress.log 4bc86ec6. |
| Reviewed deps | d22-corner s.3 (u,f+lambda) standard-pair adapter (IPWS); filter s.2 shear and monomial nu (Luna IPWS); C45 s.3 split positivity (Opus IPWS, re-derived here at weight 12); d=24 census (IPWS, bn2-review-d24-cell-list). |
| Trust points | [ALG] printed chain for A0=(12,30) (only A0 and A1 are used). The E1 contract at d=24, imported at the filter's scope and not re-derived. |
| First bad bridge | None in s.1-3. |
| Minor defects | lambda is used for both the Prop 5.20 translation (the shear c2) and the face root (alpha=lambda^3). The math is unaffected. s.1 does not say that II.b needs #factors(p0)>1; this holds because p0=c(z^3-alpha)^20 has three roots. |
| Oracle | review-opus/oracle.py, oracle.log. The t-ODE comes from the homogeneous-bracket formula, a different path from the author's (X,t) substitution. Own elimination over F_p and Q, a bivariate mod-p kernel, and a hull/rotation test. No sympy and no author code. The author's scripts reproduce both logs byte for byte. |
| Controls | Each control fails at a real gate: the Thm 2.20 polynomial standard pair (C*xC, Danielewski, RK) or [H,K] in K^x (fold, Briancon, multichart, bracket-x). The toy Y^4(X^3Y-a)^20+X^2 meets every other hypothesis, so the mate carries the argument. |
| Consumer | Removes C42. C48a-e remain, so the chart floor is not yet even d>=26. Not JC2. |

## 1. Lower face (s.1), rebuilt from GGHV 1708.07936v1 Thm 2.20 (pp12-14) and GGV Def 5.5, Rem 5.8
* Orientation. GGHV p27 lists only the (3.17) cases, and the others come from swapping m and n. Prop 3.2 (p20)
  shows that (3.17) and (3.18) differ only in which of P, Q has st=(k/l,0). Regular corners are normalized
  (A=(1/m)en(P)=(1/n)en(Q)), so (Q,P) as a (3,2)-pair has the same corners as (P,Q) as a (2,3)-pair. Confirmed.
* Def 5.5(3) gives en_(rho0,sigma0)(P)=2A0=(24,60). A1 is non-integral, so (7) (A1=A0' in N x N0) fails
  and (8) applies. The (8) face is kept (en(P1)=en(P)), so (3,-1).(A0-A1)=0 and (rho0,sigma0)=(3,-1),
  which lies in I. Then l1=3 and t=0. (13) makes (A0,(3,-1)) a type-IIb regular corner of P itself.
* (2.5) with m=2 gives m_lambda=20 and k0=4. Independently, the face line 3i-j=12 meets y=0 at i=4 (oracle R3a),
  so the printed A1 agrees with en. P in L(1) forces p0(z)=q(z^3) with deg q=20. Because z->z^3 is unramified at
  lambda!=0, the multiplicity of alpha in q is 20. So q=c(t-alpha)^20, q(0)!=0, st=(4,0), and v_(1,-1)=4>0
  (Rem 6.3). The (3,2) orientation gives Q=c'x^6(t-alpha)^30, which is consistent with Prop 2.1(2b).
  Confirmed: the face is fully determined, with no free factor.

## 2. Auxiliary (s.2), rebuilt
Swapping (X,Y)=(y,x) makes the face Y^4(X^3Y-alpha)^20 = X^-12 L(t), L=t^4(t-alpha)^20, with eta=(-1,3) in V>0
and v_eta=12. GGV Rem 1.8 puts st_eta at the (1,-1)-max endpoint, so st(P)=(60,24), st(Q)=(90,36) and the
normalized start is (30,12), with 12<30. My own derivation: [X^-w1 f1, X^-w2 f2] = X^-(w1+w2-2)(w2 f1'f2 - w1 f1 f2'),
so [F,ell]=ell for F=X^-2 phi(t) becomes 12phi'L-2phiL'=L, which is equivalent to the author's 3phi'g-2phig'=g/4.
The Y-top term forces j_top in {0,1,4} (coefficient 12j-48). Oracle R1 (F_p, three random alpha, deg phi<=15)
gives rank 16/16, consistent, support t^1..t^4. Over Q at alpha=12 the coefficients are 1/4, -5/96, 5/1344,
-1/10752, the author's closed form exactly. Oracle R2 (bivariate mod p, full ansatz with X^-2 allowed, j<=14)
gives rank 15/15, a unique solution, f_0=0, st(F)=(10,4) and [F,ell]=ell. Homogeneous solutions are
C g^(2/3), which is not polynomial. So F is THE Thm 2.6 auxiliary of any pair with this face, st(F)=(10,4)=
(1/3)(30,12), p=1 and q=3. This also equals the alignment value (b-a)/(bB-aA)=2/6.

## 3. Exclusion (s.3), checked against GGV Prop 7.3 and Cor 7.4 (p41, read)
The shear Z=Y-c1X^-1-c2X^-2 has eta-weights 1 and 2, both below 3, so ell_eta and ell_(1,1) are unchanged. The
Z-degrees (24,36) and v11 (84,126) keep the ratio 2:3, [H,K]=[P,Q] in K^x, and H,K lie in L(1). Cor 7.4 hypotheses:
eta in V>=0 and in Dir(H), v=12>0; (1/2)st(H)=(1/3)st(K)=(30,12) in Z x N; 12<30; st(F)=(1/3)(30,12).
The conclusion ell_(rho,sigma)(H)=R^(qm) holds for rho~<=(rho,sigma)<eta, with qm=6. With monomial nu, the E1 pole
gives v_omega(H)=2 for omega=(1,-3)=-eta. Eta-face points have omega-value -12, so W' (the omega-max point
with the largest Z-exponent) is off the face and the first edge theta' after omega lies strictly before eta.
Positivity on [theta',eta] needs two cones. On [(0,1),eta], the value at (60,24) is 12x+24y>0. On
[theta',(0,1)], the value at W' is at least 2a>0, and 24 at (0,1). So theta' lies in the set that defines rho~,
and rho~<=theta'<eta. Cor 7.4 then gives ell_theta'(H)=R^6. W' is a vertex of 6Newt(R), so 6 | 2, a
contradiction. Oracle R3c builds 300 random supports with this face, pole 2, Z-degree <=24 and degree <=84.
In every one, W' is an endpoint of theta'<eta and v>0 on [theta',eta] (0 failures). This is a sanity check,
not the proof.

## 4. Lemma SLE and regression (s.5)
SLE is the same argument with eta=(-a,b) and 2a<b. [(0,1),eta] is positive at (2A,2B) (x v_eta+2By, B>=1).
[omega,(0,1)] is a 161.6-degree cone. qm>=4 cannot divide 2. It needs st(F)=(p/q)(A,B) as a hypothesis,
which excludes st(F)=(1,1); in any application this must be checked from the actual face, as s.2 does for C42.
The remark that q=1 iff g(b-3a)|(b-a) at (A,B)=(3g,g) matches the registry filter's "t=(b-a)/(b-3a) with g|t".
I recomputed only the alignment ratios (R3b: 1/3, 2/3, 3/11, 5/7, 3/8, 2/3). I did not re-derive the corners
of G28, G32, G33, G36 or C48. Those rows are therefore consistency data and exclude nothing new.

## 5. Dimension two and controls
The load-bearing inputs are two-variable: the Thm 2.20 Newton corner of a polynomial standard pair, the Thm 2.6
Jacobian auxiliary, Cor 7.4 edge-power propagation, and the actual E1 divisor of the original plane. The 3D
control has no two-variable Newton polygon and fails at s.2. Controls without a polynomial plane pair (C*xC,
Danielewski, RK) fail at s.1. Controls without a mate or with a nonconstant Jacobian (fold [P,Q]=3z^2+w,
Briancon, multichart critical point, bracket-x [p,q]=-x) fail at the K^x gate of Thm 2.6 and Cor 7.4. The toy
H=Y^4(X^3Y-a)^20+X^2 has the eta face and v_omega=2 at W'=(2,0), which is not in 6Z^2 (R3c). So a mate is
exactly what the contradiction needs. The argument stops where each control lacks the plane pair or the mate.

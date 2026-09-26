# Fresh review of Thm C1 ((2k,3k) tops S^2,S^3, J=cx: leading-form layer)

## Card
- Verdict: INDEPENDENT-PASS-WITH-SCOPE for Thm C1 exactly as stated (k>=2, S not a proper power).
- Scope: a pure polynomial implication on C[x,y]; it excludes root shapes only. No actual row-8c cell
  is excluded by it: G44 (its one reviewed producer) is (T2) and passes, and G44 is already excluded
  by C_20260923_ROW8C_G44_E1_POLE_RETURN_EXCLUSION. No reviewed producer lands on the excluded shapes.
- Behavioural check: the reviewed quadratic-field pair (bracket -x, tops ~ (x^3y^8)^2,(x^3y^8)^3) meets
  every C1 hypothesis. C1 predicts deg R*=14 and top R*=-(c/13)x^5y^9. Exact result: this holds.
- New finding: the same pair REFUTES the unrestricted target lemma "S ~ x^k or k=1" (k=11, S=x^3y^8,
  gcd(3,8)=1). Only the e=0 version (S coprime to x, as at G44) can still be OPEN.
- Defects outside the theorem: control (ii) row wrong; sec. 4 k=6 slip (below). Neither touches C1.
- Dependencies: none reviewed are used; F1 and Euler are elementary (re-derived below).
- Reviewer: fresh Opus, not the author. No commit and no status change.

## 1. Reconstruction (independent)
Step 1. J(A,R)=2B J(A,B)=2cxB and J(A,m) is in span(cx, cxA), so the top of J(A,R*) is 2cxS^3, of degree
3k+1. deg R<=6k-1 and M is finite dimensional, so a minimiser exists. Correct.
Step 2. If J(S,rho)=0, then F1 gives S^2~T^a and rho~T^b with T primitive. Write s_i=a t_i/2 with
gcd(s_i)=1 (S not a power). If a is odd, every t_i is even, contradicting primitivity. So a=2, T~S and
rho~S^j with j<=5. The cases j in {0,2,3,4,5} contradict minimality. For j=1 or R*=0,
deg J(A,R*)<=3k-3<3k+1. Otherwise matching degrees gives 2k+r*-2=3k+1, so r*=k+3 and J(S,rho)=cxS^2. Correct.
For k=3, rho is fixed only modulo S^2 (the kernel S^2 has degree 6=k+3). This does not change existence.
Step 3. x J(f,g)=deg f*f g_y-deg g*g f_y (checked). Dehomogenising at x=1 is injective on forms of fixed
degree. With r=(c/k)gs we get g'+g*sum lam_i/(u-u_i)=1, lam_i=-3m_i/k. (a) At a pole of order n the
coefficient is (lam_i-n)!=0. (b) g(u_i)=0. (c) The u^(d-1) coefficient is d+sum lam_i. d=0 is impossible.
Case analysis (mine): write g=prod(u-u_i)h, so h'P+h*sum(1+lam_i)P/(u-u_i)=1.
- e=0, N=2: h linear. The u^2 term vanishes because sum lam_i=-3. The point conditions at u_1,u_2 give the
  degree-<=1 LHS equal to 1, iff 3m_i!=k for both i. Root of h: alpha(2k-3p)/k. This matches theta.
- e=0, N=3: h=kappa. Need P constant. The u^1 coefficient is sum(1+lam_i)u_i, and P constant with value
  P(u_i) is nonzero iff every 3m_i!=k. This matches (T3). For k=3 with three simple roots, P=0.
- e>=1: d=1 (N=1, 3m!=k) or d=2 (3e=k). With N=1, -beta u_1-gamma=1 is solvable. With N=2 the
  condition is 3m_1!=k. This matches (X1)/(X2). N>=3 (e>=1) and N>=4 (e=0) are impossible.
The listed k=3 exclusions check out: y(y-ax)^2 (3p=k), xy(y-ax) (3m_1=k), x^2y (3m=k, 3e!=k),
y(y-x)(y+x) (P=0).

## 2. Independent computation (different code path: pure Python GF(1000003), no sympy)
review-opus/oracle_gfp.py -> oracle_gfp.log. It builds the coefficient-array Jacobian and runs my own
rank test for J(S,rho)=xS^2 (deg k+3) and J(S,L)=kxS (cubic L). Data: random roots mod P plus
hyperplane-tuned (T3) triples. k=2..10, e=0..k, N=0..5, gcd=1: 384 shapes. The rule I wrote from my own
derivation disagrees 0 times, with 70 solvable. LF and the L-equation agree in all 384. The kernel is
1-dimensional exactly at k=3 and 0 otherwise. G44: the closed form L=y(y-ax)(y-13ax/11) gives
J(S,L)=c'xS with c'!=0, and the LF kernel is 0.
review-opus/actual_pair_test.py -> actual_pair_test.log (sympy, exact in Q(r)). The input is the actual
pair p=xy a(xy^3), q=x b(xy^3) from the reviewed control
research/autonomous-20260923/row8c-g44-bracketx-consumer-low/control.json. The bracket reduces to -x.
Monomial supports of R and M are disjoint, so R*=R, and R=x^2F(xy^3) with deg F=3, so deg R*=14=k+3.
The top coefficient equals C1's prediction exactly. A mutated prediction (11 in place of 13) is rejected.
This is the independent behavioural oracle: a real pair with non-power S satisfies the C1 conclusion.
The author's sympy checks (check_leading, check_classify) agree with this, and their logs match the scripts.

## 3. Controls
- Tangent sweep A=w^2+2a0x, B=w^3+3a0xw, w=y+bx^m (an actual J=cx family). For m>=2, S=bx^m is a
  proper power, and C1 correctly stops at Step 2. m=1 (k=1) satisfies LF. Pass.
- Quadratic-field face pair: the author's row says it "lacks tops S^2,S^3 and fails at Step 1".
  That is WRONG. Its tops a5x^6y^16, b8x^9y^24 are, up to rescaling A,B, S^2,S^3 with S=x^3y^8 (X1). It
  satisfies C1 and passes C1 (sec. 2). It is a genuine counterexample to the conjecture
  "S ~ x^k or k=1" (cf. bn1-chart-2k3k-fullspace-cas/proof.md). Any surviving lemma must assume e=0.
- 3D control: C1 is a leading-form classification, not an invertibility argument. It uses planar F1 and
  the P^1 ODE, and no 3D analogue is asserted. Not applicable.

## 4. Minor defects (non-decisive)
- Sec. 4: "y^3(y-ax)^(k-3) at k=4..6 is (T2)". At k=6 this is (y(y-ax))^3, a proper power outside C1.
- Sec. 2 normal form and sec. 6 heuristics ("lower layers where x enters") are commentary, not evidence.
  Note that LF itself already uses the low-degree bracket through J(A,R)=2cxB.
- Sec. 4 (cascade zero-fill artifact): checked only by reading cascade.py lines 155-164 and run_log. It is
  consistent (the homogeneous rref with zero fill gives 0), but I did not re-run it.

## 5. Consequences for the coordinator
1. Thm C1 may be recorded as IPWS in scope: the leading-form layer and the four-shape classification.
2. Record "S ~ x^k or k=1 (unrestricted)" as REFUTED by the reviewed quadratic-field pair. Restate the
   open lemma for e=0 (S coprime to the bracket divisor x): only (T2) and (T3) survive layer 1, and G44 is (T2).
3. The next checkpoint (degree k+2 layer on (T2)) must use e=0. The X1 pair shows that no layer-count
   argument can exclude X1.

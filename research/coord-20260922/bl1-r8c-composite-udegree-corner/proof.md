# Row 8c (b2): Step-0 residual table and the GGV corner in the u-degree frame (bl1)

- CLAIM. (S0) In the exact bb2 chart (p1=2), after the per-pair filters H16, GGHV22-125 and ABH94-T36, the d=8 residual is
  exactly deg P=32, G=16, deg Q~=16s with s odd >=9 (deg Q~>=144); G=17 dies only by ABH94-T36 (one reader); without it
  G=17 survives with s odd >=9. Table for d<=16: step0_table.log. (A) Let (P,Q~) be u-reduced (neither u-degree divides
  the other), r,s>=2. If deg_f A > d (A=[u^d]P; "orientation I"), then with x=u, y=f the pair is a GGV (r,s)-pair and
  gcd(g, deg_f A/r) >= 3, and g+deg_f A/r > 20 or GGV's first corner is (4,12). Hence orientation-I pairs with g<=2 are
  invertible at EVERY d, and in-chart d=8 orientation I forces A=c(f-tau)^24 (and G=16, deg P=32 given ABH94-T36).
- STATUS: S0 EXACT-COMPUTATION-SCOPED (arithmetic, hand cross-check at d=8 in s.2). A: CONDITIONAL on QUOTED-CHECKED
  GGV17 Prop 5.20, Cor 7.9, Thm 7.11, Prop 6.1(9) (the same four inputs as the PASS-audited literal-chart corner theorem).
  AUTHOR-PROOF of the dictionary; no review. Neither-orientation class: OPEN (s.4).
- BASE: dd735cccc59ad19b62ad58b725eefcf6deb04a75 (clean; origin/main 471bded6 only records the C_cop/T reviews).
- CELL: FA/08 row 8c (b)(b2), FA/15 s.3 (b2), s.5 attack 2 (Claude part: corner identification, not the GF(p) solve).
- MECHANISM: u-reduction + Lemma S make (P,Q~) a GGV (m,n)-pair in the u-degree frame iff deg_f A>d; Prop 5.20 standardizes
  by f->f+lambda; GGV's corner (a,b)=(1/m)en_(1,0)(P) is then (g, deg_f A/r): its first coordinate IS the u-height g.
- DEPENDS-ON: bb7 Lemma S (LANG91-SIM, IPWS in C_20260923_ROW8C_COPRIME_DEGREE_FLOOR), bb7 s.2(i) (q^d=cA^n), C_cop
  (C_20260923_COPRIME_SOURCE_U_DEGREE_INVERSE), HEIT90-T223, GGHV22-125, ABH94-T36 (1 reader), GGV17-C79 (a,b)-half,
  GGV Prop 5.20/Thm 7.11/Prop 6.1(9) (quoted in research/general-pq-carry-20260911/ggv-literal-chart-corner-theorem.md).
- CONTROLS: C*xC P=f^6u^3+c/f, Q=sf^2u: fails A1 (deg ratio 3:1, n=1; with x=u, f^-1 is not in L^(1)). d=4,n=2 model
  g0=(W^2+c)^2, psi=W^2+c: s=1, fails A0 (u-reduction P-cQ~^2 fires). Danielewski, fold: [P,Q] not in K^x (A1).
  Briancon: no mate. 3D control: GGV's L=K[x,y] corner calculus is two-variable (A1-A3 undefined). RK: source not C[f,u].
- FIRST GAP: the neither-orientation class (deg_f A<=d and top u-exponent of the max-f edge <=deg_f P); in-chart d=8 this
  is deg alpha<=4 (A=c alpha^2). Every GGV-minimal counterexample enters it after f<->u and a shear u->u+cf^k (s.4).
- NON-CLAIMS: no JC2; no exclusion of the d=8 cell; A is not novel mathematics (a coordinate dictionary for GGV).

## 1. Setting and hypothesis check for the per-pair filters
P,Q in C[f,u], J_(f,u)(P,Q)=k in C*, d=deg_u P, Q~=Q-E(P) of least u-degree n. J(P,E(P))=0, so J(P,Q~)=k and
C[P,Q~]=C[P,Q]: (P,Q~) is Keller, and noninvertible iff (P,Q) is. With g=gcd(d,n), r=d/g, s=n/g, Lemma S (bb7 s.4(i))
gives deg P=rG, deg Q~=sG, G=gcd(deg P,deg Q~), gcd(r,s)=1, r>=2 (d not| n). Filters used PER PAIR on (P,Q~):
 - HEIT90-T223: G>=16 (any noninvertible Keller pair).
 - GGHV22-125: max(deg P,deg Q~)<125 is impossible unless {deg P,deg Q~}={72,108} (degree pairs of any counterexample).
 - ABH94-T36: needs "neither degree divides the other", i.e. s>=2 (deg P=rG, deg Q~=sG, r,s>=2 coprime); then G is not
   prime and not 4. ONE parallel reader (yaml review note); results depending on it are marked.
 - NOT per pair: GGV17-C79 "B!=p, 2p" and GGV17-B16 "gcd != 2p" bound only the global minimum B (GGV17-DEFB). The task's
   suggestion that GGV17-C79 kills G=17 is therefore wrong in scope. Audit note: bb7 s.4(iii) "G!=22 by GGV17-B16" has
   the same scope slip; G=22 (d=12, g=6) stays in the residual (it is not prime, so ABH is silent too).

## 2. Step 0: exact residual (checkpoint)
In chart (p1=2): rG=deg P<=2+4d, g>=4, 16<=G<=4g+2/r (bb7 T). d=8: g=4, r=2, G in {16,17}, deg P in {32,34}; gcd(2,s)=1
forces s odd. s=1: max degree=deg P<=34<125, GGHV22-125 (no reduction needed). s in {3,5,7}: max=sG<=7*17=119<125,
GGHV22-125. G=17, s>=9: ABH94-T36 (17 prime; s>=2 so the hypothesis holds). Residual at d=8:
      deg P=32, G=16, deg Q~=16s, s odd >=9  (deg Q~>=144, pair (32,144) first),   A=c alpha(f)^2,
and without ABH94-T36 additionally deg P=34, G=17, deg Q~=17s, s odd >=9. Hand cross-check of the script: 7*16=112,
9*16=144, 7*17=119, 9*17=153 against 125; (72,108) needs G=36>17. Table d<=16 (step0_table.py/.log, own enumeration):
every (d,g,r,G) row survives with a least s (r=2: s odd >=9 at G=16,17, >=7 at G=18..24, >=5 at G>=25; r=3: s>=8 at
G=16,17, >=7 at G=18..20; d=16, g=4, r=4: G=16, s>=9); prime G rows (17,19,23,29,31) survive only without ABH94-T36.
The rows are d=8 (g=4), 10 (g=5), 12 (g=4 or 6), 14 (g=7), 15 (g=5), 16 (g=4 or 8), as FA/15 lists.

## 3. Mechanism A: the GGV corner in the u-degree frame
A0 (u-reduction). If n|d, s.2(i) of bb7 gives q^d=cA^n, so (A/q^(d/n))^n is constant and A=c'q^(d/n); P-c'Q~^(d/n) has
  lower u-degree. Alternate the two reductions (each keeps J=k and C[P,Q]). It stops with neither u-degree dividing the
  other (r,s>=2), or with one u-degree <=1: then C_cop (gcd 1) or P in C[f] (J=P'Q_u=k: P=lam f+c, Q=k'u+h(f)) gives an
  automorphism. From here r,s>=2 coprime.
A1 ((m,n)-pair). GGV Def 4.3 (quoted): m,n>1 coprime, [P,Q] in K^x, v_(1,1)(P)/v_(1,1)(Q)=v_(1,0)(P)/v_(1,0)(Q)=m/n,
  v_(1,-1)(en_(1,0)(P))<0. Put x=u, y=f, (m,n)=(r,s). Bracket: J_(u,f)=-k. v_(1,1) ratio=deg P/deg Q~=r/s (Lemma S).
  v_(1,0)=deg_u, ratio d/n=r/s. The max-u edge of N(P) is {(d,j): [f^j]A!=0}; counterclockwise it is run upward, so
  en_(1,0)(P)=(d,deg_f A) and v_(1,-1)=d-deg_f A. Hence (P,Q~) is an (r,s)-pair in L=K[x,y] iff deg_f A>d.
  [Symmetric: with Q~ first, en_(1,0)(Q~)=(n,deg_f q) and deg_f q/s=deg_f A/r by q^d=cA^n; same condition, same (a,b).]
A2 (standardization). GGV Prop 5.20 (quoted): every (m,n)-pair in L becomes standard by phi=id or y->y+lambda, i.e.
  f->f+lambda, which keeps d, n, g, deg_f A, the Jacobian and en_(1,0).
A3 (corner). GGV Cor 7.9 (quoted, the per-pair half): (a,b)=(1/m)en_(1,0)(P)=(d/r, deg_f A/r)=(g, b), b:=deg_f A/r, lies
  in N x N and gcd(g,b)>2. GGV Prop 6.1(9) + Thm 7.11 (quoted, as used in the PASS-audited literal-chart note):
  v_(1,1)(A_0)<=a+b=g+b, and v_(1,1)(A_0)>20 or A_0=(4,12); A_0 lies in (1/m)N(P), so its x-coordinate 4<=g.
A4 (consequences, every d, orientation I). g<=2: gcd(g,b)<=2, contradiction, so the pair is invertible. g=3: 3|b and
  (4>g) g+b>20, so b>=18. g>=4: b multiple of a divisor >2 of g, and g+b>=16. The point (g,b) is a vertex of the
  primitive polygon Pi with total degree <=G, so b<=G-g.
A5 (in-chart d=8). g=4, A=c alpha^2, b=deg alpha. Orientation I means deg alpha>=5; A3 gives 4|b, b<=G-4<=13, and
  g+b<=17<20 forces A_0=(4,12), v_(1,1)(A_0)=16<=4+b: b=12. Then A_0=(a,b)=(4,12), so en_(4,-1)(P)=en_(1,0)(P)=(8,24),
  v_(4,-1)(P)=8, and every (8,j) in N(P) has 32-j<=8: A(f+lambda) is a monomial of degree 24, A=c(f-tau)^24,
  alpha=(f-tau)^12 up to a constant. (8,24) has total degree 32<=deg P; deg P=32, G=16 unless G=17 (killed by ABH94-T36).
  This is the GGV (4,12), gamma=3 corner: it matches the repository's literal (1,3) chart at "d=4", p=d=8=4m, m=2,
  q=n=4s (deg Q~=16s), IF the top form of P is the monomial u^8 f^24 (not proved here: the degree-16 top edge of Pi may carry
  further points (i,16-i), i<4). Whether alpha=(f-tau)^12 is compatible with the bb2 chart's alpha is unchecked.
A6 (orientation II, x=f, y=u). en_(1,0)(P)=(deg_f P, j*) with j* the top u-exponent of the max-f edge; the pair is an
  (r,s)-pair iff j*>deg_f P, and then (a,b)=(deg_f P/r, j*/r) with b<=g, gcd(a,b)>2, so g>=b>=3. In the chart
  deg_f P>=deg P-d, i.e. deg_f P/r>=G-g, so II fails whenever G>=2g; at d=8 G-g>=12>4>=j*/r: II never holds.

## 4. Why A stops: the neither-orientation class (no-go for this mechanism)
(a) Invariance. The source changes that preserve the u-height frame (f->lam f+mu, u->au+b(f), a in C*) fix d, n, A up to
  f-affine substitution, hence deg_f A and the orientation-I test; f->f+c(u) changes deg_u. GGV reach orientation by
  Prop 4.7's existential phi (van den Essen 10.2.21 plus gcd-minimality), which is not triangular and changes g.
(b) Every GGV-minimal counterexample lands in the gap after a swap and a shear. Take GGV's Cor 5.21 representative: standard, with
  N(P) in the rectangle [0,ma]x[0,mb], (ma,mb)=st_(1,1)=en_(1,0), b>a (quoted, dictionary s.4). Rename f:=x, u:=y. Then
  d=deg_u P=mb, A=[u^(mb)]P has deg_f A=ma<mb=d (orientation I fails) and the max-f edge {(ma,j)} has top exponent
  mb>ma (orientation II HOLDS, with b=g). The shear u->u+cf^k (k large) keeps d, A, g but makes the max-f edge the
  single point (ma+kmb,0): both tests fail. So the neither class contains a triangular copy of every minimal
  counterexample, with the same u-height. Retired implication: "GGV Cor 7.9 bounds g for every composite u-degree
  pair" (true only when orientation I or II holds in the given triangular frame). It does not retire the GGV route:
  the neither case needs a triangular normalization theorem (a u-height-preserving version of Prop 4.7), which is the exact missing bridge.
(c) In-chart d=8 split. Orientation I: s.3 A5 (the (4,12) triple-root residual, deg P=32). Neither: deg alpha<=4,
  i.e. deg_f A<=8, the top u-edge of Pi is (4,j), j<=4, far below total degree 16; the top-degree vertices of Pi have
  u-coordinate <=3 and f-coordinate >=13. This is the new first gap, the natural target of Mechanism B.

## 5. Mechanism B (second approximate root at d=8): not run
Stopped at the checkpoint (Step 0 plus A). The neither case in s.4(c) is where B should start: A=c alpha^2 with
deg alpha<=4, the Faber leading relation psi^2=c g0^s (g0=h^2, deg h=4) at a root of alpha, second approximate root S
of P in u over C(f)[1/alpha] (ABH94 approximate-root irreducibility entry is available for the local branch).

## 6. Controls, line by line
- C*xC: J=-cs constant, but deg P=9=3 deg Q (n=1): fails the m,n>1 clause of A1; in x=u, y=f it is not in L^(1)
  (f^-1). Correct: GGV's gcd>2 must not apply to it.
- Leading-form model d=4, n=2 (g0=(W^2+c)^2, psi=W^2+c): here n|d, so A0 subtracts c'Q~^2 before any GGV step; the
  model's leading success is exactly the leading shadow of that subtraction. Subleading failing line: A0.
- Danielewski A^2->Y_(l+1) (review-luna): J(P,V)=P^l nonconstant: fails [P,Q] in K^x in A1. Fold (z^3+wz,w): J=3z^2+w,
  same line. Briancon: no mate, vacuous. RK maps: source not a polynomial plane, A1 undefined.
- 3D control (docs/control-normalization.md): GGV's (rho,sigma)-corner calculus and Def 4.3 live in K[x^(+-1/l),y];
  there is no three-variable en_(1,0)/Prop 5.20, so A1-A3 do not transfer; the planar input is GGV itself.

## 7. Literature, novelty, files
Collision check: docs/results-registry.md has no orientation/u-height corner entry; proof-graph R19_CORNER_GCD_CONSTRAINT
is OPEN for the RNS corner (u,v). s.3 identifies GGV's a with the u-height g under the orientation-I test; it is a direct
application of GGV Cor 7.9 and Thm 7.11, not new mathematics. Files: proof.md, step0_table.py, step0_table.log.
Next: (1) fresh review of A1 (orientation of en_(1,0)) and A5 (the face inequality); (2) decide whether the bb2 chart
forces or forbids deg alpha>=5 (if forbidden, orientation I is empty in chart and the whole d=8 cell is the neither
class); (3) Mechanism B on deg alpha<=4; (4) second reading of ABH94-T36 to settle G=17.

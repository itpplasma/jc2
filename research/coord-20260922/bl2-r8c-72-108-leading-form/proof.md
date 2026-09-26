# bl2-r8c-72-108-leading-form: the chart's (72,108) cell is GGHV22's DISCARDED case (9,27), not the open one

- CLAIM (Thm D, dictionary). Exact bb2 chart, E1 pole p1=2 for P, d=deg_u P=18, deg_u Q=27, (deg P,deg Q)=(72,108).
  Then l_(1,1)(P)=b f^54 u^18 and l_(1,1)(Q)=b' f^81 u^27 (monomials); [u^18]P=c phi^2, [u^27]Q=c' phi^3, deg phi=27;
  supp P lies in {(k,i)=(u-exp,f-exp): 0<=k<=18, i<=36+k}. With x=u, y=f, (P,Q) is a GGV17 (2,3)-pair in K[x,y]
  (Def 4.3), en_(1,0)(P)=st_(1,1)(P)=(18,54), so A0=(9,27); the swapped frame x=f is not an (m,n)-pair.
  Cor D. After f->f+lambda (GGV17 Prop 5.20) it is a standard (2,3)-pair with A0=(9,27): GGHV22 table row
  "(9,27) (2,3) 108", which GGHV22 s.4-5 DISCARD (Prop 4.1 -> Thm 5.1 -> Cor 5.7). It is NOT the open row
  "(8,28) *(3,2) 108" (its degree-72 member has top exponents (16,56), not (18,54); linear-frame invariant).
- STATUS: Thm D AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED (two engines). Cor D CONDITIONAL on (G1) below and on the
  unreviewed FA/16 s.1 combination (the cell's input). Quotes QUOTED-CHECKED by this reader only (primary PDFs).
- BASE: 0e45682c7cd22def94ad3639b283b066cdb3e710. CELL: FA/08 row 8c (b2), first in-chart cell d=18 (FA/16 s.3(b)).
- MECHANISM: E1-chart weight bookkeeping (lam=f^3u+f^-2 beta) pins the (1,1)- and (1,0)-leading data; these ARE
  GGV's corner data in the frame x=u, y=f (orientation I of bl1 A1, since deg_f A=54>18=d).
- DEPENDS-ON: E1 pole-degree transfer eq.(3) (IPWS); TD(iv) (IPWS); FA/16 s.1 combination (UNREVIEWED); GGV17
  Def 4.3, Prop 5.20; GGHV22 Thm 2.1, table p.3, Prop 4.1, Thm 5.1, Cor 5.7; [5]=arXiv:1708.07936 NOT available.
- CONTROLS (s.4): Morrow-shaped f^54u^18, f^81u^27 and t^2+u^3, t^3 pass all leading data, fail at J=const;
  C x C* / punctured plane (u^2,u^3+lam f/u) fail polynomiality and Def 4.3; Danielewski, fold cusp fail [P,Q] in K^x;
  Briancon has no Q; 3D control, RK maps have no plane Newton polygon (s.2(a) line 1).
- FIRST GAP: (G1) GGHV22 Prop 4.1's first line ("the corners ... are {(0,0),(1,0),(9,24),(9,27),(0,9)} x (m,n)")
  is imported from [5]'s tables, whose standing hypotheses (minimal pair? GGV17 Cor 5.21(2),(4)?) are unread.
  Our pair meets Cor 5.21(1),(3) (proved); (2) gcd=36=B and (4) the Succ window are not established.
- NON-CLAIMS: no exclusion is promoted; no JC2; chart universality OPEN; the FA/16 combination is not re-reviewed here.

## 1. Checkpoint (1): what GGHV22 says about (72,108) (arXiv:2204.14178v1, local sources/2204.14178v1.pdf)
Read via helpy_pdf text mode; "l." = line of the extracted page text; quotes verbatim.
- p.1 Abstract (l.9-17): "We list all the pairs (deg(P), deg(Q)) with max{deg(P), deg(Q)} < 125 for any hypothetical
  counterexample to the plane Jacobian Conjecture and discard them all, except the pair (72, 108) (and the symmetric
  pair (108, 72))".
- p.2 (l.13-16): "the remaining 5 cases satisfy (deg(P), deg(Q)) in {(56, 84), (66, 99), (72, 108), (80, 120)},
  where there are two cases with (deg(P), deg(Q)) = (72, 108)."
- p.2 (l.21-24): "In section 5 we use the systems of polynomial equations associated to a possible counterexample as
  in [3] in order to discard the case (deg(P), deg(Q)) = (66, 99) and one of the cases with (deg(P), deg(Q)) =
  (72, 108). For the other case with (deg(P), deg(Q)) = (72, 108) we couldn't solve the corresponding system of
  polynomial equations, thus it is left open."
- p.2 (l.39-40) Theorem 2.1: "If (P, Q) is a counterexample to the Jacobian Conjecture, then we have either
  max{deg(P), deg(Q)} >= 125, or (deg(P), deg(Q)) in {(72, 108), (108, 72)}."
- p.3 table (columns A0, (m,n), max deg, Discarded?), the two 108 rows: "(8, 28) *(3,2) 108 -" and
  "(9, 27) (2,3) 108 -". The meaning of "*" is not explained in the extracted text (colour legend "We highlight
  with red the cases that we consider solved" does not survive extraction).
- p.5 (l.17-20) Prop 4.1 (Case (9,27)): "If there is a counterexample to the Jacobian Conjecture in the case (9, 27),
  then there exist P, Q in L(1) with [P, Q] = x and N(P) = {(0, 0), (1, 1), (6, 16), (6, 18), (0, 18)},
  N(Q) = {(0, 0), (1, 0), (9, 24), (9, 27), (0, 27)}". Proof, l.21-22: "The corners of the polygons of P and Q are
  {(0, 0), (1, 0), (9, 24), (9, 27), (0, 9)} multiplied by (m, n) = (2, 3) respectively."
- p.14 Section 5 title "Systems of polynomial equations for (9, 24) and (9, 27)"; Thm 5.1 (l.7-10): no P,Q in K[x,y]
  with [P,Q]=x+g(y), en_(3,-1)(P)=st_(1,0)(P)=(6,16), st_(-1,1)(P)=en_(1,0)(P)=(6,18) and the Q analogues 3(3,8),3(3,9).
- p.20 (l.11-14) Cor 5.7: "There exist no P, Q in K[x, y] with [P, Q] = x and N(P) = {(0, 0), (1, 1), (6, 16),
  (6, 18), (0, 18)} N(Q) = {(0, 0), (1, 0), (9, 24), (9, 27), (0, 27)}" -- exactly Prop 4.1's output.
- p.10 (l.24-27) Prop 4.3 (Case (8,28)): reduction to [P,Q]=x^2 with N(P)={(0,0),(1,0),(8,14),(8,16)(,(0,8))},
  N(Q)={(0,0),(2,1),(12,21),(12,24)(,(0,12))}. The TOC (p.1) lists no section solving (8,28).
Reading: the discarded (72,108) case is A0=(9,27), (m,n)=(2,3) (Prop 4.1 + Cor 5.7); the open one is, by
elimination (table + TOC + s.5 title), A0=(8,28), (m,n)=(3,2). The paper never names the open case in one sentence;
this identification is by elimination, flagged as reader inference.
GGV17 (arXiv:1401.1784v3, literature/ggv-2017-shape.pdf) pdf p.15 l.17-22, Def 4.3 verbatim: "(m, n)-pair ... if
[P, Q] in K^x, v1,1(P)/v1,1(Q) = v1,0(P)/v1,0(Q) = m/n and v1,-1(en1,0(P)) < 0. An (m, n)-pair (P, Q) is called a
standard (m, n)-pair if P, Q in L(1) and v1,-1(st1,0(P)) < 0." CORRECTION to bb8 quotes.md Q3: its transcription
drops the en_(1,0) condition, prints "m/n < 0", and puts st where Def 4.3's (m,n)-pair clause has en.
pdf p.29 l.3-8, Prop 5.20: "For each (m, n)-pair (P, Q) in L(1), there exists an automorphism phi of L(1) such that
(phi(P), phi(Q)) is a standard (m, n)-pair with v1,1(phi(P)) = v1,1(P), v1,1(phi(Q)) = v1,1(Q) and
en1,0(phi(P)) = en1,0(P). ... Furthermore, if P, Q in L, then we can take phi in Aut(L)." Its proof (l.24): "phi(x) = x
and phi(y) = y + lambda". Cor 5.21 (l.27-33): standard, minimal (gcd v1,1 = B), st1,1(P) = en1,0(P), and
(-1,1) < SuccP(1,0), SuccQ(1,0) < (-1,0).

## 2. Checkpoint (2): Theorem D, the chart Newton polygon at d=18
Hypotheses (cell data): P,Q in C[f,u], J(P,Q) in C^x, exact bb2 chart with E1 pole a=2 for P, deg_u P=18,
deg_u Q=27 (TD(iv): Q already u-minimal), deg P=72, deg Q=108 (FA/16 s.1, unreviewed).
(a) Transfer eq. (3): P=sum_(j<=18) b_j(f) lam^j, lam=f^3u+f^-2 beta(f), deg beta<=4, b_j Laurent with top f-exponent
  <=2. Weights (i+k on f^i u^k): f^3u has weight 4, f^-2 beta weight <=2. Weight 74 (resp. 73) is reached only by
  f^56u^18 (resp. f^55u^18) from [f^2]b_18 (resp. [f^1]b_18) times (f^3u)^18: a beta factor costs >=2, and j<=17
  gives <=2+68=70. deg P=72 kills both coefficients, so b_18 has top f-exponent <=0. Weight 72 is then reached only
  by [f^0]b_18 (f^3u)^18=f^54u^18 (j=18 with a beta factor: <=0+68+2=70; j<=17: <=70).
  Hence l_(1,1)(P)=b f^54u^18, b=[f^0]b_18 !=0.
(b) Every monomial of P comes from [f^i]b_j (f^3u)^k (f^-2beta)^(j-k): f-exponent <=i+3k+2(j-k). For j<=17, i<=2:
  <=36+k; for j=18, i<=0: <=36+k. So supp P is in the pentagon (u,f): (0,0),(18,0),(18,54),(0,36) (plus the
  implicit i>=0); the bound 36+k is attained for generic data (check_leading.py). i=54 forces k=18: deg_f P=54 is
  attained only at (18,54), so the max-f edge in the frame x=f is the single point (54,18).
(c) Q: the Jacobian condition forces J(l_(1,1)P, l_(1,1)Q)=0 (Lemma S of bb7 s.4(i): w(P)+w(Q)>w1+w2). For the
  monomial F=x^al y^be, J(F,x^i y^j)=(al j-be i)x^(al+i-1)y^(be+j-1), distinct monomials for distinct (i,j) of one
  degree, so every (i,j) in l_(1,1)Q is proportional to (18,54): l_(1,1)Q=b' f^81u^27. No E1 pole of Q is used.
(d) u-leading coefficients: TD(iv) and bb7 s.2(i) q^18=cA^27: A=c phi^2, q=c' phi^3. The top monomial lies in
  the u^18 column, so deg A=54, deg phi=27, deg q=81.
(e) GGV frame x=u, y=f (J_(u,f)=-J, still in K^x). v_(1,1): 72/108=2/3; v_(1,0)=deg_u: 18/27=2/3. The max-x edge is
  {(18,j): [f^j]A!=0}, run upward counterclockwise: en_(1,0)(P)=(18,54), v_(1,-1)=-36<0. So (P,Q) is a GGV17
  (2,3)-pair in L=K[x,y] (Def 4.3). st_(1,1)(P)=en_(1,0)(P)=(18,54) (Cor 5.21(3)) by (a). A0=(1/2)(18,54)=(9,27);
  (1/3)en_(1,0)(Q)=(1/3)(27,81)=(9,27) agrees. Frame x=f, y=u: en_(1,0)(P)=(54,18), v_(1,-1)=36>0: not a pair.
(f) Prop 5.20: phi: f->f+lambda gives a standard (2,3)-pair with the same v_(1,1) and en_(1,0): row (9,27),(2,3),
  degrees (2*36,3*36)=(72,108). Byproduct (conditional only on Prop 5.20): standardness v_(1,-1)(st_(1,0))<0 means
  A(f-lambda) has order >=19 at 0, i.e. phi has a root of multiplicity >=10 -- a new necessary condition on the
  cell's leading coefficient. If GGHV Prop 4.1's corner list applies, st_(1,0)(P)=(18,48): phi=(f-tau)^24 * cubic.
(g) Compatibility with (1): YES with GGHV's discarded case (9,27) (all computed corners agree; GGHV's normal polygon
  2*{(0,0),(1,0),(9,24),(9,27),(0,9)} lies in the chart pentagon of (b): (0,18)<=36 and 18+2k<=36+k for k<=18).
  NO with the open case (8,28),(3,2) in the chart frame or any affine frame: its degree-72 member has
  l_(1,1)=x^16y^56 (2*(8,28)), ours has linear-factor multiplicities {18,54}; affine maps preserve the multiset
  of multiplicities of the linear factors of the top form. (Degree-preserving nonlinear frames: see G2 in s.5.)
## 3. Exact checks (independent of the hand proof)
check_leading.py: engine 1 builds P,Q from (3) with random rational b_j, beta (deg 4) in dict/Fraction arithmetic;
engine 2 re-expands b18 L^18+b17 L^17 in sympy. Logs run_seed{1,2,3}.log, each "ALL CHECKS PASSED": deg=72/108,
top (u,f)=[(18,54)]/[(27,81)], en10=(18,54)/(27,81), v1,-1(en10)=-36/-54, swapped v1,-1=+36/+54, A0=(9,27) from
P and from Q, P envelope max f-exp 36+k (k=0..18); GGHV rows: (9,27),(2,3)->(72,108), degree-72 top exps (18,54);
(8,28),(3,2)->(108,72), degree-72 top exps (16,56). Engine 2: deg 72, top [(18,54)]. The Q run assumes E1 pole 3
(envelope 55+k); s.2(c) does not need it. Oracle limits: generic random data test the envelope, not realisability.
## 4. Controls (line where each fails)
- L-J (Jacobian line). P0=f^54u^18, Q0=f^81u^27 satisfy s.2(a)-(g) verbatim (E1 pole 0, A=phi^2 with phi=f^27,
  en10=(18,54)) and J=0 (logged); GGHV/GGV need [P,Q] in K^x: fails at Def 4.3's first clause. The plane Morrow shape
  P=t^2+u^3, Q=t^3 has J=-9t^2u^2 (logged): same line. So the leading data alone exclude nothing; the Keller input
  enters only through GGHV s.5's systems.
- Graded C x C*: P0=u^2, Q0=u^3+lam f/u, J=-2lam (logged -14/3 at lam=7/3). Not in C[f,u] (s.2(a) needs polynomial
  S0); in GGV's frame en_(1,0)(P0)=(2,0), v_(1,-1)=2>0, so Def 4.3 fails. Punctured-plane C* x C pairs: same line.
- Danielewski A^2->Y_(l+1) (review-luna): J(P,V)=P^l nonconstant: fails [P,Q] in K^x (Def 4.3) and bb7 s.2(i).
- Fold cusp W=(z^3+wz,w): J=3z^2+w nonconstant: same line; also deg_u=3 prime (C_cop).
- Briancon (no mate): there is no Q, so no (m,n)-pair; fails at s.2(c).
- 3D control (docs/control-normalization.md) and RK maps: no two-variable Newton polygon / source not C[f,u]; fails at
  s.2(a) line 1. Nothing here is dimension-free: Def 4.3, Prop 5.20 and GGHV are plane statements.

## 5. The implication, the finite leading-form system, gaps
Decided (Thm D, AUTHOR-PROOF): FA/16's "first in-chart cell = the GGHV exceptional (open) pair" is wrong as a case
label: the degrees are (72,108), but the GGV corner is A0=(9,27), (m,n)=(2,3), GGHV22's DISCARDED row. The open row (8,28),(3,2) is incompatible with the
chart data in every affine frame (s.2(g)).
Leading-form system a realisation must solve (standard frame f->f+lambda; items S1-S3 use only Thm D and Def 4.3
/ Prop 5.20; S4 adds GGHV Prop 4.1, i.e. needs G1):
  S1 l_(1,1)(P)=b f^54u^18, l_(1,1)(Q)=b' f^81u^27, b,b' in C^x.
  S2 [u^18]P=c phi^2, [u^27]Q=c' phi^3, deg phi=27; ord_(f=0) phi>=10 (standardness: v_(1,-1)(st_(1,0)P)<0 and
     A=c phi^2 has even order >=19).
  S3 supp P in {i<=36+k, 0<=k<=18} (E1 envelope); supp Q in {i+k<=108}, top only at (27,81).
  S4 (under G1) GGHV normal polygon: N(P)=2*{(0,0),(1,0),(9,24),(9,27),(0,9)}, N(Q)=3*{same}, i.e. in (u,f):
     st_(1,0)(P)=(18,48) so phi=f^24*(cubic); the (-2,1)-edge form of P is c f^18(uf^2-alpha1)^18; deg_f P(f,0)=18,
     strictly below the chart envelope 36 (a concrete E1-coefficient cancellation, checkable in the b_j).
     GGHV22 Prop 4.1 maps this to Cor 5.7's data; Thm 5.1 (proved there) has no solution. (S4 transcribes the quoted
     edge y^9(xy^2-alpha1)^9 of (9,27),(0,9), squared for m=2.)
  Hence, under G1 and the FA/16 combination, the cell d=18, (72,108) is EMPTY (CONDITIONAL exclusion).
(G1) Prop 4.1 "in the case (9,27)" takes its corner list from [5] (GGHV, arXiv:1708.07936, sections 5-6), which is
  not in literature/. If [5]'s tables assume GGV17 Cor 5.21(2) (B-minimality, gcd v_(1,1)=B) the import does not
  apply to our pair (gcd 36, B unknown); if they assume only a standard (m,n)-pair with Cor 5.21(3)-(4), what is
  missing is (4): (-1,1)<Succ_P(1,0),Succ_Q(1,0)<(-1,0) for our pair. Neither is settled here. Note GGHV Thm 2.1 is
  stated for every counterexample, which suggests (but does not prove) that minimality is not needed.
(G2) "not the open case" is proved in affine frames; a degree-preserving non-affine automorphism relating a standard
  (9,27) frame to a standard (8,28) frame is not excluded here (no such map is known; it would change the top-form
  multiplicities of a degree-72 polynomial while keeping its degree).
Why the route can stop short (no-go shape): S1-S3 are realised by the J=0 pair f^54u^18, f^81u^27, so any exclusion
of the cell must use the Keller condition beyond leading forms; GGHV s.5's systems are exactly that input. The
dictionary itself is not the bottleneck: the (a,b)<->(u,v)/Pi translation that bb8 left OPEN is, for this cell,
the frame x=u, y=f (orientation I) up to f->f+lambda.
Retires (chart scope, on Thm D): "the in-chart (72,108) cell is the GGHV open case"; not the floor d>=18 or (b1).
Next: (1) obtain arXiv:1708.07936 and read the standing hypotheses of its s.5-6 tables (decides G1); or (2) re-derive
Prop 4.1's corner list for our pair from GGV17 Cor 7.4 / Thm 7.6 directly (uses S1-S3 as input); (3) fresh review of
Thm D and of this reading of GGHV22 (the open-case identification is by elimination).
## 6. Files
check_leading.py, run_seed{1,2,3}.log; primary texts: d8-g16-gghv-bound-low/sources/2204.14178v1.pdf,
literature/ggv-2017-shape.pdf. Registry grep for (9,27)/(18,54)/(18,27): no prior entry.

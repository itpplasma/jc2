# GGV's family restriction (m,n)=(2j+1,3j+1) replayed on the literal chart

14 September 2026 (Opus worker, packet ggv-family-literal-chart; escalation of
the Sonnet note `ggv-b16-translation-and-ode-sonnet-20260914.md`, commit
3a858ef, whose Part A Finding 2 failed review). Status: **AUTHOR PROOF at the
literal-chart scope**; reviewed 14 September (GPT Luna, max effort, own oracle
for the C4 control and the all-j Diophantine step; log in
`controller-uniform/reviews/ggv-family-opus.md`): CONDITIONAL-PASS with the
hypotheses now written into the terminal claim and before S5 (q>p, p not
dividing q, K = C, the audited corner and upper-face hypotheses); no gap inside
that scope; status after review PROVED HERE at the literal-chart scope, no
existence or nonexistence claim for the family. Original: every operation of
GGV's proof of the family theorem is replayed on the literal pair through
explicitly tracked coordinate changes whose effect on the chart data is
computed; no existential automorphism (Proposition 4.7, Corollary 5.21,
Corollary 7.13) is used. External input: GGV arXiv:1401.1784v3, Theorem 2.6,
Propositions 1.13, 3.7-3.10, Corollary 7.4, Propositions 8.1-8.3, all
QUOTED-CHECKED in the TeX (hash below) as universal statements over L^(1)
with the stated hypotheses. Repository input: the audited
`ggv-literal-chart-corner-theorem.md` (both its corner theorem and its
upper-face transport section; audit record in
`chris-wave-independent-reviews-20260913.md`, section
"ggv-literal-chart-corner-theorem.md", which lists the upper-face
reconstruction as PASS). Nothing here is promoted; JC2 and B!=16 stay OPEN.

```
TERMINAL CLAIM: for an actual polynomial Keller pair over K = C in the
  literal (alpha,beta)=(1,3) chart with p=4m, q=4n, q>p, p does not
  divide q, gcd(m,n)=1 (hence n>m>1), monic top forms
  (xy^3)^p,(xy^3)^q, rectangle, unique signed-strip endpoint and
  [x^p y^(3p-1)]P=0 (the hypotheses of the literal-chart corner theorem,
  including its audited corner and upper-face hypotheses (et1)-(et4)),
  there is j>=1 with (m,n)=(2j+1,3j+1) (repository order m<n), obtained by
  replaying GGV Section 8 on the literal pair through tracked changes of
  coordinates only.
ESTABLISHED: the literal-chart corner theorem at its scope (section 2 below);
  GGV's statements only as quoted-checked in the v3 TeX (section 1); the
  degree table as arithmetic (section 6).
FIRST GAP: none inside the replay (section 8). The first unsupported
  inference AFTER the result is unchanged from the literal-chart theorem:
  that the surviving family pairs (3,4),(5,7),(7,10),... cannot satisfy the
  full Keller identity. This note excludes nothing; it restricts (m,n).
FALSIFIER: a step of Section 8 that uses the Corollary 7.13 existential
  automorphism or minimality essentially (section 5 shows none does); a
  literal-chart pair shape outside the family surviving every replayed step
  (the control C4 with (m,n)=(2,3) dies at the first Keller-dependent step,
  section 9); a hostile control entering a perfect-power step without the
  Jacobian hypothesis visible (section 9: every such step is inside a quoted
  theorem whose hypothesis is [P,Q] in K^x and gcd(m,n)=1).
FORBIDDEN INFERENCES: "GGV proved it, so it holds for the literal chart";
  Corollary 7.13 or Proposition 4.7 used existentially; degree-gcd
  minimality identified with degree-sum minimality (never needed here: no
  step below uses minimality at all); the finite j table read as the family
  statement (the family statement is Proposition 8.3's Diophantine step,
  quoted and re-derived symbolically in section 6).
CHECK: check_ggv_family_literal_chart_opus.py (0.2 s, 51 PASS): (a) the
  all-j Diophantine claim; (b) the degree table j=1..8 from the top forms;
  (c) the Proposition 5.20 translation on the audited control C4 (corner,
  face, eigenform endpoint (3,9)) as a regression of the tracked step;
  (d) the flip, the target constants, phi_1, phi_a, phi_b on C4, each face
  formula of Propositions 8.1 and 8.3 recomputed from the definitions, and
  the Keller-dependent conclusions shown to fail on the non-Keller control.
```

## 1. Primary source, numbering, conventions

Source: GGV, arXiv:1401.1784v3, TeX `ggv-v3.tex`, SHA256
`b4908fd596d555c745b3bdce9613e64c056052d7237efc1419d9c24c0e6004d5` (the
hash frozen by the audited literal-chart note; re-verified). All theorem
environments share one counter per section; numbers below were recounted
from the TeX. The family theorem is **Theorem 8.12** (TeX line 6550), not
"Theorem 8.10" as the Sonnet note wrote (8.10 is a Proposition on
psi_1-images, label `P4`). The statements used, with labels:

- Remark 1.8 (`starting vs end`), Proposition 1.13 (`pr v de un conmutador`):
  v_(rho,sigma)([P,Q]) <= v(P)+v(Q)-(rho+sigma), equality iff the face
  bracket is nonzero.
- Proposition 2.1 (`P y Q alineados`), 2.3, 2.4 (aligned/non-aligned
  endpoints), Remark 2.5 (`F no es monomio`), **Theorem 2.6** (`central`):
  for P in L^(l), (rho,sigma) in V_>0 with v(P)>0 and [P,Q] in K^x, there is
  a (rho,sigma)-homogeneous F with v(F)=rho+sigma, [F,ell(P)]=ell(P), and
  st(F)~st(P) or st(F)=(1,1), en(F)~en(P) or en(F)=(1,1).
- Remark 3.1 (`a remark`), 3.2, Definition 3.4 (successor: first element of
  Dir(P) met counterclockwise after (rho,sigma)), Propositions 3.7, 3.8
  (consecutive directions and vertices), **3.9** (`pr ell por
  automorfismos`: for phi(x)=x, phi(y)=y+lambda x^(k/l) and (rho,sigma) with
  sigma/rho=k/l, rho>0: ell_(rho,sigma)(phi P)=phi(ell_(rho,sigma)P),
  ell_(-rho,-sigma) likewise, and ell_(rho1,sigma1)(phi P)=ell_(rho1,sigma1)(P)
  for all (rho,sigma)<(rho1,sigma1)<(-rho,-sigma)), **3.10** (chain rule
  [phi P,phi Q]=phi([P,Q])[phi x,phi y]).
- **Corollary 7.4** (`fracciones de F1`): m,n>1 coprime, P,Q in L^(l),
  [P,Q] in K^x, v_(1,1)(P)/v_(1,1)(Q)=v_(0,1)(P)/v_(0,1)(Q)=m/n,
  (rho0,sigma0) in Dir(P) with v>0, (1/m)st(P)=(1/n)st(Q)=(a/l,b), b<a/l,
  st(F)=(p/q)(a/l,b): then ell_(rho,sigma)(P)=R^(qm) for every direction
  between (rho~,sigma~) and (rho0,sigma0). No minimality, no standardness.
- **Proposition 8.1** (`phi1`), **8.2** (`esquina de 83`), **8.3** (`phi2`),
  Remark 8.4 (`lista`), Theorem 8.12: quoted in section 4.

Conventions (Section 1 of GGV): v_(rho,sigma)(P)=max(rho i+sigma j) over the
support; ell the face; Dir(P) the outward primitive normals of the edges;
st/en the first/last point of the face running counterclockwise along the
boundary of H(P), equivalently (rho,sigma) x (en-st)>0; for a direction in
V_>0, st maximizes i-j and en maximizes j-i. Intervals are ordered
counterclockwise. L^(1)=K[x,x^-1,y]; K=C.

## 2. Repository input (audited) and its exact content

`ggv-literal-chart-corner-theorem.md`, theorem (T) and its proof steps 1-4:
for the literal pair, tau=0, so the pair is standard in the original
depressed coordinates; A_p=y^(3p), B_q=y^(3q);
ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m)=R_0^m, ell_(4,-1)(Q)=R_0^n with
R_0:=x(xy^4-lambda_0)^3, lambda_0!=0 common to P and Q; the starting corner
A_0=(4,12), gamma=3, en_(4,-1)(F)=(3,9). Same note, section "PROVED HERE: the
remaining Corollary 7.13 face and its transport": ell_(-2,1)(P)=R_1^(4m),
ell_(-2,1)(Q)=R_1^(4n) with R_1:=y(xy^2-lambda_1), lambda_1!=0 common (the
face bracket ODE); the support lies in conv{(0,0),(m,0),(4m,12m),(0,4m)}
(n-scaled for Q); after adding constants c_P, c_Q so that the constant terms
are nonzero, Dir(P+c_P)=Dir(Q+c_Q)={(4,-1),(-2,1),(-1,0),(0,-1)}. That
section uses P(0,y) nonconstant from
`integral-characteristic-magnus-contact.md` section 2 (Q integral over
C[x,P]); the audit record lists the whole upper-face reconstruction as
PASS. Also from the literal note: m>1 (p does not divide q), n>m (q>p),
gcd(m,n)=1, v_(1,1)(P)=16m, v_(1,0)(P)=deg_x P=p=4m, and the same for Q with n.

Everything used below is in this list; in particular the successor condition
(-1,1)<Succ(1,0)<(-1,0), standardness and st_(1,1)=en_(1,0) (Corollary 5.21's
conditions) are available but, as section 5 shows, Section 8 never needs
them once (et1)-(et4) hold.

## 3. The replay: step ledger

Write P,Q for the literal pair after the target constants of section 2
(a tracked operation). "Tracked" means the map is explicit and the effect
on every face used later is computed, not asserted.

| step | operation | hypotheses used | holds for the literal pair by | changes coordinates? |
|---|---|---|---|---|
| S0 | Prop. 5.20 y-translation tau | Keller (m,n)-pair in L | literal note, proof step 1 | tau=0 (identity), tracked |
| S1 | Theorem 7.11, Props 6.1, 6.4 | standard (m,n)-pair | literal note, steps 2-3 | no |
| S2 | Cor. 7.2 upper face, constants c_P,c_Q | Keller, (4,-1) data, P(0,y) nonconstant | literal note, transport section | target constants, tracked |
| S3 | flip psi_1: x->y, y->-x | none (linear automorphism of L) | section 4.1 | yes, tracked: (i,j)->(j,i), sign (-1)^j |
| S4 | constants for (et4) | none | section 4.1 | target constants, tracked |
| S5 | Prop. 8.1 with phi_1: y->y+lambda_1 x^-2 | (et1)-(et4), ratios, m,n>1 coprime, [P,Q] in K^x | section 4.2 | yes, tracked (Prop. 3.9) |
| S6 | Prop. 8.3 with phi_a: y->y+lambda_0 x^-4, possibly phi_b: y->y+mu x^-3 | conclusions of 8.1, m/n!=1 | section 4.3 | yes, tracked (Prop. 3.9) |
| S7 | Prop. 8.2 (1)-(3) inside 8.3 | [P,Q] in K^x, endpoint data | universal, section 5 | no |
| S8 | alignment equation, integer solution | none | section 6 | no |

Steps S0-S2 are the audited note; S3-S8 are this note. The first step of
GGV's proof that could not be tracked does not exist: section 5.

## 4. Verification of the hypotheses of Propositions 8.1 and 8.3

### 4.1 The flipped pair (S3, S4) satisfies (et1)-(et4) and the ratio conditions

psi_1 in Aut(L) sends x^i y^j to (-1)^j x^j y^i. Hence v_(rho,sigma)(psi_1 P)
=v_(sigma,rho)(P), ell_(rho,sigma)(psi_1 P)=psi_1(ell_(sigma,rho)(P)), and
Dir(psi_1 P)={(sigma,rho):(rho,sigma) in Dir(P)}. With P_0:=psi_1(P),
Q_0:=psi_1(Q):

    (et1) Dir(P_0)=Dir(Q_0)={(-1,4),(1,-2),(0,-1),(-1,0)}   from section 2;
    (et2) ell_(-1,4)(P_0)=psi_1(x^m(xy^4-lambda_0)^(3m))=(y(x^4y-lambda_0)^3)^m=R_0'^m,
          R_0':=y(x^4y-lambda_0)^3, lambda_P=1; ell_(-1,4)(Q_0)=R_0'^n, lambda_Q=1;
    (et3) ell_(1,-2)(P_0)=psi_1((y(xy^2-lambda_1))^(4m))=((-x)(x^2y-lambda_1))^(4m)
          =R_1'^(4m), R_1':=x(x^2y-lambda_1) (even exponent kills the sign);
          ell_(1,-2)(Q_0)=R_1'^(4n);
    ratios: v_(1,1)(P_0)/v_(1,1)(Q_0)=16m/16n, v_(0,1)(P_0)/v_(0,1)(Q_0)
          =v_(1,0)(P)/v_(1,0)(Q)=4m/4n=m/n;
    [P_0,Q_0]=psi_1([P,Q])[y,-x]=kappa   (Prop. 3.10; [y,-x]=1).

(et4): (0,0) in Supp of P_0, Q_0, phi_1(P_0), phi_1(Q_0). Adding c to P_0
adds c to phi_1(P_0); at most two values of c make either constant term
vanish, so a c exists; likewise for Q_0. Constants leave every face of
positive weight and the Jacobian unchanged (GGV state this after (et4);
(0,0) is in the convex hull but on neither face line). Tracked. These are
exactly the hypotheses stated before Proposition 8.1 ("Let phi_1 ... we can
assume (et4)") and in Remark 8.4 ("an (m,n)-pair satisfying (et1)-(et4)"):
the phrase "(m,n)-pair" there is used loosely (P_0 has
v_(1,-1)(en_(1,0)P_0)=8m>0, so it is not an (m,n)-pair in Definition 4.3),
but section 5 shows that the proofs use only the displayed ratio conditions,
m,n>1 coprime, [P_0,Q_0] in K^x, and (et1)-(et4).

### 4.2 Proposition 8.1 (S5), quoted

Hypotheses in force before S5 (made explicit at integration, from the review):
q>p and p does not divide q give n>m>1 and m/n != 1; K = C; (et1)-(et4) and the
ratio conditions hold for the flipped pair by section 4.1; [P,Q] in K^x. Nothing
below uses gcd(m,n)=1 alone.

> Proposition 8.1. The elements P_1:=phi_1(P_0), Q_1:=phi_1(Q_0) of L^(1),
> phi_1(x)=x, phi_1(y)=y+lambda_1 x^-2, satisfy: (1)
> Dir(P_1)=Dir(Q_1)={(-1,4),(-1,2),(0,-1),(1,-3)}; (2)
> ell_(-1,4)(P_1)=ell_(-1,4)(P_0), ell_(-1,4)(Q_1)=ell_(-1,4)(Q_0),
> v_(1,-3)(P_1)=0, v_(1,-3)(Q_1)=0; (3) v_(1,1)(P_1)=v_(1,1)(P_0),
> v_(1,1)(Q_1)=v_(1,1)(Q_0), [P_1,Q_1] in K^x.

Its proof (TeX 5211-5318) invokes, in order: Prop. 3.10 (Jacobian), Prop.
3.9 (faces strictly between (1,-2) and (-1,2) unchanged, so ell_(0,1),
ell_(1,1), ell_(-1,4) unchanged; (ecua1)), (et1) (so (-1,4) is the only
direction of P_0 in ](1,-2),(-1,2)[; (ecua2)), the computation
st_(-1,4)(P_1)=(12m,4m), en_(-1,4)(P_1)=(0,m) from R_0'^m ((ecua3)), Prop.
3.7 with (et1) (ell_(-1,2)(P_0)=mu y^m because (-1,4),(-1,0) are consecutive
directions and en_(-1,4)(P_0)=(0,m)), Prop. 3.9 for
ell_(-1,2)(P_1)=mu(y+lambda_1x^-2)^m ((ecua4)), (et4) for (0,0) in
Supp(ell_(0,-1)(P_1)), Prop. 3.8, and then, for
Pred_(P_1)(-1,4) not in ](1,-3),(1,-2)[: Corollary 7.4 with
(rho_0,sigma_0)=(-1,4), l=1, (a,b)=(12,4), whose hypotheses are m,n>1
coprime, [P_1,Q_1] in K^x, the v_(1,1) and v_(0,1) ratios (both preserved by
phi_1, section 4.1), (-1,4) in Dir(P_1) with v_(-1,4)(P_1)=4m>0,
(1/m)st_(-1,4)(P_1)=(1/n)st_(-1,4)(Q_1)=(12,4), b=4<a=12, and
st_(-1,4)(F_1)=(9,3)=(3/4)(12,4), the last proved in GGV's endnote from
Theorem 2.6(2),(3) and Remark 2.5 (F_1 not a monomial since
ell_(-1,4)(P_1) is not and rho+sigma=3!=0); then Remark 1.8 twice. Every
hypothesis is verified above for the literal pair; the proof uses neither
minimality nor standardness nor Corollary 5.21. The map phi_1 is the only
coordinate change and Prop. 3.9 computes its effect on every face used.

### 4.3 Proposition 8.3 (S6), quoted

> Proposition 8.3. Let P,Q in L^(1) with v_(1,1)(P)/v_(1,1)(Q)=m/n!=1, m,n
> coprime. Assume lambda,lambda_P,lambda_Q in K^x with R:=y(x^4y-lambda)^3,
> ell_(-1,4)(P)=lambda_P R^m, ell_(-1,4)(Q)=lambda_Q R^n, [P,Q] in K^x,
> v_(1,-3)(P)=v_(1,-3)(Q)=0 and Succ_P(1,-3)=Succ_Q(1,-3)=(-1,4). Then there
> is mu in K such that for phi(x)=x, phi(y)=y+lambda x^-4+mu x^-3 the images
> P~,Q~ satisfy ell_(-1,4)(P~)=lambda_P x^(8m)y^(3m)(x^4y+lambda)^m,
> (1/m)en_(-1,4)(P~)=(8,3), v_(1,1)(P~)=v_(1,1)(P), v_(1,-3)(P~)=0 (same for
> Q~ with n), Succ_P~(-1,4)=Succ_Q~(-1,4)=:(rho,sigma), [P~,Q~] in K^x,
> en_(rho,sigma)(P~) not aligned with en_(rho,sigma)(Q~),
> {en_(rho,sigma)(P~),en_(rho,sigma)(Q~)}={(-1,0),(2,1)},
> st_(rho,sigma)(P~)=m(8,3), st_(rho,sigma)(Q~)=n(8,3), and there is j in N
> with (rho,sigma)=(-3j-1,8j+3) and: if en_(rho,sigma)(P~)=(-1,0) then
> m=3j+1, n=2j+1; if en_(rho,sigma)(Q~)=(-1,0) then m=2j+1, n=3j+1.

Hypotheses for (P_1,Q_1): the ratio m/n!=1 since n>m; ell_(-1,4)(P_1)=R_0'^m
with lambda=lambda_0 (8.1(2)); [P_1,Q_1] in K^x (8.1(3));
v_(1,-3)(P_1)=v_(1,-3)(Q_1)=0 (8.1(2)); Succ_(P_1)(1,-3)=(-1,4): from
8.1(1), running counterclockwise from (1,-3) (angle -71.6 deg) the next
element of {(-1,4),(-1,2),(0,-1),(1,-3)} is (-1,4) (104 deg), before (-1,2)
(116.6 deg) and (0,-1) (270 deg); same for Q_1. All verified. The
coordinate changes are phi_a and, in the case (eqq16), phi_b with mu the
root of the (-1,3)-face polynomial of phi_a(P_1) supplied by 8.2(3): both
explicit in the data of the pair, both (rho,sigma)-homogeneous, effects
computed in the proof by Prop. 3.9 ((eqq25), (eqq26), (eqq27)). Tracked.

## 5. No step needs minimality, standardness or an existential automorphism

The word "minimal" occurs in Section 8 once (TeX 5007, the sentence
introducing (P_0,Q_0)) and in no proof. Proposition 8.2 is stated for
arbitrary P,Q in L^(1) with [P,Q] in K^x, a>b, m!=n, gcd(m,n)=1 and the
endpoint hypothesis; its proof uses Props 1.13, 2.3, 2.4, 3.7, Remarks 1.8,
3.1, 3.2, Theorem 2.6, Prop. 3.10, and in part (3) an automorphism
phi(y)=y+mu x^-3 inside a proof by contradiction (to show the cubic r has no
simple factor); that automorphism acts on the hypothetical pair inside a
universal theorem, not on ours, and its effect is computed there. Theorem
2.6 and Corollary 7.4 are stated for L^(l) pairs with [P,Q] in K^x and the
ratio hypotheses. Proposition 8.1 uses (et1)-(et4) and Corollary 7.4 (section
4.2). Proposition 8.3 uses 8.1's conclusions and 8.2 (section 4.3). Hence the
chain (et1)-(et4) => Proposition 8.3's conclusion is a universal implication,
and (et1)-(et4) are supplied for the literal pair by the audited note plus
S3, S4. The existential Corollary 7.13 is bypassed exactly as the audited
note bypassed it for the corner: it is the *shape* (et1)-(et3), proved for
the literal pair by tracked operations, that Section 8 consumes. This
answers the Sonnet note's Finding 2: the inference it named as unsupported
("the literal pair satisfies Corollary 5.21's normalization") is supplied by
the audited note, and Section 8 does not even need it beyond (et1)-(et4).

## 6. The conclusion, the order, and the all-j argument

Proposition 8.3 attaches m to P through v_(1,1)(P)/v_(1,1)(Q)=m/n. In the
literal chart deg P=16m<16n=deg Q. The first alternative
(en_(rho,sigma)(P~)=(-1,0)) gives m=3j+1>2j+1=n, impossible; hence
en_(rho,sigma)(Q~)=(-1,0) and

    (m,n)=(2j+1,3j+1), j in N.                                   (F)

The Diophantine step, re-derived: the common successor direction gives
dir(m(8,3)-en(P~))=dir(n(8,3)-en(Q~)) (Remark 3.2); with en(P~)=(2,1),
en(Q~)=(-1,0) this is (8m-2)(3n)-(3m-1)(8n+1)=0, i.e. 2(n-1)=3(m-1); as
gcd(2,3)=1, m-1=2j, n-1=3j; j>=1 because m>1. (The other alignment,
(8m+1)(3n-1)=3m(8n-2), is 3(n-1)=2(m-1).) Checker D1 verifies both
identities symbolically and dir((3j+1)(8,3)-(-1,0))=(-3j-1,8j+3) for
j=1..8 from GGV's (val).

All-j membership test (the reviewer's repair of Sonnet A.4): (m,n) with
1<m<n lies in (F) iff 3m-2n=1. Proof: on (F), 3(2j+1)-2(3j+1)=1; conversely
3m-2n=1 forces m odd, m=2j+1, and then n=(3m-1)/2=3j+1. For (3,5):
3*3-2*5=-1!=1, so (3,5) is not in the family for any j; (3,4): 9-8=1 is.
No finite table is involved.

Smallest members, chart degrees (16m,16n), status:

| j | (m,n) | deg P, deg Q | literature | repository |
|---|---|---|---|---|
| 1 | (3,4) | 48, 64 | excluded, GGHV 2022 Thm 2.1 (max<125), via GGV 2013 sec. 3.5, Moh, Heitmann | excluded, `m3-weighted-collapse-and-pole-endgame.md`, audited, CONDITIONAL on inherited inputs |
| 2 | (5,7) | 80, 112 | excluded, GGHV 2022 Thm 2.1, via GGV 2013 sec. 3.5 | open |
| 3 | (7,10) | 112, 160 | open (max>=125) | open |
| 4 | (9,13) | 144, 208 | open | open |
| 5 | (11,16) | 176, 256 | open | open |

(j=6,7,8: (13,19),(15,22),(17,25) with degrees (208,304),(240,352),
(272,400).) The GGHV 2022 entries are QUOTED from
`literature-calibration-20260913.md` section 9 (Theorem 2.1 and the table
rows "(4,12),(3,4),64" and "(4,12),(5,7),112"), confirmed by the Luna
review of the Sonnet note; they are literature exclusions, not repository
results. The repository's (3,5) exclusion (same note, CONDITIONAL) is not
a family member: by (F) it is no longer needed for the gcd=16 milestone,
though it stands as a result. The uniform (2,n) exclusion (H1, audited) is
consistent: m=2j+1 is odd, so m=2 never occurs in (F).

Consequence if integrated (controller's decision, not claimed here): R5 at
d=4 with the bridge lemma needs only the family (F), i.e. m=3 only at n=4,
then m=5 at n=7, m=7 at n=10, ...; "m=3 for all n" is no longer the route
to B>20, and the T10/H2(i) scope can be narrowed to (F) once this note is
reviewed.

## 7. What the theorem does and does not say

Proved (author proof): for the literal Keller pair of the terminal claim,
(m,n) is in (F), and moreover the tracked pair (P~,Q~)=phi(phi_1(psi_1(P+c_P)))
etc. has all the data of Remark 8.4 (items (1)-(9) with the roles of P and
Q as in the second alternative). Not proved: existence or nonexistence of
any family member; nothing about alpha>1 charts or other corners; nothing
about pairs outside the literal-chart hypotheses (a counterexample not
normalized to this chart is the bridge lemma's business, R6). No claim about
GGV's degree-reduction P_6,Q_6 (Propositions 8.7-8.11) is made; those steps
were not replayed and are not needed for (F). Their replay would be the
next tracked item if the ODE (3.8) route is pursued.

## 8. First gap

Inside the replay: none. Every step S0-S8 is either the audited note (S0-S2)
or a quoted universal statement whose hypotheses are verified in section 4
with an explicit coordinate change (S3-S6) or none (S7, S8).

Assumptions a hostile referee should re-check, in order of load: (i) the
audited transport section's use of P(0,y) nonconstant (integrality, section
2 of `integral-characteristic-magnus-contact.md`) to exclude eta=(-3,1);
GGV exclude the same case by van den Essen Theorem 10.2.6 in the proof of
Corollary 7.13, so a second route exists but was not audited here; (ii)
the reading of Corollary 7.4's proof ("mimic Corollary 7.2") as using only
the displayed hypotheses, checked by reading Corollary 7.2's proof (TeX
4110-4190: Theorem 2.6, Prop. 7.1 with T_0=G_0,G_1,Q, Prop. 2.1(2b)), which
uses algebraic closure for gamma^(qm)=gamma_2 (K=C, fine); (iii) GGV's
endnote for st_(-1,4)(F_1)=(9,3), re-derived in section 4.2.

The first unsupported inference AFTER the result: that an actual Keller pair
with (m,n) in (F) at d=4 cannot exist. Unchanged from the literal-chart note.

## 9. Controls

- Abhyankar weight-(1,0) control C=x^2y(y+1)^3, D=xy(y+1), [C,D]=C (checker
  E1): does not enter. Every perfect-power step used (Corollary 7.4:
  ell=R^(4m); Prop. 8.2(3): r a cube; Prop. 2.1 alignment) is a quoted
  theorem whose hypothesis is [P,Q] in K^x with the ratio conditions and
  gcd(m,n)=1; the control has nonconstant Jacobian and its (1,0)-face has
  multiplicities (2,1,3), no perfect power, so it shows the hypothesis is
  needed, and it is visibly used.
- Automorphisms P=x+y^n, Q=y+P^k and the dictionary's shear y->y+x (checker
  E2: on C4, deg_x P jumps 8->32 and [x^8]P changes): the relevant control.
  The argument applies only psi_1 (support reflected, faces mapped face to
  face) and (rho,sigma)-homogeneous Laurent maps y->y+lambda x^k, whose
  effect on every face is Prop. 3.9; no untracked automorphism is applied.
- C4 (the audited full-shape non-Keller control, (m,n)=(2,3), not in (F)):
  passes S3, S4 and every Jacobian-independent face formula of S5, S6 (checker
  C1-C3, C5, C6), and dies at the first Keller-dependent conclusion:
  v_(1,-3)(P_1)=4, v_(1,-3)(Q_1)=6 instead of 0, with Pred_(P_1)(-1,4)=(2,-5)
  in the interval ](1,-3),(1,-2)[ that Corollary 7.4 forbids (checker C4).
  So a non-family shape does not survive the replay, and the replay's
  Keller dependence sits exactly where GGV put it.
- Jacobian-zero composition controls (P=h^a, Q=h^b): [P,Q]=0 violates the
  hypothesis of every quoted statement; do not enter.
- Completion control f+alpha w, max's finite-row family, the (32,48)
  near-Keller control, the extreme-row control: row-system controls of
  R4/R5; no row system is used here; do not enter.
- The Sonnet note's finite "j up to 10^4" check is replaced by the closed
  form 3m-2n=1 (section 6).

## 10. Checker

`check_ggv_family_literal_chart_opus.py`: exact Laurent-polynomial
arithmetic on supports (Fractions), convex hull by monotone chain, Dir as
outward edge normals, st/en by the cross-product rule of GGV Remark 1.7,
successor/predecessor by counterclockwise angle (convention checked on the
Proposition 8.1(1) polygon, C7); SymPy for the symbolic
identities and the eigenform. 51 checks, all PASS, 0.2 s. Predictions were
written in the header before the run. One prediction was wrong: the
auxiliary value en_(-1,3)(x^-1(z-mu)h(z)) was predicted (5,2); the
definition gives (-1,0) (st=(8,3)); the load-bearing value
en_(-1,3)(phi_b R)=(2,1) held. The slip is recorded in the header and the
assertion states the definitional value. All other results matched the
predictions, including the two Keller-dependent failures on C4.

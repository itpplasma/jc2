# Row 8c (b1), h_N=19 nodal normal form: the Suzuki pencil g o F

| card | |
|---|---|
| CLAIM | (E) For every Keller F on the original plane with F\|L0=(u^2,u^3+eta u), eta!=0, the fibrewise Euler/Suzuki formula of G=g o F=fH is *identical* to the global etale count int_{S_F}(d-#F^-1) dchi=d-1; per fibre: chi(G_gen)=-d-delta_gen, chi(G_0)=chi(V(H))-1=-delta_0, chi(G_t1)=-delta_t1. (K) Non-count input: S_F meets both rational fibres C_0=C=F(L0) and C_t1={g=4eta^3/27}. Hence (checkpoint identity) chi(V(H))=1-delta_0 with delta_0>=1 when C is not a component of S_F, i.e. chi(V(H))<=0. No contradiction: h_N=19 stays OPEN |
| STATUS | E, K: AUTHOR-PROOF (short; K quotes Jelonek's C-uniruledness of S_F). Exact identities E1-E6 EXACT-COMPUTATION-SCOPED on two engines (sympy check.py 12 PASS; Sage check_sage.sage 26 PASS incl. Zariski-van Kampen pi_1=Z). h_N=19 exclusion OPEN |
| BASE | befbc3aa (git fetch: origin unchanged) |
| CELL | FA/08 row 8c, sub-cell (b1): NQ/TD on C[f,u], L0={f=0}; Prop U normal form, uniform over h_N in {19,21,22,24,25,26,28} |
| MECHANISM | compare source pencil G=fH with target pencil g (Suzuki/Fubini), then a Kummer/units argument on the two rational g-fibres |
| DEPENDS | bm1 Props U, N(i)-(iii) (AUTHOR-PROOF, reviewed in FA/19 item 51); Jelonek: each component of S_F is the image of a nonconstant polynomial map A^1->A^2 (quoted, not re-read here); Zariski-van Kampen (checked in Sage, S6) |
| CONTROL (a) C x C* (u^2,u^3+lam f/u) | fails at U (eta=0, a cusp); its nodal twin (a') (u^2,u^3+eta u+lam f/u) passes E0-E3 and K's conclusion, fails at line E0 "chi(source)=1" (chi=0) and at "H in C[f,u]" (E4) |
| CONTROL (b) formal h19 pair | fails at line E0: G=fH is not a polynomial on C^2 (H in C[[f]][u] only), so no fibres, no Fubini |
| CONTROL (c) Morrow J=0 | fails at E0 "F quasi-finite etale" and at K3 (local iso gives reducedness) |
| CONTROL (d) fold W | realised with the nodal line as F_S=(u^2+f,u^3+(eta+3f/2)u) (E5): H polynomial, d=3, S_F empty, so K's conclusion fails; first failing line K2 "F^-1(U)->U is a covering" (branched on f=-2eta/3) |
| CONTROL (e) 3D (docs/control-normalization.md) | fails at the divisor step E0 (F(L0) has codim 2, no pencil g with g o F=fH), and K1 (a unit on a C-uniruled surface is only constant on the rulings) |
| Danielewski / Briancon / RK | Danielewski A^2->Y_(l+1): target not A^2, K3 (pi_1 of the target complement) has no analogue; Briancon: no mate Q, no F; RK: source not A^2, K1 (Jelonek uniruledness) unavailable |
| FIRST GAP | the residual case S_F meets C: turn "C cap S_F != empty, chi(V(H))=1-delta_0<=0, H in C[f,u]" into a contradiction. Model (a') realises every fibre identity with S_F cap C = {gamma(0)}, delta_0=2; only polynomiality of H / source A^2 separate it |

## 0. Setup

F=(P,Q), J(P,Q)=kappa in C*, F|L0=gamma(u)=(u^2,u^3+eta u), eta!=0 (Prop U, bm1). g=y^2-x(x+eta)^2, C=V(g)=F(L0) (E1).
Target pencil g: critical values 0 and t1=4eta^3/27 (E2); g-t1=y^2-(x+eta/3)^2(x+4eta/3) (E3); every fibre g=t is
irreducible, also over C (y^2-k(x) with k a cubic having a simple root; E3b checks t=0,t1 over Q(eta)). chi(C_t)=-1 for t!=0,t1 (smooth, genus 1,
one place at infinity), chi(C_0)=chi(C_t1)=0 (nodal rational, one place). Only C_0, C_t1 are images of A^1.
G=g o F=fH, H in C[f,u], H(0,u)=-kappa(u^2+eta), L0 cap V(H)={(0,u+),(0,u-)} transverse (bm1 N(ii),(iii)); d>=2 (N(i)).
n(y)=#F^-1(y), d=generic degree, S_F=nonproperness set, a curve (F is not an automorphism, bm1 U(b)).

Fact Z (n<d exactly on S_F). If y not in S_F then n(y)=d. If y in S_F then n(y)<=d-1. Proof: let Fbar: Xbar->A^2 be
the normalisation of A^2 in C(f,u); Fbar is finite of degree d, A^2 is an open subset of Xbar (ZMT) and
S_F=Fbar(Xbar-A^2). Over a normal base the local degrees in a fibre sum to d and each is >=1, and each is 1 at an
etale point of A^2. So n(y)=d iff the fibre of Fbar misses Xbar-A^2 iff y not in S_F. QED

## 1. Theorem E (the pencil identity)

Put delta(t)=int_{C_t}(d-n) dchi (a finite sum over C_t cap S_F unless C_t is a component of S_F).

E0. F is etale and quasi-finite, so G_t=G^-1(t)=F^-1(C_t) and chi(G_t)=int_{C_t} n dchi=d chi(C_t)-delta(t).
Hence chi(G_t)=-d-delta(t) for t!=0,t1, chi(G_t1)=-delta(t1), and
chi(G_0)=chi(L0)+chi(V(H))-#(L0 cap V(H))=chi(V(H))-1=-delta(0).
E-sum. Fubini for chi over the base (Suzuki's formula for G is exactly this) gives
1=chi(A^2)=int_t chi(G_t) dchi(t)=d int_t chi(C_t) dchi(t)-int_{A^2}(d-n) dchi=d-int_{S_F}(d-n) dchi,
using Suzuki for g (int chi(C_t) dchi=(-1)(-1)+0+0=1). So Suzuki for G <=> int_{S_F}(d-n)dchi=d-1 <=>
delta(0)+delta(t1)-delta_gen+sum_{t in A}(delta(t)-delta_gen)=d-1 (A=other t with delta(t)!=delta_gen). QED

Consequence (retirement). The Euler/Suzuki formula of the source pencil g o F carries no information beyond the
global etale count of F (Fubini of the constructible function n over g). It is an instance of the reviewed
"counting alone" retirement, now proved as an identity. Every constraint must come from elsewhere.

## 2. Proposition K (non-count input): S_F meets C and C_t1

K. Let F be any Keller map of A^2 with d>=2 (no h_N input is used). Then S_F cap C_0 != empty and S_F cap C_t1 != empty.

Proof. Suppose S_F cap C_s = empty for one s in {0,t1}; let s' be the other value.
K1 (non-count: units on polynomial curves). Let Z be a component of S_F, Z=phi(A^1) with phi polynomial (Jelonek).
  g-s is nowhere 0 on Z, so (g-s) o phi is a nowhere-vanishing
  polynomial, hence a constant c!=0. So Z lies in the fibre C_{s+c}, which is irreducible, so Z=C_{s+c}. It is the
  image of A^1, hence rational, hence s+c=s'. Thus S_F is contained in C_s'.
K2. F is finite over A^2-S_F, which contains U=A^2-C_s'; being etale, F^-1(U)->U is a d-sheeted covering space.
  F^-1(U)=A^2-G^-1(s') is connected.
K3 (non-count: topology of the target). pi_1(U)=Z, generated by a meridian of C_s' (Zariski-van Kampen for the
  finite projection to x: discriminant points are the simple root (half-twist: a=b) and the double root (full twist),
  so pi_1=<a,b|a=b>=Z; Sage S6 confirms for both fibres at eta=2, and x->c^2x, y->c^3y moves eta to any value).
  A connected d-sheeted cover corresponds to the unique index-d subgroup dZ, so F_* pi_1(F^-1 U) = dZ.
K4. The winding number of G-s' along a loop c in F^-1(U) equals the class of F o c in pi_1(U)=Z (g-s' vanishes to
  order one on C_s'). All of them are divisible by d, so d log(G-s')/d has integral periods and G-s' has a
  holomorphic d-th root w on F^-1(U).
K5. |w|=|G-s'|^(1/d) is locally bounded, so w extends holomorphically to C^2 (Riemann extension); polynomial growth
  makes w a polynomial. So G-s'=w^d with w nonconstant (G is not constant) and V(w) != empty.
K6 (non-count: etaleness gives reducedness). g-s' is reduced and F is a local analytic isomorphism, so
  G-s'=(g-s') o F is reduced. With d>=2, w^d is not reduced along V(w). Contradiction. QED

Remark. K is the Galois (abelian pi_1) mechanism of Campbell 1973 and of the repo's zero-excess theorem
(registry line 182), specialised to the two rational fibres; K is not claimed as a new principle. What is new here
is its use as the non-count input of the pencil comparison, which forces the residual case below.
The sheet analysis of the case S_F cap C = empty (every component of F^-1(C) an embedded coordinate line, sigma a
single d-cycle, d<=4, via "f is a unit on sheets missing L0") was done first; K makes that case empty.

## 3. First checkpoint for h_N=19 (normal form, all three twig triples)

Combining E and K (C=C_0):
(I19) chi(V(H)) = 1 - delta(0), delta(0) = int_C (d-n) dchi, and
  - if C is not a component of S_F: delta(0)=sum_{y in C cap S_F}(d-n(y)) >= #(C cap S_F) >= 1, so chi(V(H)) <= 0;
  - delta(t1)>=1 likewise if C_t1 is not a component of S_F;
  - delta(0)+delta(t1)-delta_gen+sum_A(delta(t)-delta_gen) = d-1, chi(G_gen) = -d-delta_gen.
Decision: (I19) is consistent. It does not contradict, and none of the h19 support data enters it (identical for
all three triples and all seven open h_N). So h_N=19 is not excluded by this route.

## 4. No-go model and the failing line

Model (a'): X=C_f x C*_u, F=(u^2, u^3+eta u+lam f/u). Exact (E4, S4): J=-2lam constant, F|L0=gamma (nodal, eta!=0),
g o F=fH with H=2lam(u^2+eta)+lam^2 f/u^2, H(0,u)=-kappa(u^2+eta) for kappa=-2lam. Fibres: u=+-sqrt(x),
f=u(y-u^3-eta u)/lam (E6), so d=2, S_F={x=0}, n=0 on S_F, S_F cap C={gamma(0)}, delta(0)=2.
It realises E0 (with chi(X)=0: 0=2-int_{S_F}2 dchi=2-2), K's conclusion, and the node structure N(i)-(iii).
Failing lines: E-sum's "chi(source)=1" and "H in C[f,u]" (H has a pole along u=0, which is where L0 misses X).
So any argument that uses only the fibre Euler data of g o F, the node germs, and "S_F meets C" is realised by (a');
the retained inputs that (a') violates are exactly polynomiality of H on the whole plane and chi(A^2)=1.
Control (d) F_S (E5): J=eta+3f/2, H_S polynomial, F_S=(X,-u^3/2+(eta+3X/2)u) after (f,u)->(u^2+f,u), finite of
degree 3 with S_F empty: it violates K's conclusion, as it must, first at K2 (a branched, not an unramified, cover).

Retired implication (NG-E): "Suzuki/Euler for the pencil g o F, plus per-fibre defect counts, excludes the nodal
normal form." Theorem E proves it equivalent to the global etale count, and (a') realises it.
Not retired: K-type (units + pi_1 + reducedness) inputs applied to V(H) and to the curves of S_F through C.

## 5. First gap and next checkpoint

Gap: the residual case C cap S_F != empty. Needed: a non-count reason why a polynomial curve Z of S_F (one place,
Jelonek) cannot meet C=F(L0) at a point y with n(y)<=d-1 while V(H) is a polynomial curve with chi(V(H))=1-delta(0)
meeting L0 exactly at (0,u+-).
Next checkpoint: at a point y in C cap S_F, the missing preimages are places at infinity of V(H) (bm1 N(iv)); run the
K-argument on U=A^2-(C cup S_F) (pi_1 is then generally nonabelian) and test whether the h19 supports force
pi_1(A^2-(C cup S_F)) abelian (then K's Kummer step closes the case).

## Files and replay (all under timeout 120)
- check.py (sympy, symbolic eta, lam): E1-E6, log check.log, 12 PASS.
- check_sage.sage (Sage, independent path: random rational eta, lam, Sage resultant/factor, Laurent field,
  Zariski-van Kampen S6): log check_sage.log, 26 PASS.

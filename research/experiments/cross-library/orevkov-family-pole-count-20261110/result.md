# The pole-count test on Orevkov's one-dicritical family

2026-11-10. Read base: `52c595df5`. Author-only; no independent review.
Computation: `family.py` (exact integer arithmetic; `python3 family.py 60`,
14 s) and `pencil_A.py`. Source: Orevkov, *Counter-examples to the "Jacobian Conjecture at
Infinity"* (`jci-e.pdf`), section 2.4, equations (8)-(16) and Figs. 4-6, read
from rendered pages 11-13; section 4.1 and Figs. 17, 20 for the calibration.

Question (PLAN section 5, flatness control, section 8 there): does the
pole-count argument that excludes Orevkov's (600,90) example also exclude
other members of his family, in particular Moh's hard case (48,64)?

**Verdict.**
1. (48,64): the test is SILENT. The natural pencil has rational level curves,
   on which P and Q would be polynomials of degrees 3 and 2 in a fibre
   coordinate. No contradiction arises.
2. Orevkov's example lies in an infinite series, degrees (30(7R-1), 30R) for
   R>=2 (his example is R=3). All members share his elliptic pencil, and the
   reviewed argument excludes every one of them (Proposition B, author-only).
   I found no source that excludes the members with R!=3.
3. Coverage is small: of the 227 integer solutions with N<=60, the tree
   builder used here reproduces Orevkov's determinant relations for 16, which
   are exactly these two series. The other 211 are not evaluated.

**BEFORE/AFTER.** Candidate removal, pending independent review: hypothetical
Keller pairs with one dicritical component whose boundary data are those of
series B with R!=3 (first member: degrees (390,60), mu=14). No profile listed
in PLAN section 2 changes. Series A, which starts at Moh's (48,64), survives
this test.

## 1. Enumeration

The unknowns of (8)-(15) are reduced to free divisor choices as in the proof of
Proposition 2.5: N=m^2 x d1 d2^2 R1 S1 (S_j the weights S~_j^inf), m1=m x d1 d2
R1, n1=m d2 S1, k0=m x d1 d2, D~1 a divisor of m x d2 R1-1, and so on;
equations (14) are then identities. VERIFIED against the paper: no solution
for N<9; N=9 has the single solution (17), degrees (64,48); N=21 contains the
solution of his example, degrees (600,90). Among the solutions with N<=21 are
also (99,66) and (72,108).

## 2. Boundary tree of a hypothetical polynomial realization

Rules, for solutions with m=d1=d2=S1=k2=1 (both solutions printed in the
paper have this shape):

- At [1:0:0] the branches through the dicritical D~ are
  y=a2 t+...+c t^(x/a), t=1/x. This is forced by v(x)=-a on D~ (formula (16))
  and Jacobian order n-1 (equation (15)).
- At [0:1:0]: the toric divisor V2 with (v(x),v(y))=(1,-D2), the centre
  x^D2 y=1 on it, and then the toric divisor V1 with weights (D1, Q~2) in
  (xi,z)=(x, 1/(x^D2 y)-1).
- Level curves: P=c has k0 branches at V1 and D1 D2 at D~; Q=c has k1 at V1,
  one at the end of the D~1 chain, and R1 D2 at D~ (formula (16) and Fig. 6).

Pole orders p_j, q_j follow by solving the intersection system. VERIFIED for
the (600,90) solution: the graph, all self-intersections and both columns of
Fig. 20 are reproduced (with 0 at E4, E5, as the independent review of the
flatness control also found). For every solution the builder checks
unimodularity, deg P and deg Q by (16), K(E0)=-3, the Jacobian order n-1 on
D~, and Orevkov's three determinants S~1^inf, S~2^inf and x. A solution counts
as validated only if all hold. For 60 solutions of the right shape the
determinants are not reproduced, so the two rules do not describe their tree.

## 3. The gcd pencil and the test

With g=gcd(deg P,deg Q), put F=sum floor(p_j g/deg P) E_j over the pole curves.
For validated solutions F^2=0 and the same F results from Q. The genus of the
class is 1+K.F/2, its dicriticals are the curves with F.E>0, and the pole
degree of P or Q on a level curve is the sum of F.E times the pole order.

| series | degrees (P,Q) | parameters | genus of F | where F meets the boundary | poles of (P,Q) there | test |
|---|---|---|---|---|---|---|
| A | (8(3R-1), 16R), R odd >=3 | x=3, a=1, n=2, D2=4, k1=2, D1=(3R-1)/2 | 0 | D~ four times, Z(3,4) once | (3,2) on Z(3,4) | silent |
| B | (30(7R-1), 30R), R>=2 | x=7, a=3, n=4, D2=3, k1=1, D1=7R-1 | 1 | D~ three times, Z(7,6) once | (7,1) on Z(7,6) | excluded |

Computed members (N<=60): A for R=3,...,19 (N=3R), B for R=2,...,8 (N=7R).
Z(w1,w2) is the toric divisor with those weights in (xi,z); Z(7,6) is
Orevkov's E17.

**Series A, VERIFIED, no theorem.** F^2=0, K.F=-2, and Riemann-Roch on the
blown-up plane gives h^0(F)>=2 for all positions of the free centres.
Computed for the first member (`pencil_A.py`, Maple `algcurves`): at
(alpha2,alpha3)=(0,1), (2,5), (0,0) the polynomials with these pole bounds are
spanned by 1 and one polynomial rho of degree 16, whose level curve rho=3/7 is
irreducible of genus 0; at (0,0), rho=y(x^4 y-1)^3. So the level curves are
rational, and a realization would have Q of degree 2 and P of degree 3 in a
coordinate s of the level curve (single pole on Z(3,4)). Then F=(P,Q) would factor through (rho,s), with the image of
each level curve a nodal cubic, and the Jacobian with respect to (rho,s) is a
quartic in s. Its four roots match the four points on D~ (ramification order
n-1=1). The numbers are consistent; no obstruction was found.

**Proposition B (author-only).** For every R>=2 no polynomial pair realizes the
boundary data of series B.

*Proof.* The tree for R is Orevkov's X19 with E18, E19 removed, followed by
R-1 blow-ups at the successive corners next to E17 (weights (13,11),
(20,17), ..., (7R-1,6R-1)). His polynomial rho=sigma^2 tau^3 has a pole along
E16 and along each of these curves, so its generic level curve does not pass
through any centre. Hence it is the same curve for every R: by section 8 of
the [flatness control](../orevkov-flatness-control-20261109/result.md) and its
review, smooth of genus one, meeting the boundary in three points of D~=E6 and
one point of E17, transversally. Q is finite on D~, and its order on E17 is
-7 q(V2)+k1 min(7(6R-1),6(7R-1))+min(6,7) = -42R+(42R-7)+6 = -1, with
q(V2)=6R and k1=1 (the builder returns 1 for R=2,...,8). So Q restricted to the
level curve has exactly one simple pole, which is impossible on a curve of
genus one. QED

The proof uses R only through q(E17)=1. Its entry hypothesis is the boundary
description of section 2. For R=3 that description is Orevkov's own (section
4.1). For R!=3 it is reconstructed by the same rules and checked only through
his determinant relations; it has not been derived from an analogue of his
Fig. 7.

## 4. Limits and open items

- 211 of 227 solutions with N<=60 are outside the builder. This includes
  (99,66), (72,108) and all solutions with k2>1, d1>1 or S1>1. A general tree
  construction from Fig. 6 is needed before the test can be run on them.
- Series A: whether the cubic-family structure meets an obstruction is open.
  The pencil was computed only for the first member and three positions. Moh and Heitmann exclude (48,64) only by long
  computations.
- Whether the members of series B with R!=3 are excluded elsewhere: the
  literature search (repository ledger; Orevkov, Heitmann, GGHV read in part)
  found only finite-degree bounds and the four-sheeted one-dicritical theorem.
  GGV 2016 "discards some infinite families" of Heitmann's list; which ones was
  not checked.
- Existence of the meromorphic immersion for R!=3 is irrelevant here and was
  not examined.

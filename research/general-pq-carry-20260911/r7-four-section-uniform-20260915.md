# Uniform 21-state high section and its persistent Koszul class

**AUTHOR PROOF, independent review pending.** New all-d result, not a
claim that the FULL residual algebra has finite colength.
Branch: worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915.
Read main 4a7add6104d021c2f2f3b0e903f66d15096b56c9, the current structure
review, worker head 53f95ac, and the R8 Fitting/cubic checkpoints 74304db,
81a5658. No other worker's lane, main/max, PLAN, or graph is edited.

    TERMINAL CLAIM: origin support of the full residual algebra for all d.
    ESTABLISHED: R5 descending scalar recurrence and original square;
      prior three-variable length-ten section; R8 sharp cubic range.
    FIRST GAP: annihilator support over the remaining LOW coordinates.
    FALSIFIER: retained quartic, scalar determinant zero, hidden socle,
      or false inference of Betti ranks from the Euler numerator.
    FORBIDDEN: section=full algebra; module finiteness=finite colength;
      common cube bound; modular rank deficiency as characteristic zero.
    CHECK: check_r7_four_section_uniform.py; exact Q(w) identities,
      all-real sign certificates, Koszul differential, original-square oracle.

## 1. Uniform theorem

For every integer d>=13 and each leading root w=+/-sqrt(3d), set

    D_d=A_d/(q1,...,q_(d-5)),
    s=q_(d-4), u=q_(d-3), v=q_(d-2), wt(s,u,v,c)=(d-4,d-3,d-2,d).

**Theorem.** D_d has length 21, maximal-ideal nilpotence index 4, and
ordinary Hilbert function (1,4,9,7). Its basis is

    1;
    s,u,v,c;
    s^2,su,sv,sc,u^2,uv,uc,v^2,vc;
    v^3,uv^2,u^2c,u^2v,u^3,sv^2,su^2.                    (1)

The last seven states are its entire socle. Thus it is ordinary-level of
type 7, but NOT level for the original weighted grading, and not Gorenstein.
Its complete original-weight Hilbert series is the sum of t^wt(m) over (1).
Equivalently, its ordinary-degree k, defect e dimensions are

    k=0: e=0:1;
    k=1: e=0,2,3,4:1;
    k=2: e=2,3,5,7,8:1; e=4,6:2;
    k=3: e=6,8:2; e=7,9,10:1,                         (2)

where the original weight is kd-e. Its top weight is 3d-6.
It has ten minimal ideal generators (one quadric and nine cubics), height
four, projective dimension four and depth zero; it is Cohen-Macaulay,
not a complete or almost complete intersection.

## 2. Exact definition of the nine cubics, not an unspecified family

Work over Q(w), d=w^2/3, lambda=3/[4(3-2w)], k=6-8d. Give the formal
variables (T,s,u,v,c) defects (d,4,3,2,0) under a derivation D, and put
Q=T+s+u+v+c. Define

    E0(A)=6(A-Q^2/4+cQ/4)^2-4A*D(A)-6(cQ/4)^2,
    delta_r=(2k+4r)*lambda-3.

Start A0=lambda*T^2. For X=s,u,v,c with a=4,3,2,0 set
alpha_X=-[T^3 X]E0(A0)/delta_(d-a), and A1=A0+T sum alpha_X X.
For every unordered pair X,Y except c,c, set
beta_XY=-[T^2 XY]E0(A1)/delta_(2d-a_X-a_Y). Finally put

    A=A1+sum beta_XY XY-c^2/4,
    E=E0(A)+beta_vc*v*c^2*Q.                            (3)

These definitions specify every coefficient by rational operations in w.
The final correction is exactly -3mu1*y^2*q after substituting
T=y^d,s=s*y^4,u=u*y^3,v=v*y^2,c=c, since mu1=-beta_vc*v*c^2/3.
There is no b term: its weight 2d-1 admits no monomial in the four
weights when d>=13. Likewise 3(d-4)>2d, so A has ordinary degree at most
two in these coefficients. Thus (3) is the entire descended polynomial,
not a truncation of coefficients that might contribute later.

Modulo c^2 the coefficient of T is sum_(e=4)^12 f_e, where f_e is the
part of ordinary degree three and defect e=4a_s+3a_u+2a_v. These nine
f_e are the promised cubic generators. Their supports, highest first, are

    12: s^3; 11: s^2u; 10: s^2v,su^2; 9: suv,u^3;
     8: s^2c,sv^2,u^2v; 7: suc,uv^2;
     6: svc,u^2c,v^3; 5: uvc; 4: v^2c.                (4)

Every displayed coefficient is a unit at both roots for every d>=13.
The T^2 coefficient is eta*c^2, with

    eta=-(w-3)(3w^3-8w^2+9)/[6(w-2)^2(2w-3)].          (5)

The coefficients of T^4 and T^3 vanish identically. Substituting T=y^d
separates the c^2 term at y^(2d), the cubic terms at y^(d+4)..y^(d+12),
and all remaining quartic terms at y^0..y^16: d>=13 prevents EVERY
collision. Hence c^2 and all f_e are actual residual rows, up to units.

## 3. Proof that no quartic remains; an all-d certificate

Modulo c^2 the 25 ordinary quartic monomials have defects 6..16. In
each defect take the following square minor of the rows X_i*f_e,
where (X_0,X_1,X_2,X_3)=(s,u,v,c); the labels below are (e,i).

    defect dimension selected rows
     6       1       (6,3)
     7       1       (7,3)
     8       3       (8,3),(6,2),(5,1)
     9       3       (9,3),(7,2),(6,1)
    10       4       (10,3),(8,2),(7,1),(6,0)
    11       3       (11,3),(8,1),(9,2)
    12       4       (12,3),(10,2),(8,0),(9,1)
    13       2       (11,2),(10,1)
    14       2       (12,2),(11,1)
    15       1       (12,1)
    16       1       (12,0).                            (6)

For each determinant, reduce its rational expression in w and factor its
numerator and denominator over Q. For EVERY nonconstant factor, both
substitutions w=z+6 and w=-z-6 have all nonzero coefficients of one sign
and nonzero constant term. The same exact test applies to eta and EVERY
coefficient in (4). The checker expands and verifies these finite
polynomial identities; no floating root approximation is used. Consequently
all factors are nonzero for real |w|>=6, covering both roots for d>=13.
The matrices and their entries are completely specified by (3),(4),(6).

Thus the cubics span EVERY quartic modulo c^2. The remaining residual
rows are quartics or c^2-multiples, so

    D_d = K[s,u,v,c]/(c^2,f_4,...,f_12)                (7)

as ideals, not merely up to radical. Degree two has only c^2; the nine
cubics have distinct defects and are independent modulo c^2. Eliminate
in each row its first monomial in (4). This gives exactly the seven
cubic basis states (1). All higher degrees vanish. This proves (1),(2).

Stacking the four multiplication maps from degree two gives injective
maps on each defect subspace, of dimensions 1,1,2,1,2,1,1 at defects
2..8. The checker supplies one full minor per block and proves its unit
property by the same shifted-sign test. There is therefore no quadratic
socle. There is no linear socle because multiplication by s on degree one
is injective. Degree three is all socle. This completes Theorem 1.

## 4. Complete minimal graded Betti ranks, including the unexpected class

Write [n;e:m] for m copies of K[s,u,v,c](-(nd-e)). The minimal resolution is

    F0: [0;0:1]
    F1: [2;0:1], [3;e:1] for e=4..12
    F2: [4;e:1] for e=4,5,6,8,9,11,13,14,15; [4;7:2];
        [5;e:1] for e=10,11,15,16; [5;12:3]; [5;13:2],[5;14:2]
    F3: [5;7:1]; [6;e:1] for e=11,18,19;
        [6;e:2] for e=12,16,17; [6;13:3],[6;14:3],[6;15:4]
    F4: [7;15:2],[7;16:1],[7;17:2],[7;18:1],[7;19:1].    (8)

Totals are (1,10,22,20,7). These are free-module shifts/Betti numbers,
not explicit polynomial matrices of the minimal differentials.

Proof. Compute the Koszul differential A_2 tensor wedge^3 K^4 ->
A_3 tensor wedge^2 K^4, in total ordinary degree five. Its defect blocks
7..17 have ranks

    0,2,3,4,5,4,5,3,3,1,1, total 31.                  (9)

Exact rational elimination gives the upper ranks; unit minors give the
same lower ranks at EVERY allowed w. The preceding Koszul differential
from A_1 tensor wedge^4 is injective and has total rank four. Hence
Tor_(3,5) is one-dimensional, in defect seven. Its explicit nonboundary is

    vc * e_u wedge e_v wedge e_c.                      (10)

It is a cycle because uvc=v^2c=c^2=0. A boundary here would have a
coefficient of ordinary degree one and defect 7-(4+3+2+0)=-2, impossible.
The initial maximal-rank prediction 32 is FALSE, not silently imposed.
The degree-six part of Tor_3 is A_3 tensor wedge^3 modulo the injective
A_2 tensor wedge^4; its shifts follow from (2). Top Tor is the socle
shifted by the sum of variable weights. Finally the bigraded Euler
numerator, with these separately verified Tor_3 and Tor_4, gives F2.
No entire Betti table is inferred from the Hilbert numerator alone.

## 5. Multiplication, annihilators, and the actual next support module

For z=s,u,v,c, the ranks of multiplication by z,z^2,z^3 are respectively

    s: 11,3,0; u: 10,5,1; v: 12,4,1; c: 8,0,0.

All fourth powers vanish. Thus dim ann(z)=(10,11,9,13), with Jordan types

    s: 3^3 2^5 1^2; u: 4^1 3^3 2^1 1^6;
    v: 4^1 3^2 2^5 1^1; c: 2^8 1^5.                   (11)

These follow from the exact multiplication tables of (7). The checker
ranks every homogeneous block of every power, verifies the generic upper
rank exactly, and certifies its minor is a unit at both roots. The ranks
are not merely computed at one w. Here b=0 identically, so ann(b)=D_d.

In particular u^3 and v^3 SURVIVE even though s^3=0. The R8 triangular
cube statement for u requires additionally s=0. Even inside the proved
high band one must not replace triangular cubes by simultaneous cubes.
This is a uniform, higher-degree hostile control for such an inference.

**Corollary.** For every d>=13 the FULL A_d is minimally generated by
these 21 lifts over K[q1,...,q_(d-5)]. Reduce a homogeneous class modulo
the low ideal, then express its remainder as sum q_i a_i of strictly
lower weights. Weight induction gives generation without assuming it;
reducing any generating set gives a spanning set of the length-21 fiber,
proving minimality. This removes one base coordinate from the previous
length-ten presentation, but DOES NOT prove absolute finite colength.

## Checks, controls and first gap

The committed runner finishes in approximately 20 seconds in the author's
local replay. It also compares (3) with the independently reconstructed
original miner square at d=13,16,20 and both roots, including every
coefficient and the entire descended A. This finite oracle is separate
from the all-w determinant proof. No Groebner basis is used.
The existing d7 b^3 failure is retained; no b^3 claim is made here, nor is
the d>=13 noncollision theorem extrapolated to d7. Upstream completion,
finite-row, near-Keller, and Abhyankar controls are not asserted to map
into this section; no coverage, descent, or perfect-power inference is made.

FIRST GAP: the support over K[q1,...,q_(d-5)] may still have non-origin
points. Neither (7) nor the 21-generator corollary excludes them. Uniform
finite colength of the FULL A_d and the terminal B16/JC2 claims remain OPEN.
Repository-wide gate and independent review are pending; no status promotion.

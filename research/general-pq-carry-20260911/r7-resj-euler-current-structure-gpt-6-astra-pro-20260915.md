# R7: Euler-current presentation and constructive quartic redundancy

**AUTHOR PROOF, independent review pending.** All statements are in
characteristic zero, at BOTH leading roots, including split root algebras.
This proves a uniform structure theorem for all high-coordinate sections satisfying d>3h. It does NOT prove finite colength of the full residual algebra.

Intended branch: `worker/r7-resj-hilbert-betti-gpt-6-astra-pro-20260915`.
Read main: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Latest inspected branch checkpoint: `473972400100934f71ae11c4c611bec26a5d0fb3`.
That checkpoint already proves the length-21 four-variable section; this
note instead treats an ARBITRARY number of high coordinates at once.
The R8 finite-free CI cover and ten-generator Fitting notes were inspected.
This session has no GitHub mutation action. This is a plain-text delivery;
no remote commit or push, main/max edit, or status promotion is asserted.

    TERMINAL CLAIM: structural finite colength of the actual full A_d.
    ESTABLISHED: the corrected R5 descending residual presentation;
      R7 high sections; R8 high-band cubes and free cover.
    FIRST GAP: the low-coordinate, nonseparated region of the full A_d.
    FALSIFIER: failure of the original square, coefficient change,
      scalar units, quartic identities, or triangular collision elimination.
    FORBIDDEN: section = full algebra; coefficient(U^4) = all quartic
      monomials; modular deficiency = characteristic-zero deficiency.
    CHECK: check_r7_resj_euler_current.py; rational-function identities
      plus independent ascending-square / descending-miner oracles.

## 1. Statement: one quadratic and one cubic current

Fix integers h>=2 and d with

    d>3h.                                                     (1)

In particular d>=3h+1 is sufficient. Set all q_i with i<d-h equal
to zero, retaining every other coefficient, including c. Write

    C_(d,h)=A_d/(q_1,...,q_(d-h-1)),
    q(y)=y^d + sum_(i=2)^h x_i y^i + c,
    x_i=q_(d-i), wt(x_i)=d-i, wt(c)=d.

Let w^2=3d, lambda=3/[4(3-2w)], and define

    kappa=2w-2d,           nu=5d-4w+3,
    D=y*d/dy,             Rcal=(D-kappa)^(-1)(D-2nu)/2.         (2)

The inverse in (2) is COEFFICIENTWISE: on y^e it is multiplication by
1/(e-kappa). It never divides by a coordinate polynomial. Introduce

    p(y)=sum_(i=2)^h x_i y^i+c/2,
    u_i=2lambda(d-i)/(2w-3d-i) * p_i,  i=0,2,...,h,
    U(y)=u_0+sum_(i=2)^h u_i y^i,
    V(y)=Rcal(U(y)^2),     F(y)=U(y)V(y).                       (3)

**Theorem 1.** The diagonal substitution (3) gives an isomorphism

    C_(d,h) = K[u_0,u_2,...,u_h]/(u_0^2, [y^e]F : 4<=e<=3h). (4)

Every original quartic residual is an explicit consequence of the
cubic coefficients in (4). This is an EQUALITY OF IDEALS after the
stated linear change, not just equality of radicals or point sets.
In addition, every coefficient of U^4 belongs to the displayed ideal.

All variables in (4) have ordinary degree one. A second grading is
`defect(u_i)=i`. The cubic coefficient F_e has natural weight 3d-e.
This bigrading is an actual algebraic structure of the section, not a
homogeneity assertion for arbitrary low-coordinate deformations.

### Scalar units

For d>=4, |w|=sqrt(3d)<d and |w|>3. Thus lambda, d-i and 2w-3d-i
are nonzero in (3); kappa<0, so e-kappa and e-2kappa are nonzero
for every e>=0. Also nu>d+3>h, so e-4nu!=0 for 0<=e<=4h.
These inequalities are used only for COEFFICIENT-FIELD scalars at the
two real embeddings. No complex free coordinate is ordered or inverted.

## 2. Proof from the original square

The first residual R_(2d) equals eta_d*c^2 in this section, where

    eta_d=-(w-3)(3w^3-8w^2+9)/(6(w-2)^2(2w-3)).               (5)

Indeed all other monomials of that weight would have at least three
factors, impossible by d>3h. The scalar follows by setting
A=lambda*T^2+a_0*c*T-c^2/4, q=T+c, D(T)=dT and killing the T^3*c
coefficient in the ORIGINAL square: a_0=-1/[2(w-2)]. Formula (5)
is a unit: for w>3, 3w^3-8w^2+9>0; for w<-3 it is <0.

Work temporarily modulo c^2. Every coefficient of A has ordinary
degree at most two because 3(d-h)>2d. The coefficient b=A'(0)
is zero: a single factor cannot have weight 2d-1, two factors have
weight at most 2d-2 unless one is c, in which case the other would
need the absent index d-1; three factors have weight >2d.
The coefficient A''(0)/2 is proportional to x_2*c; therefore the
mu_1 source term is a multiple of c^2. The mu_0 source vanishes.

Replace q by q-c/2=T+p modulo c^2. Direct expansion of the ORIGINAL
square then gives precisely

    E=6A^2-4A*D(A)-3A(T+p)^2+3(T+p)^4/8.                      (6)

Write A=lambda*T^2+a*T+B, with a linear and B quadratic in the retained
coordinates. Here B is not the miner's b, which is zero. In (6), D(T)=dT
and D acts by defect on a,B,p. The T^4 coefficient vanishes by

    d=3(4lambda-1)^2/(64lambda^2).

The T^3 and T^2 coefficients determine Da and DB; there is no hidden
integration constant, since their coefficientwise pivots are units.
Set

    U=2lambda*p-a,        V=(a^2+U^2)/2-2lambda*B,
    delta=2w-4d.

Expanding the four coefficients of (6) and eliminating Da,DB gives

    Da=d*a-delta*U,
    (D-kappa)V=U*DU-nu*U^2=(D-2nu)(U^2)/2,                 (7)
    [T]E=3UV/(8lambda^3),
    [1]E=3(V^2-U^4+2U(U+a)V)/(32lambda^4).                  (8)

These are rational-function identities, proved simply by expanding (6).
For explicit reproducibility they are independently verified over
Q(lambda) by the checker. Solving the first equation of (7) coefficient
by coefficient gives exactly the diagonal change (3). The second gives
V=Rcal(U^2), including its constant coefficient modulo c^2.

We must justify returning T to y^d without silently separating colliding
blocks. Modulo c^2 the cubic defect is between 4 and 3h, and every
quartic has defect at most 4h. Cubics have natural weight 3d-e>2d;
quartics with fewer than two c factors have defect at least 6. Thus
all nonzero terms are in the retained original residual window, except
for block collisions, which are handled below rather than discarded.

## 3. Explicit differential certificates for the quartic block

Let J be the coefficient ideal of F=UV in the polynomial coefficient
ring modulo u_0^2. From (7), the product rule yields

    (D-2kappa)V^2 = 2(DU-nu*U)F,                            (9)
    (D-4nu)U^4 = 4U*DF-4(DU+kappa*U)F.                     (10)

For clarity, (10) follows by multiplying (D-kappa)V=U DU-nu U^2
by 4U^2 and writing U^2 DV=U D(UV)-(DU)UV. Both right sides in
(9)-(10) have every coefficient in J. Divide their coefficient of y^e
by the NONZERO scalar e-2kappa or e-4nu, respectively. Consequently
all coefficients of V^2 and U^4 lie in J. Equation (8) then puts the
entire quartic residual in J. Thus the actual ideal is contained in J.
For the converse, make the cofactor in (8) explicit: its quartic
coefficient H_e equals

    3/(32lambda^4) * sum_i u_i F_(e-i) *
      [ 2(i-nu)/(e-2kappa) - 4(e-2i-kappa)/(e-4nu)
                             + 2(1+delta/(d-i)) ].           (13)

At the actual row of cubic defect j, namely R_(3d-j), the two
contributions are 3F_j/(8lambda^3) and H_(d+j). Every cubic index
in (13) for this latter term is d+j-i>j, since i<=h<d. Starting
at j=3h and proceeding DOWN to j=4 therefore recovers every F_j
from actual rows and previously recovered F_(j'>j). This is an
invertible triangular polynomial change of the rows, involving
only scalar divisions. It remains valid when d+4<=4h, where a
literal noncollision assertion would be false. Hence J is contained
in the actual ideal as well. This proves Theorem 1.

This argument is constructive: (9) and (10), coefficient extraction,
and scalar division give actual polynomial cofactor certificates.
It does not use a Groebner basis, a sample, an assumed radical, or a
finite-dimensionality assumption.

## 4. Evaluation-power cover and a uniform quantitative bound

**Corollary 2.** Every scalar s satisfies U(s)^4=0 in C_(d,h). The
algebra is finite-dimensional and admits an explicit complete-intersection
cover of length 2*4^(h-1). Its maximal ideal m satisfies m^(3h-1)=0.

Proof. Theorem 1 proves U(y)^4=0 coefficientwise in the quotient, hence
evaluation at s proves the first assertion. Define linear coordinates
L_0=U(0)=u_0 and L_j=U(j) for j=1,...,h-1. Their coefficient matrix
on (u_0,u_2,...,u_h) has determinant

    prod_(j=1)^(h-1) j^2 * prod_(1<=i<j<=h-1)(j-i),          (11)

which is a nonzero rational number. To see (11), expand on the row
s=0 and factor j^2 from each remaining row; what remains is the ordinary
Vandermonde matrix with powers 0,...,h-2. Thus the L_j are coordinates.
We have L_0^2=0 and L_j^4=0 for j>0, giving the surjection

    K[L_0,...,L_(h-1)]/(L_0^2,L_1^4,...,L_(h-1)^4)
                       -> C_(d,h).                          (12)

The source basis has 2*4^(h-1) monomials and top ordinary degree
1+3(h-1)=3h-2. This proves both bounds. The evaluation coordinates need
not be naturally weighted-homogeneous, but preserve ordinary degree.

In particular the corresponding full A_d is generated over the omitted
low-coordinate polynomial ring by at most 2*4^(h-1) lifts. This follows
by induction on natural weight, not by assuming the module is free.
For small h the earlier length-10 and length-21 sections give sharper
bounds. The new content is the arbitrary-h current model and explicit
power-ideal containment, not an improved bound in those small cases.

## 5. Predictions, exact checks, and the next obstruction

The exploratory prediction that every high section had no quartic
classes FAILED: h=5 has modular ordinary HF (1,5,14,18,5), not a quotient
with m^4=0. A separate guessed length recurrence 2L+1 FAILED at h=7
(modular length174 instead of175). Neither modular deficiency is used
in any proof above. Quartic REDUNDANCY, in contrast, is proved by (9)-(10).
An earlier restrictive first-derivative syzygy ansatz had no solution;
that failed ansatz was replaced by the variables U,V, not promoted to
an impossibility theorem. Aborted modular d=12 Groebner attempts gave
no conclusion; bounded graded computations replaced them.

Run `python3 check_r7_resj_euler_current.py`. It proves the symbolic
identities and reconstructs every original coefficient at (d,h) equal
to (7,2),(10,3),(13,4),(16,5),(19,6),(22,7),(25,8), both roots. The checks
include exact quadratic fields and actual cubic/quartic collisions.
Each recovered cubic is verified against the descending triangular
change (13). Separate rational split checks use d=27 and d=48.
The numeric checks are independent calibration, not the all-d proof.

## Controls

All zero strata of retained coordinates, c=0 and c!=0 as scheme strata,
and both leading roots are kept. No coordinate division occurs. The
full d=7 b^3 counterexample is not contradicted: b vanishes identically
only after taking the particular high-coordinate section. Completion,
finite-row, near-Keller, triangular automorphism and Abhyankar controls
are not asserted to map to this section; no coverage/descent or
perfect-power conclusion about Keller pairs is inferred. The low-coordinate
support in R8's free cover is not removed by evaluating this different
section. m^4=0 and the guessed length recurrence are not conclusions.

## First gap

For the FULL algebra, h=d-1 violates (1). Coefficients of A then have
higher ordinary degree; the two-current expansion no longer represents
A. The quadratic/cubic collisions addressed by (13) are NOT the missing
step; the omitted higher A terms are. Thus (7)-(10) cannot simply be
imposed on the full system. The specific open
extension is a deformed current identity retaining these higher A terms
and source b, together with a support argument for the resulting low
coordinates. Theorem 1 and Corollary 2 are complete at their stated
section scope; unrestricted finite colength and B16 remain OPEN.

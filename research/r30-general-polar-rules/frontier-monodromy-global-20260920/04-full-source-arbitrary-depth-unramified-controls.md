# Full finite polynomial sources with arbitrary Keller depth and fixed collisions

20 September 2026. **AUTHOR-PROOF AND EXACT AUTHOR CHECKS; independent
review required.** Prewrite main was
`273c9729738dd9378827dfbf2dd9aa613905a721`.

This is a characteristic-zero family of NON-KELLER polynomial maps. For
every prescribed finite depth it has the same actual polynomial source,
the same full finite normalizer, the same nodal nonproper curve, correctly
labelled retained/missing endpoints, exact extended source volume, and a
Jacobian-one jet along BOTH the entire missing line and an actual affine
source line containing a fixed collision. Its global Jacobian is explicitly
not constant. No JC2 counterexample or finite-jet-to-Keller implication is
claimed.

The surface is the existing B_2 / Danielewski producer, not a newly claimed
surface. Compare the full B_n discussion in
../../general-pq-carry-20260911/r15/x1-poisson-counterexample/05-unbounded-theorem-or-counterexample.md
and its separated-potential continuation. The new feature here is the
simultaneous all-depth construction with a FULL finite normalization and
fixed actual affine and missing-end collisions.

## 1. One source and its exact enlargement

In the ORIGINAL B=C[x,y], put

    r=x^2 y^2-x,       w=x y^2,
    S=C[r,y,w]=C[r,y,w]/(w^2-w-r y^2).

Let Y=Spec S. It is smooth: at a hypothetical singular point the relation
and its derivatives would require y=0 and 2w-1=0, inconsistent with
w(w-1)=r y^2. It is finite free of rank two over C[r,y], with the same
fraction field C(x,y), since x=w/y^2 in that field. Thus it is the full
normalization for the base pair (r,y).

The map X=A2_(x,y) -> Y is an OPEN immersion. On y!=0 recover x=w/y^2;
on w-1!=0 recover x=r/(w-1). These two opens cover its image, because
y=0 on X forces w=0. Their complement is exactly

    E_1=(y,w-1),       E_1=A1_r.

The other line

    E_0=(y,w),         E_0=A1_r

is RETAINED: it is the original source line y=0, with r=-x. The two
lines are disjoint and must never be interchanged in the source record.

The original two-form extends without zeros or poles to Y:

    omega=dx wedge dy=dr wedge dy/(2w-1).                 (1)

The displayed denominator only describes the chart where 2w-1 is a unit;
elsewhere y!=0 and omega=dw wedge dy/y^2. Both are regular, nowhere zero,
and agree. In fact omega is globally exact:

    alpha=dw/y,
    alpha=(y dr+2r dy)/(2w-1) near y=0,
    d alpha=omega.                                      (2)

Thus even exactness and nondegeneracy of the whole extended source volume
do not by themselves exclude this genuine smooth affine enlargement.
The primitive in (2) is a regular one-form, not a claim that x or xy
extends regularly as a function.

## 2. Exact determinant operator

Write s=2w-1, so s^2=1+4r y^2. For a polynomial A(y) and q(r,y), define

    P=r^2+A(y),        R=s q(r,y).

A direct calculation from (1), or differentiation in C[x,y], gives

    J_(x,y)(P,R)=T(A,q),

where the following expression lies in C[r,y]:

    T(A,q)=(1+4r y^2)(2r q_y-A' q_r)
                 +q(8r^2 y-2A' y^2).                  (3)

For an additional scalar c!=0 and integer M>=1, put Q=R+c y^M. Then

    J_(x,y)(P,Q)=T(A,q)+2cM r s y^(M-1).                (4)

The decomposition S=C[r,y] direct_sum s C[r,y] is unique. In (4) the
second summand is nonzero and anti-invariant under w -> 1-w, while the
first is invariant. Therefore (4) is NEVER a constant when c!=0.
This is an exact non-Keller certificate, independent of any conjecture
about invertibility and independent of a bounded coefficient check.

## 3. Construct arbitrary depth by an explicit polynomial induction

Fix an arbitrary integer D>=1. We construct A_D in Q[y] and q_D in Q[r,y]
with

    A_D(0)=0,   A_D'(0)=1,
    q_D(r,0)=q_0(r)=r^3-r,
    T(A_D,q_D)=1 mod y^D.                               (5)

Start with A_0=0 and q^(0)=q_0. For n=0,...,D-1, suppose all rows below
n have been solved. Set

    E_n(r)=[y^n] T(A_n,q^(n)),
    B_n(r)=delta_(n,0)-E_n(r),
    a_(n+1)=B_n(0)/(n+1),
    q_(n+1)(r)=[B_n(r)+B_n(0)(3r^2-1)]/[2r(n+1)],     (6)

and update

    A_(n+1)=A_n+a_(n+1)y^(n+1),
    q^(n+1)=q^(n)+q_(n+1)(r)y^(n+1).

The numerator in (6) vanishes at r=0, so q_(n+1) is a POLYNOMIAL, not
a rational correction. At row n the change in (3) is exactly

    2r(n+1)q_(n+1)-(n+1)a_(n+1)q_0'(r)=B_n(r).

All other changes have higher y order. This proves (5) by induction for
EVERY D. The first step gives A_1=y and q^(1)=r^3-r+(3/2)r y.
No degree cutoff, formal convergence assertion, or generic coefficient
assumption is used. The resulting formal jets are coherent; the finite
polynomials constructed below need not be one fixed polynomial pair.

## 4. Explicit finiteness threshold and exact degree

Set a=deg_y A_D (at least one), and write q_D as a finite sum of monomials
r^i y^j. Define rational numbers

    b=max_(nonzero monomials r^i y^j of q_D) (ia/2+j),
    Lambda=b+a/4+1.

Choose ANY integer

    M>=D+1,       M>Lambda,                             (7)

and ANY c in C*. Define the original-source polynomials

    P_D=r^2+A_D(y),
    Q_(D,M,c)=(2w-1)q_D(r,y)+c y^M.                    (8)

**Theorem.** S is the FULL finite normalization of C[P_D,Q_(D,M,c)] in
C(x,y), and the field degree is exactly

    N=4M.                                               (9)

Proof. Put p=P_D. The ring S is finite free of rank four over C[p,y],
with basis 1,r,w,rw: use the two successive monic relations

    r^2=p-A_D(y),      w^2-w=r y^2.

For any extension of y-infinity on C(p,y), normalize the base pole order
of y to one. These relations bound the pole orders of r by a/2 and of
s=2w-1 by a/4+1. Hence every conjugate of R=s q_D has pole order at most
Lambda. Its norm polynomial is

    C(p,y,T)=Norm_(C(x,y)/C(p,y))(T-R)
            =T^4+sum_(i=1)^4 c_i(p,y)T^(4-i),

with c_i in C[p,y] and deg_y c_i<=floor(i Lambda). Integrality supplies
the polynomial coefficients; the bound uses every conjugate, not one
selected source branch.

Substitute T=q-c y^M. Since M>Lambda, the highest y term of the result
is c^4 y^(4M), with nonzero CONSTANT leading coefficient. After division
by c^4 it is a monic equation for y over C[P_D,Q_(D,M,c)]. Thus y is
integral, followed by r,w, so S is finite over that image algebra.
Dimension two implies algebraic independence of P_D,Q_(D,M,c). Normality
and the common fraction field make S exactly the integral closure.
There are no additional unrecorded missing components outside Y.

For the exact degree, tensor with C(p) and use the free rank-four module
over the PID C(p)[y]. After adjoining q, multiplication by
q-R-c y^M has the above determinant, of degree 4M in y. Smith normal
form makes the dimension of its cokernel over C(p,q) equal to 4M.
That cokernel is S tensor_(C[P_D,Q]) C(p,q); it is a field because S is
a domain finite over the polynomial base and we have localized at its
generic point. This proves (9). QED.

## 5. The entire actual boundary and its Jacobian-one jet

Equations (4)--(7) give the GLOBAL polynomial identity

    J(P_D,Q_(D,M,c))-1 in y^D S subset y^D C[x,y].       (10)

Thus the Jacobian equals one to arbitrary prescribed depth along the
entire original source line y=0, not only near one selected point.
On Y, the divisor of y is E_0+E_1. Therefore (10) also gives order at
least D along BOTH the actual retained line E_0 and the actual missing
line E_1, including every finite point of both. In particular it is in
the actual ordinary/symbolic D-th ideal power of E_1; Y is smooth and
the prime divisor is Cartier. No finite-power extrapolation is involved.

On E_1, where y=0,w=1, the map is

    r -> (r^2,r^3-r).

It is finite, immersive and birational onto the irreducible nodal cubic

    B_0: Q^2=P(P-1)^2.                                  (11)

Because Y is the FULL finite normalizer and E_1 is its entire missing
boundary, (11) is the ENTIRE actual nonproper-value locus of (8).

By (1) and (10), the finite map is etale at EVERY point of E_1. Its actual
transverse missing index is e=1. The points r=+1,-1 map to the node
(1,0). At each, the other smooth target branch pulls back to a transverse
retained germ, with multiplicity one, meeting E_1. Those are actual
retained/missing endpoints on the same source, not relabelled branches
from a different normalization.

The whole target pullback may have other factors, with their actual
multiplicities; no general squarefree conclusion is built into this step.
A squarefree version and an exact instance are given below.

## 6. A fixed collision already occurs inside the actual affine source

On the RETAINED line y=0, one has r=-x,w=0. For every D,M,c above,

    (P_D(x,0),Q_(D,M,c)(x,0))=(x^2,x^3-x).

In particular

    F(1,0)=F(-1,0)=(1,0),
    J(P_D,Q_(D,M,c))(x,0)=1 for EVERY x in C.             (12)

Thus these are explicit polynomial noninjective maps, locally etale along
an entire affine line containing the collision, with arbitrarily deep
Keller jets there and at the missing boundary. They are NOT Keller maps:
the nonzero anti-invariant term in (4) is the exact global obstruction.
The construction does not produce one polynomial pair satisfying (10)
for all D; D indexes different, finite pairs.

## 7. Squarefree pullback and a completely explicit depth-one example

For D=1 choose M=3 and c=1. Then

    r=x^2y^2-x,   w=xy^2,
    P=r^2+y,
    Q=(2w-1)(r^3-r+(3/2)r y)+y^3.                       (13)

The field degree is 12, the source degrees are 8 and 15, and the actual
nonproper curve is (11). An exact rational-polynomial gcd computation
in this run gives

    gcd(h,h_x,h_y)=1,   h=Q^2-P(P-1)^2.

So this particular complete target pullback is squarefree. Also
h_y(x,0)=x^2-1, which keeps both node preimages rather than dividing
out their zero factors.

For each fixed D,M, the pullback is squarefree for generic c. Here is
an all-parameter proof of that statement rather than a finite screen.
Treat c as an indeterminate. If h had a repeated nonconstant factor in
C(c)[x,y], that factor would divide h and h_c=2y^M Q. A factor not
associated to y would then divide Q and P(P-1). The latter polynomial
is independent of c, so its irreducible factor dividing Q=R+c y^M
must divide y, a contradiction. The only remaining candidate is y;
but h_y(x,0)=x^2-1 proves its generic multiplicity is one. Thus the
generic polynomial is squarefree. Geometric reducedness is an open
condition here (or use a nonzero discriminant after a separating linear
projection), giving only finitely many exceptional scalar parameters.
No assertion that c=1 works at every depth is made. An exact rational
choice at any depth can be found by testing successive nonzero rational
c with the polynomial gcd; finiteness of the exceptional set proves
termination.

## 8. What this falsifies, and what it deliberately does not satisfy

The construction defeats the implication from any FIXED finite Keller
jet depth, even combined with this full finite normalization, an actual
polynomial plane, exact extended volume, correctly labelled endpoints,
source collisions and retained symbolic powers, to a global Keller pair
or to the impossibility of the boundary configuration.

It does NOT satisfy the Keller global Euler/ramification package used in
notes 02--03. Here N=4M while the only missing contribution is e f=1;
the map necessarily has retained critical ramification. Equation (4)
exhibits its global failure. The actual branch curve of the finite map
must not be replaced by the nonproper cubic (11).

It also does not falsify a theorem that uses the ENTIRE polynomial
Jacobian equation. Its purpose is to remove the remaining hope that
finite boundary depth, or global exactness of omega on an e=1 enlargement,
can supply that equation. A successful e=1 theorem must use a different
source-global condition or the full nonlinear polynomial membership.

This control addresses the unramified residual required by note 03, but
is not a realization of that note's hypothetical affine monodromy group
or of its two Keller Euler profiles. Such a claim would mix incompatible
records and is explicitly excluded.

## 9. Checks and independent-review tasks

The polynomial induction was checked exactly through D=6, and the native
C[x,y] Jacobian identity (4) was separately expanded at D=2. The exact
collision, full relation, and D=1 squarefree gcd above also passed.
These are AUTHOR checks only. The all-D induction and all-M norm proof,
not these finite checks, establish the unbounded theorem.

Review should audit the open immersion and retained label E_0, the normal
rank-four extension, the unique invariant/anti-invariant decomposition,
the row correction (6), the exact-degree cokernel argument, the special
points r=0,+1,-1, and the fact that (10) holds for a DIFFERENT pair at each
depth. No independent review or full repository gate is claimed.

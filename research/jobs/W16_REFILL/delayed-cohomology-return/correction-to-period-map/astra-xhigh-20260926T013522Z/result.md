# First-return correction cokernel: one scalar after the endpoints

**AUTHOR-LEVEL — genuine narrowing; independent review required.**
Worker 4.7, consumer W16_INTEGRALITY. Base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

The next-differential formula was already proved and reviewed in
`research/jobs/W16/strict-source-obstructions/next-kummer-forcing/`.
Recomputing it is dominated work. The new result is a uniform algebraic
description of its complete residue/period cokernel, including a source
endpoint cancellation and the exact image of a membership-admissible
correction space. **Membership-admissible is not full-system-admissible.**

Before freezing, I read the concurrent AUTHOR-LEVEL `next-class-mod-exacts`,
`delta-plus-two-exceptional-locus`, `infinity-forced-principal-part`, and
`two-chart-primitive-compatibility` packets from this same wave. Their
rational-family and all-order reductions are complementary context, not
reviewed premises here. The distinct delta below is the uniform quotient,
the M=3d endpoint cancellation, and the positive-genus correction image.

## Scope and new conclusion

Keep one unchanged finite pair in the selected q_chart=1, n=3, beta=s carrier,
all power/Jacobian/membership equations, and kappa != 0. Normalize the leading
constants so A0=R^h, B0=R^k, p=dh, q=dk, and B^h-A^k=z^D G. Assume
delta>=2 and D>=3. The statements below concern the first return at delta+2.
They do not assert that a pair with these hypotheses exists.

Consider the nonpower, multiroot survivors of first Kummer exactness with
d>=3 and deg R<=3d. The reviewed classification gives

    M=deg R=m*d, m in {2,3},
    n=number of distinct roots of R, 2<=n<=m.

Thus G=gcd(d,deg R)=d>=3. Write T^d=R and use the connected field K=C(s,T),
whose actual degree may be smaller than d. The new conclusions are:

* For M=2d, the complete first-return obstruction space has dimension one.
* For M=3d, its dimension is n-1, but literal chart membership kills the
  infinity-residue coordinate. Only n-2 dimensions remain: zero for two
  roots, one for three roots. This includes possible positive-genus periods.
* Source-polynomial corrections preserving both complete chart memberships,
  both leading rows, and the order-two power row span this entire remaining
  obstruction space. An exclusion therefore needs an additional restriction
  from the simultaneous higher power/Jacobian equations on those corrections.

In particular, on every two-root M=3d survivor this particular new
differential is automatically exact once its source endpoint rows hold.
No conclusion is made about one-root/power profiles, D<=2, later returns,
q>1, chart admission, literal-ring integrality, or W16/JC2.

## The actual differential and correction map

Put xi=z*A^(-1/p) and E=G*A^(-w/p). The same power/Jacobian identities give

    partial_s|xi E = (kappa/d)*xi^(delta+2)*partial_xi(1/z)
                    *(1+z^D*G/A^k)^((h-1)/h).

Indeed the divided vector field is
V=(p-z*A_z/A)partial_s+z*(A_s/A)partial_z, V(xi)=0, and the exponent
k(h-1)/h-w/p-1 equals -(delta+1)/p. This derives the identity from the
same finite arrays; it does not replace them by an independent formal pair.
Lagrange inversion gives, with a=A1/A0 and b=A2/A0,

    1/z = 1/(T*xi)-a/p+L1*xi+...,
    L1 = T*((p-1)*a^2/(2*p^2)-b/p).

Since D>=3, e_(delta+2)'=(kappa/d)*L1. Thus omega=L1 ds must be exact
on the complete curve of K. Holding A0,A1 fixed gives the linear map

    H=Delta A2  |-->  [-T*H/(p*R^h) ds].                 (1)

This includes all ramified points and infinity. Nonzero kappa makes its
vanishing necessary. Scalar leading constants merely rescale this map;
the stated normalization is achieved by nonzero target-output scalings.

## A polynomial quotient that retains periods

Set F=rad(R), alpha=-(d-1)/d, eta=(T/R)ds, and

    L(H)=F*H' + (F' + alpha*F*R'/R)*H.

The full character-T obstruction space for forms with poles only above
R=0 and infinity is exactly

    C[s,R^(-1)] / (partial_s+alpha*R'/R) C[s,R^(-1)]
       = C[s] / L(C[s]).                                  (2)

Multiplication by eta interprets a class as a differential. For omega use
the rational coefficient f=R*((p-1)*a^2/(2*p^2)-b/p).

Proof of (2): every character-T primitive has the form (T/R)g(s), by cyclic
character projection. A primitive cannot have a pole away from the poles
of its derivative. At a root of multiplicity r, removing a pole of order
ell>=2 in f uses the nonzero coefficient -(ell-1)+alpha*r. After these
removals, a polynomial g with independently prescribed values at the
distinct roots removes every simple pole, since alpha*r!=0. Hence every
class has a polynomial representative. Conversely, if the twisted
derivative of rational g is polynomial, a pole of g cannot cancel: its
leading multiplier is negative integer + alpha*r, nonzero. Thus g is
polynomial and must vanish at every root of R; write g=F H. This gives L.
This is a meromorphic-primitive criterion, not a residue-only replacement.

Put N=m(d-1)-1 and r0=m(d-1)-n. On a monomial H=s^r the leading term of
L(H) has degree r+n-1 and coefficient r-r0, except at r=r0 where it drops.
The map L is injective: a nonzero kernel would make (T/R)F H constant and
therefore T rational, contrary to the nonpower hypothesis. Reduction by
the nonresonant leading terms shows

    C[s]/L(C[s]) = C[s]_(<=N) / L(C[s]_(<=r0)),
    dimension = (N+1)-(r0+1)=n-1.                         (3)

All points above infinity are unramified because M is a multiple of d.
Their residue vectors in this character have dimension one. Since
eta=const*s^(-N-1)*(1+O(s^-1))ds, s^N eta has a nonzero infinity residue,
while polynomial numerators of degree <=N-1 have none. Consequently the
zero-infinity subspace has dimension n-2. It has representatives of degree
<=N-2: use L(s^(r0-1)), whose leading coefficient is -1, to remove degree
N-1. Here r0>=1 in every declared profile. Collisions of roots change n;
the argument applies on each distinct-root stratum, without a generic-rank
assumption. Finite residues and all remaining periods stay inside (2).

## The source endpoint removes the infinity coordinate when M=3d

Here deg A0=3p. The actual membership rows H_(p-1), H_(p-2) imply

    deg(s^2 A1-p A0)<=3p-1,
    deg(s^4 A2-(p-1)s^2 A1+binom(p,2) A0)<=3p-2.

Therefore a=p/s^2+O(s^-3) and b=binom(p,2)/s^4+O(s^-5).
The s^-4 coefficient in (p-1)*a^2/(2p^2)-b/p is exactly zero. Since
T=const*s^3*(1+O(s^-1)), omega=O(s^-2)ds at every infinity point.
It is regular there. This proves the n-2 bound, rather than assuming it
from rootwise residues. It also proves automatic exactness for n=2.

## A correction space spanning every remaining class

Choose any S in C[s] of degree <=3(d-2), and set

    Delta A2=h*R^(h-1)*S,   Delta B2=k*R^(k-1)*S.

By (1) its differential change is -(1/d)*S eta. For M=2d, the degree bound
3d-6 is at least N=2d-3, so (3) proves surjectivity onto the whole quotient.
For M=3d, the bound is N-2, so it surjects onto the zero-infinity subspace.
This proves a uniform rank statement, not just sample ranks.

These corrections preserve actual source/chart polynomiality, not merely
separate degree ceilings. Use I=C[t,st,s^2t,c], c=s^3t+s. Every polynomial
f of degree <=3r is the leading t-coefficient of an element L_r(f) in I:
for a monomial s^a, write a=3q+b, 0<=b<3, and take
c^q*s^b*t^(r-q) if q<r, or c^r if a=3r. Let C0=L_d(R) and
V=L_(d-2)(S). Then the finite corrections

    Delta P=h*C0^(h-1)*V,   Delta Q=k*C0^(k-1)*V

belong to I, have t-degrees p-2,q-2, and realize precisely the displayed
coefficient changes. Adding them preserves every membership row, including
the retained source line and all chart endpoints. The linear contribution
to the order-two power row cancels, since both contributions are
hk*R^(hk-1)*S; quadratic correction terms begin at order four.
Higher power rows and Jacobian rows are NOT asserted to remain satisfied.
That distinction is the unresolved source constraint, not an omitted
endpoint or a claim that a zero-J control is a Keller pair.

## Hostile controls and exact evidence

On R=s^(d+1)(s-1)^(d-1), choose S=s^(2d-3). Under the reviewed
s=(1-v^d)^(-1), T=s^2*v^(d-1), its differential S eta is

    d*v^(-(d-1)(d-2))/(1-v^d) dv,

with residue -1 at v=1. Thus the infinity coordinate really is spanned.
The one-lower-degree S gives an exact power differential, a negative
control. No genus-one inference is made from this rational example.

For the reviewed positive-genus survivor d=4,
R=s(s-5)^2(s-2)^9, set U=T/(s-2)^2. The differential

    omega_hol=U ds/[s(s-5)(s-2)]

is nonzero and regular: its orders at the three finite branch fibres are
all zero, as are its orders at all infinity points. Hence it cannot be
the derivative of a meromorphic function on the complete curve. With
S_hol=(s-5)(s-2)^6, set S=S_hol+L(s^5). The degree-seven terms cancel,
so deg S<=6=3(d-2), and S eta-omega_hol=d((T/R)F s^5).
This is a permitted membership correction with a NONZERO period class and
zero residues. Thus the spanning assertion did not silently discard periods.

The full-power/full-membership common-polynomial control survives this
analysis: take a^2=-4/3, P=C^2+a, Q=C^3+(3a/2)C, C in I with leading
R*t^d. Then Q^2-P^3=C^2-a^3 has w=2d, but J(P,Q)=0. Such controls cannot
exclude kappa!=0. No controls from different sources have been combined.

`verify.py` passed under a 120-second bound: rational d=4,5,7 residue and
quotient checks; the positive-genus rank/nonexactness control; exact source
membership lifts; the zero-J control; and deliberately mutated sign/endpoint
checks. These finite checks test the proof, not universal pair existence.

## First gap, surviving suffix, and next action

Let V_full denote the projection to Delta A2 of corrections allowed by the
simultaneous earlier/full finite power and nonzero-J equations with the
chosen frozen lower data. The computed membership space need not lie in
V_full. Determining that inclusion, or its failure, is the first gap.
For any affine linear correction stage with direction space V, simultaneous
period/residue cancellation is exactly [-omega] in image((1)|V); equivalently
its image in the cokernel is zero. A tangent calculation alone does not
integrate to a finite polynomial array, and a nonlinear correction locus
must be retained as such.

The valid suffix is: an exact full-system correction restriction whose
image misses the forced class gives an obstruction; if it is onto, this
return supplies no exclusion and later termination must be examined.
The strongest next discriminator is therefore the image of the full power
compatibility constraints in this at-most-one-dimensional quotient, with
kappa nonzero and all endpoints retained. Repeating unconstrained residue
or period calculations cannot supply that missing restriction. The concurrent
all-order tower packet strengthens the reason to test finite polynomial
termination, rather than adding more unconstrained cohomology rows.

Cross-profile transfer: use (2), the infinity cancellation, and the degree
bounded source lifts in other surviving q=1 profiles with D>=3. In a
three-root M=3d profile, only one zero-infinity functional remains; in a
two-root M=3d profile this first return should be retired as an exclusion.
Exact input/result hashes and the uncommitted payload patch digest are in
`freeze.json`; no shared state, source files, commits, or pushes were changed.

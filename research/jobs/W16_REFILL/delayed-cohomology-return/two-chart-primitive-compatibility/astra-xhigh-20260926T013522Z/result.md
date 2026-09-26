# Polynomial Hamiltonian primitives have no independent two-chart mismatch

**AUTHOR-LEVEL — independent Astra xhigh review required.**
Consumer: W16_INTEGRALITY. Capsule: W16_REFILL/delayed-cohomology-return/two-chart-primitive-compatibility.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

**Result:** an all-degree gluing theorem for the literal q=1 rings. Once
polynomial primitives of the same full Hamiltonian equation exist separately
in the two rings, their difference is already in their intersection. For
nonzero constant forcing it is a polynomial in the unchanged P. Comparing
those primitives therefore cannot supply a further compatibility obstruction.
The genuinely unresolved issue is existence of polynomial primitives, including
all affine pole cancellations, rather than a mismatch between existing ones.
An explicit unbounded G>=3 rational control below tests precisely that gap.

## Current frontier, without repeating the completed row calculation

The reviewed common-root network gives the global Kummer exactness filter and
all-row recurrence. The reviewed next-kummer-forcing packet already derives
the next nontrivial moving-coordinate differential for every d>=4 in the
profile R=s^(d+1)(s-1)^(d-1), h=2, k=3, delta=d-1. The intervening row
vanishes identically. Its surviving gap is full same-array polynomiality.
The reviewed global volume-primitive argument also makes adjoining the
primitive of P dQ-kappa*s dt redundant after full J.

The theorem here concerns the *Hamiltonian equation* {P,Q}=F, including its
nonconstant first-integral freedom; it is not another volume-primitive or
Kummer-prefix calculation. It requires full polynomial primitives, and does
not silently replace them by rational or formal primitives.

## Exact common-field theorem

Over C, retain any of the reviewed q=1 embeddings

    S=C[s,t], T=C[u,c], u=1/s, c=s^n*t+beta(s),
    n>=2, beta in s*C[s], K=C(s,t)=C(u,c), I=S intersect T.

The overlap is exactly U=S[s^-1]=T[u^-1]. Its units are C* s^Z.
For a nonconstant P in I put D={P,-} in the source ordering (s,t), and
E=ker(D:K->K). Then there is a nonconstant H in I such that

    E=C(H), P=phi(H) with phi in C[z], and E intersect U=C[H].       (1)

Consequently, for any one F in K, if Q_S in S and Q_T in T satisfy

    D(Q_S)=F=D(Q_T),                                               (2)

then Q_S-Q_T lies in C[H] subset I. In particular **both Q_S and Q_T
already belong to I**. This is an existence implication, not an existence
claim: either one of the two local solution sets can be empty.

If F=kappa in C*, then phi is linear, E=C(P), and

    Q_S-Q_T in C[P].                                              (3)

Thus the permitted common-field constants for an actual nonzero-J pair are
exactly rational functions of P; overlap regularity reduces their difference
to a polynomial in P. All polynomial additions in P are indeed permitted.
The chart equation in (2) is precisely

    J_(c,u)(P,Q_T)=u^(n-2)*F,

with F transported through the fixed embedding, not reselected in the chart.

### Proof of the constants statement, including the generator

D is nonzero. Its constant field is the relative algebraic closure of C(P)
in K: differentiating a separable minimal polynomial proves one inclusion;
if a constant were transcendental over C(P), D would vanish on two
algebraically independent elements and hence on their algebraic extension K,
a contradiction. This relative algebraic closure is finite over C(P): choose
z transcendental over C(P) with K finite over C(P)(z); the degrees of finite
constant extensions inside K are bounded by that latter finite degree.

Let C_E be its smooth projective curve. A dominant rational map A2->C_E
restricts nonconstantly to a suitable affine line, giving a nonconstant map
P1->C_E. Riemann-Hurwitz gives genus(C_E)=0, so E=C(H_0) for a rational H_0.
Write P=f(H_0). The rational function f on P1 can have only one pole. Indeed,
if a,b were distinct poles, the function (H_0-a)/(H_0-b), with the usual
interpretation at infinity, would have valuation zero at every source prime:
a zero or pole would make f(H_0)=P have a pole there. A rational function
with all prime valuations zero in the UFD S is a nonzero constant. That
would make H_0 constant, a contradiction.

Choose H by a fractional-linear change taking that unique pole to infinity.
Then P=phi(H) for a polynomial phi. A pole of H on either affine chart
would be a pole of phi(H)=P. Normality (or the UFD valuation criterion) in
both S and T therefore gives H in I. This proves E=C(H) and the polynomial
composition in (1), without assuming P primitive or its fibres irreducible.

Now let r(H) belong to E intersect U, written as a reduced rational function
of H. If r has a finite pole at a, Bezout for its coprime numerator and
denominator implies H-a is a unit of U. Hence H-a=b*s^m. Membership in S
requires m>=0, and membership in T requires m<=0, since s^m=u^-m.
Thus H-a would be constant, impossible. So r is polynomial and (1) follows.
The only pole left for r on P1_H is infinity, which is allowed for a
polynomial; no affine prime of either literal chart has been discarded.

Finally Q_S-Q_T belongs to U and is killed by D. Equation (1) proves the
gluing assertion. When (2) has F=kappa!=0,

    phi'(H)*J_(s,t)(H,Q_S)=kappa

in S. Both factors must be units; phi is linear. This proves (3).

## What this does and does not say about delayed rows

A moving-coordinate coefficient primitive lives in a Kummer coefficient field;
a formal series of such primitives need not define a rational function in K,
let alone a polynomial in S or T. The theorem does not promote that series.
It applies once the full finite polynomial primitives in (2) exist. At that
point a mismatch cannot appear. Before that point the unresolved obligation
is the same-array finite termination and every literal membership row.

No endpoint is identified or removed: s=0 remains retained, u=0 remains the
missing-chart boundary, and all other affine source/chart divisors remain
in the polynomiality requirement. The proof uses the overlap only to classify
the *difference* of two already polynomial primitives, not to certify them.
It is uniform in q=1 profiles, including all surviving G>=3 profiles. It
asserts no q>1 source/cover identification or actual-chart admission.

## Hostile controls and a full rational G>=3 control

The familiar P=c=s^3*t+s, Q_T=u^2/2 control satisfies exact J=1 in the
source field but has Q_T=1/(2s^2), outside S. It omits a hypothesis of (2).
Conversely P=t, Q_S=-s has J=1 but Q_S=-1/u is not chart-polynomial.
The theorem does not infer the missing primitive in either direction.
The reviewed arbitrary-jet controls have both polynomial memberships but
nonconstant J; zero-J strict-tail controls have kappa=0. Neither supplies
the nonzero constant forcing required in (3).

Here is a stronger test of replacing polynomial primitives by primitives on
a generic target fibre. For every integer d>=4 and kappa in C*, set

    R=s^(d+1)*(s-1)^(d-1), Z=R*t^d, L=s*(s-1)*t,
    P_*=Z^2, Q_*=Z^3+1/(2Z)-kappa*L/(2Z^2).                     (4)

Z and L belong to the selected intersection I. Direct differentiation gives
{Z,L}=-Z, hence {P_*,Q_*}=kappa exactly. Both functions belong to
I[P_*^-1]. Their complete power identity is

    Q_*^2-P_*^3 = Z^2-kappa*Z*L+1/(4Z^2)
                  -kappa*L/(2Z^3)+kappa^2*L^2/(4Z^4).          (5)

At t=infinity their degrees and leading coefficients give precisely the
next-forcing packet's numerical profile p=2d, q=3d, w=2d, D=4d,
delta=d-1, A0=R^2, B0=R^3, G0=R^2, and G=gcd(d,deg R)=d.
The first forced residual coefficient is
G_delta=-kappa*R*s*(s-1), also the reviewed polynomial coefficient.
Thus full rational exact J, full power, common-field primitives and the
unbounded surviving leading profile can coexist. This is not a polynomial
source pair and is not an application of the source-degree theorem to one.

All failed endpoints are explicit. At generic points of source divisors
(t=0), (s=0), (s=1), Q_* has respective pole orders

    2d-1, 2d+1, 2d-3.

In the reciprocal chart

    Z=(1-u)^(d-1)*(uc-1)^d, L=(1-u)*(uc-1).

Q_* is regular near every point of u=0 because Z there is (-1)^d, a
nonzero constant. Its chart poles on u=1 and uc-1=0 have orders 2d-3
and 2d-1; the retained s=0 pole is outside this affine chart. No failed
membership is relabelled as a missing prime or erased by localisation.

There is even an exact certificate that first-integral freedom cannot repair
(4) into a source polynomial at this fixed P_*. In the same field,

    s=Z/(Z-L^d), t=(Z-L^d)^2/(Z*L^(d-1)),

so K=C(Z,L) and D_(P_*)=-2Z^2 partial_L. Every rational mate differs
from (4) by f(Z) in C(Z). At generic t=0, f(Z) has only powers t^(dj),
whereas the forced term in Q_* has exponent 1-2d and nonzero coefficient.
It cannot be cancelled. This fixed-P exclusion is also implied by P_*
being composite; its use here is solely as an exact hostile control with the
live delayed leading profile, not a new exclusion of deformed coefficient arrays.

The bounded exact oracle `verify.py` checks the original Jacobians, both
embeddings, inverse field maps, complete power identity, leading residual
terms and pole orders at d=4,5,7. A denominator mutant fails exact J.
A separate full-ring example with nonconstant forcing checks the positive
gluing behaviour. All checks pass. The all-degree statements above follow
from their displayed proofs and identities, not these finite samples.

## First gap, surviving suffix, and changed next action

**First gap:** for the same permitted finite P-array in a surviving strict
profile, obtain or exclude a full polynomial primitive with nonzero forcing
in each literal ring. The Kummer exactness and subsequent residue equations
do not imply this existence or finite termination. Control (4) exposes the
specific omitted prime-pole obligation even in the live unbounded profile.

**Surviving conditional suffix:** all reviewed Kummer exclusions and necessary
same-array differentials remain valid. If full local polynomial primitives
are eventually constructed, theorem (3) gives their compatibility automatically.
If every permissible lower P-array instead forces an uncancellable affine
pole in every rational primitive, the chosen profile is excluded. No such
uniform pole-persistence statement is proved here.

**Strongest next discriminator:** prove or falsify that uncancellable poles
persist under *all* allowed lower-array deformations, preserving exact J and
both endpoint memberships. The fixed-P control shows precisely what must be
tracked; generic-fibre exactness alone cannot do it. Retire the search for an
independent mismatch between already polynomial primitives in the q=1 rings.
Transfer (1)-(3) across every q=1 profile through the controller; do not
transfer them to q>1 without a separate field and overlap-units argument.
No chart admission, reciprocal integrality, W16 or JC2 conclusion is claimed.

Input-only correction for the lead: in `next-kummer-forcing/result.md`, the
converse coordinate formula should read v=s*(s-1)/T, not T/(s*(s-1)).
The displayed T=s^2*v^(d-1) gives T*v=s*(s-1). The K=C(v) conclusion
and ds/T=d*dv identity survive; this packet does not use the incorrect formula.
No predecessor file was edited.

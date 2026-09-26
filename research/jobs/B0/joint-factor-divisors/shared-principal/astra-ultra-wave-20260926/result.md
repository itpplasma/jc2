# Shared principal function: affine lifting no-go

Consumer: `B0_NEW_GLOBAL_INPUT`. Job: `B0/joint-factor-divisors/shared-principal`.
Base commit: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Status: worker evidence; not independently reviewed or promoted.

## Frozen frontier

**Terminal candidate.** For one polynomial Keller pair P,Q in C[x,y],
J(P,Q)=kappa!=0, beta!=0, coprime 1<r<s, and the complete literal
T=Q^r-beta^r P^s, determine whether the common Bezout rational function
z=P^a(Q/beta)^b, ar+bs=1, forces a cross-factor relation beyond
P_i=z_i^r, Q_i=beta z_i^s and componentwise principal-divisor identities.

**Established inputs.** The affine irreducible factors of T are pairwise
comaximal. A=S/(T) is their product, and its normalization is the etale
pullback B=S[z]/(P-z^r,Q-beta z^s). Its conductor is z^M B,
M=(r-1)(s-1). These supplied inputs are used with all factors retained.

**First gap.** A shared rational ambient representative or its integral
restriction is being treated as an additional global polynomial constraint.

**Falsifier.** An exact polynomial Keller calibration already has a
nonpolynomial ambient z; localized exact-J controls retain the repaired
principal/lifting conditions while positive finite ramification persists.
The controls are not polynomial Keller sources and are never combined.

**Forbidden inferences.** Ambient normality does not imply quotient
normality. Affine conductor compatibility does not settle infinity. A
localized exact-J source is not a polynomial plane source. Conductor or
divisor compatibility supplies no sign for the archived defect.

## Variant 1: ambient normality and the shared rational function

Since J(P,Q) is nonzero constant, P and Q are nonconstant and coprime:
a common irreducible divisor would divide their Jacobian. For coprime
r,s>1 every Bezout pair ar+bs=1 has one negative exponent. Thus the actual
ambient rational function z has a nonempty pole divisor, because div(P)
and div(Q) have disjoint prime support. In particular z is not in S.
Already P=x, Q=y, r=2, s=3, beta=1 gives z=y/x. The ambient plane is
normal, but the cusp quotient C[x,y]/(y^2-x^3) is not; z is integral only
after restriction to the cusp. The equation z^r=P holds in the normalized
quotient, not in the ambient function field.

Changing the Bezout pair changes the ambient rational representative by a
power of P^s/(Q/beta)^r, which is 1 only on T. Thus the ambient extension
itself is not canonical. On every normalized component the restriction is
canonical: P_i=z_i^r and Q_i=beta z_i^s determine z_i uniquely because
an ambiguity would be both an r-th and an s-th root of unity.

This defeats the inference from a common ambient rational formula plus
ambient normality to polynomial z. The repaired question is exact lifting
of regular tuples from B to A and then to S.

## Variant 2: exact polynomial lifting on the complete reduced carrier

Let A_i=S/(T_i), B_i its normalization, and B=product B_i. The exact image
of S in B is product A_i. Indeed the pairwise-comaximal ideals (T_i) give
A=S/(T)=product A_i, and S maps onto A. Therefore a tuple (b_i) lifts to
one polynomial in S if and only if each b_i belongs to A_i. There is no
additional cross-factor condition at this level. This also handles
independent constants: CRT idempotents realize independently prescribed
constants on all components. Divisor identities lose scalar constants;
the exact P,Q relations restore those constants separately, without a new
cross-factor restriction.

There is a more explicit exact test. For f,g in S with g coprime to T,
the rational class f/g lifts to a polynomial modulo T if and only if

    f belongs to (g,T).

This is just f-gH in (T) for a candidate H in S. CRT makes it equivalent
to f belonging to (g,T_i) for every i. Applying it to the calibration
z=y/x gives y not in (x,y^2-x^3)=(x,y^2), whereas z^2=x and z^3=y lift.

For an arbitrary b in B, all remaining membership conditions are finite
cusp conditions. At every retained point p with P=Q=0, etaleness gives
completed rings C[[z^r,z^s]] inside C[[z]]. Since the conductor is z^M B,
M=(r-1)(s-1), b belongs to A exactly when its local z-expansion at every
such p has zero coefficient at every numerical-semigroup gap
n not in <r,s>, 0<=n<M. This is sufficient as well as necessary: the
finite module B/A is supported at those points, and completion detects
its local vanishing. There are no other affine singularities, since the
pullback is etale over the smooth cusp locus. Conditions at distinct
retained cusp points are separate. In particular z fails to lift whenever
there is a retained cusp point, while z^M B always lifts. If the retained
cusp fibre is empty, A=B and every normalized regular function lifts.
The exceptional smooth cases r=1 or s=1 have M=0 and polynomial z directly.

This is a repair of ambient-normality reasoning into a correct exact
lifting criterion; it still supplies no boundary sign.

## Strong repair control: closed full carrier, actual escape at infinity

Use the single rational source on D(x)

    P=x^2-1,   Q=(x^2 y-1)/(2x^3),   J(P,Q)=1,
    Q^2-P^3=h/(4x^6),
    h=(x^2 y-1)^2-4x^6(x^2-1)^3.

The entire plane curve h=0 lies in D(x), because h(0,y)=1. It is
irreducible: as a primitive quadratic in y its discriminant is
16x^10(x^2-1)^3, which is not a square in C(x). Thus h is the complete
literal rational-source carrier, not a selected subunion of its factors.
Its normalization is

    x^2=z^2+1,   y=2xz^3+x^(-2),   x!=0.

This ring is smooth and finite over the carrier, has the same function
field (z=Q/P), and hence is its normalization. A complete parametrization is

    x=(u+u^(-1))/2,   z=(u-u^(-1))/2,
    y=2xz^3+x^(-2).

The full compact normalization is P^1_u. Retained cusp points are u=+/-1,
where z=0 and (x,y)=(+/-1,1). The complete omitted set is u=+/-i,0,infinity.
At u=+/-i, x has a simple zero, z maps to +/-i with ramification e=2,
and y has a double pole. These missing finite-z points genuinely escape
the affine source plane. At u=0,infinity, z has a simple pole (e=1),
and y has a pole of order 4. No excluded point or branch is discarded.
This is still a rational ambient source, not a polynomial Keller pair.

Nevertheless both output restrictions lift polynomially on the full
closed carrier. Put

    Aaux=-2y+x^2 y^2-4x^4(x^2-1)^3,   h=1+x^2 Aaux,
    q0=(x^2 y-1)x Aaux^2/2 in C[x,y].

Since x is a unit on h=0 and q0=Q(h-1)^2, q0 restricts to Q. Thus P and
Q on all of the carrier simultaneously have polynomial representatives.
But EVERY polynomial q with this fixed P satisfies

    J(P,q)=2x*(partial q/partial y),

so it cannot be a nonzero constant. Curvewise polynomial lifting, ambient
normality, complete retained cusp data, and all boundary divisor data do
not detect this off-carrier obstruction.

Replacing Q by q0 is only a negative mutation, never a new Keller source:
T0=q0^2-P^3 is divisible by h but has a nonconstant cofactor of total degree
36 (T0 has degree 48 and h degree 12). The full factor support of T0 is
therefore larger. We make no transfer from all h branches to all T0 factors.

## Separate two-factor calibration

The supplied control on D(x*(x^2+1)) is checked separately:

    w=x^2+1,   P=w^2,   Q=w^3+y/(4xw),   J=1,
    Q^2-P^3=y(y+8xw^4)/(16x^2w^2).

The canonical normalization parameter Q/P restricts to w on y=0 and to
-w on y+8xw^4=0. Thus its constants/signs must not be silently identified.
Both factors have a missing x=0 point with e=2, mapping respectively to
z=1 and z=-1. Each factor also omits x=+/-i and its infinity point. There
is no retained centered cusp fibre. This control tests shared rational
restriction across all factors; it is not combined with the preceding
one-factor control. The certificate verifies its exact J, full
factorization, and both canonical parameter restrictions.

## Ambient divisor and intersection scope

On every complete normalized component the exact multiplicative identities
already give ord(P)=r ord(z), ord(Q)=s ord(z) at every retained and missing
point, including infinity. A principal-divisor restriction of the shared
Bezout monomial gives that same relation. No finite intersection constraint
between distinct factors exists, because the affine factors are disjoint.
Intersections on a compactification can retain extra ambient leading-term
and incidence data; this packet does NOT prove those data are redundant.
It proves that ambient normality and unrestricted affine polynomial
lifting do not provide the missing constraint. The archived defect formula
Delta=e/gcd(e,I)-1 and the global sign remain untouched.

## Outcome and independent review handoff

**Result:** scoped no-go plus an exact membership criterion. Retire the
inference that a common principal rational representative, ambient
normality, or unrestricted polynomial lifting from the complete reduced
carrier supplies a cross-factor sign. Two distinct versions were tested:
normality/parameter lifting, then conductor-compatible polynomial lifting,
with the closed-carrier rational-source repair as its stronger falsifier.

**Evidence:** universal CRT and local-conductor proofs above; exact oracle
`certificate.py` and its compact `certificate-output.json`. The oracle
checks polynomial calibration, two distinct localizations, ideal membership,
full closed-carrier normalization and boundary, and the negative q0 mutation.
The semigroup examples (2,3),(3,5) illustrate the general conductor input;
they are not a finite-cutoff proof. Arithmetic is exact over Q, extending
to Q(i) only for named boundary points. Certificate runtime is bounded and
no numerical approximation is used.

**First gap:** a new source-derived condition must enforce polynomial
extension with J=kappa on the whole plane, including off the chosen curve,
or provide genuinely additional simultaneous infinity/degree data.
No such condition is derived here.

**Surviving suffix:** an independently proved extra condition connecting
that ambient requirement to exclusion or compensation of positive finite
ramification could still feed B0_GLOBAL_SIGN. The known scalar divisor
balances and curve-ring membership alone do not construct it.

**Nonclaims:** no polynomial Keller counterexample; no no-go for all global
infinity geometry; no B0 closure; no source assembly; no promotion.

**Next distinct test:** fix one actual source degree filtration or actual
simultaneous infinity model and formulate a bounded-degree restriction map
S_{<=D} to product A_i. Unlike unrestricted CRT, its image can have joint
constraints. A useful next packet must derive D or the infinity conditions
from the same actual polynomial P,Q and show that its cokernel class
controls the boundary defect. Arbitrarily choosing D would add a hypothesis.

## Provenance

Authoritative job loaded through `scripts/proof_context.py job`.
Mathematical-contract source-transfer and exact-computation rules were read.
Reviewed boundary wall read exactly with
`git show c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md`.
Idea-bank B0-I001 and B0-I010 were considered as UNREVIEWED conjectures only;
no bank entry supplies an established premise. The conductor/CRT inputs
were supplied by the lead and reconstructed in the arguments above.
The result is worker evidence awaiting fresh independent Luna review.

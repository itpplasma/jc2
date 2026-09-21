# Fixed-ray generation, including the previously omitted k=1 endpoint

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Source pin: jc2@a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784.
Owner: UNION-CORE/radial-corridor-a6faf3ea-astra only.

## EXACT TARGET

Let r>k>=1 be coprime integers, with k ODD. In one target frame put

    C0=(t^r,t^(r+k)),
    C1=(1+u^r,u^(r+k)+(1+k/r)u^k),        D=C0 union C1.

Theorem A. Two explicitly based full local groups, at v0=(0,0) and
v1=(1,0), generate pi1(C^2 minus D). Consequently D cannot be the COMPLETE
nonproper divisor of an actual polynomial plane Keller source of original
field degree mu>1. No bound on mu is imposed. All r>=2 are covered when
k=1, including the two-cubic test used in RED-cycle-bridge-X.

This is not a theorem about one component inside a larger unspecified
nonproper divisor. The number 2r of projection punctures is not mu.

## FIRST UNSUPPORTED BRIDGE AND ITS REPLACEMENT

The earlier negative-contact packet constructs an inverse-image arc for
k>=2 and explicitly leaves k=1 unclaimed. We do not extend its arc-count
argument to k=1. Instead, on the literal interval 0<x<1 the two polygons
have disjoint FIXED rays when k is odd. Their complete geometric meridian
systems therefore transport without a crossing or a pure-braid correction.
Neither the unreviewed contact-cover gluing theorem nor AB4 is used.

## 1. Exact equations and normalization

Write c=k/r. The reduced component equations are

    H0=y^r-x^(r+k),
    H1=y^r-(x-1)^k(x+c)^r.

These are irreducible: over C(x), the indicated normalizations have degree
r, since t^r=x and t^k=y/x, respectively u^r=x-1 and u^k=y/(x+c), recover
t or u in the function field using gcd(r,k)=1. The displayed divisions are
only function-field calculations. Each parameter is integral by its monic
rth-power equation, so these are finite birational A1 normalizations.
The curves are distinct since (0,0) lies on C0 but not C1.

At v0 and v1 exactly one component occurs and has exactly one analytic
branch. For v1 this follows from the unique normalization preimage u=0;
its local orders are r,k, and x+c is a unit. In particular v1 is SMOOTH
when k=1. Other singular points are not removed from D or from its source
ledger. For example C1 has an ordinary r-fold point at (-c,0), outside
the selected interval.

## 2. The actual simultaneous stems

For real 0<x<1 define positive real numbers

    A(x)=x^(1+k/r),        B(x)=(x+c)(1-x)^(k/r).

The 2r vertical roots of D are exactly

    A(x) exp(2*pi*i*j/r),
    B(x) exp(pi*i*k/r) exp(2*pi*i*j/r),     j=0,...,r-1.

The angular residues, in units pi/r, are respectively EVEN and ODD.
Thus all 2r rays are distinct, for every x in this interval. No root is
zero, and no roots of either colour or different colours collide there.
The section s(x)=(x,0) avoids D on the entire open interval.

Take the global basepoint b=(1/2,0). At x=1/2 choose one small positive
meridian of each puncture with a radial stem from y=0 along its own ray.
Their union is an embedded star, and these meridians generate the full
vertical fibre group. To justify this without a marking convention, thicken
the star and the small puncture circles to a connected planar regular
neighborhood. Its complement in a large disk is a boundary collar after
cuts along the stems; van Kampen gives the free basis of 2r meridians.

On any compact subinterval, move the endpoint of each stem by the positive
radius A(x) or B(x), keeping its ray fixed. Small puncture circles can be
chosen continuously and disjoint. These are literal homotopies of based
loops in the TOTAL complement, with basepoint s(x); they identify each
meridian along exactly the section connector, not up to arbitrary whiskers.
Equivalently use disjoint narrow sectors about the rays and radial isotopies
there, fixing y=0 and the exterior of a sufficiently large disk.

As x tends to 0, all colour-0 punctures and their complete radial stems
shrink to v0, while B(x) tends to c>0. As x tends to 1, all colour-1
punctures and their stems shrink to v1, while A(x) tends to 1.
Choose sufficiently small epsilon>0 and local balls U0,U1 around v0,v1.
All colour-0 meridians at epsilon lie in U0 minus D, and all colour-1
meridians at 1-epsilon lie in U1 minus D.

Define tau0 and tau1 to be the actual section paths from b to
(epsilon,0) and (1-epsilon,0). Let Kj be the local group image based by
tauj. The preceding homotopies give, in ONE fundamental group,

    every initial colour-0 meridian belongs to K0,
    every initial colour-1 meridian belongs to K1.

## 3. Fibre surjectivity and ordinary generation

H0*H1 is monic in y. Its vertical discriminant has finitely many zeros.
Over their complement the projection is a locally trivial punctured-line
bundle. A continuous global section is obtained by choosing positive real
y larger than 2 plus the sum of absolute values of the nonleading monic
coefficients. The elementary root bound ensures it avoids D.

Any loop in the total complement can be perturbed off the finitely many
exceptional vertical fibres. The group there is generated by fibre loops
and section lifts of base loops. The latter contract in the total
complement via the global section. Hence any regular vertical fibre
surjects on pi1(C^2 minus D). This argument includes the full divisor,
not just its restriction over the real interval.

The two local groups contain the entire initial fibre generating system.
Therefore <K0,K1>=pi1(C^2 minus D), as ordinary subgroup generation.

## 4. Original-source budget in those same frames

Suppose D is the COMPLETE divisor of an actual Keller map F. Use its
original normalizer, sheet carrier Omega of size mu, e0,e1>0, all finite
branch multiplicities and actual defects. C/287 sections 2--4, reviewed by
C/288, give

    e0+e1+sum_(p in S) Delta_p=mu-1,          Delta_p>=0.

Include v0,v1 in S. Transport the actual source-point sets Aj over vj
with tauj, exactly as for Kj. Then Kj fixes Aj pointwise and

    |Omega minus A0|+|Omega minus A1|
      = e0+e1+Delta_v0+Delta_v1 <= mu-1.

Their intersection is nonempty. Since K0,K1 generate the actual transitive
sheet action, they cannot have a common fixed sheet for mu>1. Contradiction.
Each component is counted ONCE. All unselected intrinsic and mutual points
remain in S and contribute nonnegative defects; none is silently discarded.

## 5. Complex affine copies and the two-cubic application

The conclusion includes

    C0=(A+t^r,B+g*t^(r+k)),
    C1=(A+a+u^r,B+g*(u^(r+k)+(1+k/r)*a*u^k)),  a*g!=0,

for arbitrary complex a,g,A,B. Choose lambda with lambda^r=a. The target
map (x,y) -> ((x-A)/a,(y-B)/(g*lambda^(r+k))) and parameter scalings
by lambda give the displayed model. Its target inverse is
(X,Y)->(A+a*X,B+g*lambda^(r+k)*Y), so this is a lawful transport.

For r=2,k=1,a=-3,A=B=0,g=1 the original equations are precisely

    y^2=x^3,        y^2=(x+3)(x-3/2)^2.

Thus the entire field-degree range of Fable's literal two-cubic test bed
is excluded, subject to fresh review of this short new proof. No GAP scan
or old Hurwitz-word dictionary is used. This does not prove the general
existential cycle-holonomy assertion X_i^E.

## Controls, provenance, and boundary

Even k gives coincident rather than disjoint rays, so section 2's no-crossing
proof does not cover it. Dropping coprimality can make the normalization
nonbirational. Independent rewhiskering can turn an S3 generating pair
(12),(23) into two copies of (12); our section homotopies prohibit that.
Replacing the sharp budget mu-1 by mu destroys the intersection conclusion.
These are the named mutation targets of the accompanying exact checker.

Frozen consumer blobs: C/287 0cdd83ccdd375743d361b5ec4d14ff4182b9513d;
C/288 db6f86eafde5aef79f1e3ad05f3a415339578f3e. The full actual-source
prerequisites in C/201--202 and C/126 remain those of C/288. The geometry
in sections 1--3 is proved here and does not consume an author-only source
reconstruction or a deformation at infinity. Novelty is unassessed.

The universal intersecting-nongraph producer remains OPEN. The general
radial-corridor continuation is a separate candidate. Independent review
must check the star basis, endpoint shrinking and actual source composition.

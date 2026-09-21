# Complex two-cusp trigonal curves: a marked real deformation

21 September 2026. AUTHOR candidate; independent review required.
Consumer: C244--245 real-trigonal source transport, not a new Keller map.

## Claim

Let (p0,q0) have coprime degrees (3,s), s>3, and suppose its image has
exactly two finite unibranch singularities of types A_(2a), A_(2b), a,b>=1,
with every other finite singularity an ordinary node. Then that image
cannot be the COMPLETE nonproper divisor of a plane Keller map of generic
degree mu>1.

The new step is a marked ambient deformation to a real member. It is not
the false inference that an abstract group isomorphism preserves retained
tests. Nor is a deformed polynomial Keller map asserted to exist.

## 1. A real-defined affine coefficient space

Coprimality makes the parametrization finite birational. The two singular
parameters exhaust the two zeros of p0', so both are simple. An affine
parameter change and an affine first-target change put

    p=t^3/3-t^2/2, with critical parameters 0 and 1.

Scale the second target coordinate to make q monic of degree s. All these
are lawful complex target automorphisms, preserving the actual source and
generic degree and transporting the complete nonproper divisor by equality.

At c=0,1 put kappa_c=p''(c)/2 and choose the convergent local coordinate

    w_c=(t-c)*sqrt((p(t)-p(c))/(kappa_c*(t-c)^2)),

with the square root having constant term 1. Its Taylor coefficients and
those of its inverse are real. Thus p-p(c)=kappa_c*w_c^2. The branch has
type A_(2a) at zero precisely when the odd coefficients of q(t(w_0)) below
2a+1 vanish and its coefficient of degree 2a+1 is nonzero; the analogous
condition at one uses b. Arbitrary even coefficients are allowed. This is
the same transverse multiplicity-two criterion as C214/C215.

Let L be the affine space of all monic degree-s polynomials satisfying just
these finitely many odd-coefficient VANISHING equations. Its equations are
real affine linear, and it contains the original q. A consistent real linear
system with a complex solution has a real solution, so L is the
complexification of a nonempty real affine space. Its real points are Zariski
dense, including the dimension-zero case.

## 2. The exact-profile open set is connected and has real points

Inside L require the two first nonzero odd coefficients to remain nonzero,
and require

    q(3/2)!=q(0),       q(-1/2)!=q(1).

These ensure the endpoint germs keep their exact A types and have no third
normalization preimage. The endpoints have distinct p-values automatically.
Every other parameter is immersive because p' is nonzero there.

Require all other collisions to be exactly two transverse branches. These
conditions define a Zariski-open subset U of L containing the given q.
Here is the needed no-escape justification for this usual discriminant
description. Over a compact coefficient neighborhood and |u| large, the
three roots of p(t)=u satisfy uniformly

    t_i=(3u)^(1/3)*(omega_i+O(|u|^(-1/3))),
    q(t_i)=(3u)^(s/3)*(omega_i^s+O(|u|^(-1/3))).

The omega_i are the three cube roots of unity. Their s-th powers are
distinct because gcd(3,s)=1. Thus no branch collision can escape to infinity
in a bounded coefficient neighborhood. Away from the fixed endpoint germs,
the failure conditions are algebraic equal-image, zero-tangent-determinant
or triple-image equations on a finite-type incidence space; properness of
their projection locally, including the just-checked infinity boundary,
makes their image closed. Near the endpoint germs the fixed nonzero odd
coefficient gives the prescribed isolated branch and excludes extra nearby
collisions. Equivalently compactify the incidence and remove only these
fixed diagonal endpoint components. Hence the ordinary residual locus is
Zariski open, not merely a chosen real open set.

The whole definition is invariant under conjugation. A proper complex
algebraic subset of a real affine space cannot contain all its real points.
Therefore choose q_R in U with real coefficients. Every nonempty Zariski
open subset of a complex affine space is path connected; choose a piecewise
smooth path in U from the original q to q_R. This is not the assertion that
an arbitrary equisingular moduli space is connected: U is specifically an
open subset of the single displayed affine linear space L.

## 3. Marked ambient isotopy, including infinity

Along this path the endpoint branches have fixed types A_(2a), A_(2b).
The other nodes move without collisions; after lifting labels along the
interval their two normalization preimages vary continuously, locally
analytically. Their number is constant: every member has total affine delta
s-1, and the endpoints contribute a+b. Thus there are s-1-a-b nodes.

The projective parametrization is of degree s with one normalization point
at infinity. In its infinity chart the orders are (s-3,s); coprimality gives
one fixed Puiseux pair. For the PAIR consisting of the curve and the line at
infinity the mutual intersection multiplicity is the fixed integer s.
Leading coefficients never vanish. Consequently the same embedded
resolution sequence applies locally in the coefficient path, both at the
finite singular points and to this pair at infinity.

One concrete simultaneous-resolution construction is to follow the usual
point blowups of a parametrized branch: subtract its tangent, divide by
the lower-order coordinate, and continue the Euclidean/Puiseux algorithm.
At each stage the next centre is a section analytic in the coefficients;
the characteristic nonzero coefficient prevents a change of the resolution
pattern. At a node one blowup separates the two branches. At infinity use
the same algorithm for the curve together with the fixed infinity line.
Shrink parameter neighborhoods so the distinct centres do not collide.
The prescribed cusp odd coefficients and fixed infinity Puiseux pair supply
exactly these nonvanishing conditions. This gives a family of smooth proper
resolved surfaces with a relative SNC divisor whose components and crossing
strata are submersions.

On each such neighborhood choose a horizontal vector field tangent to all
SNC strata and to the labelled infinity divisor; a partition of unity
patches local fields. Properness gives its flow over a small parameter
interval. The resulting diffeomorphism preserves exceptional components
and each exceptional connected fibre of the blowdown. It therefore descends
to a homeomorphism of (P2, curve union line at infinity), isotopic to the
identity along the parameter interval. Concatenating the finitely many
local trivializations along the compact path yields

    h:(C^2,C_original) -> (C^2,C_real).

The construction follows the complex-oriented normal disks continuously.
It preserves positive branch meridians, local complement subgroup inclusions,
normal peripheral tubes, and the labelled endpoint branches. It is much
stronger than an unmarked complement-group isomorphism.

For comparison with classical literature: Parusinski--Paunescu,
*Arc-wise analytic stratification, Whitney fibering conjecture and Zariski
equisingularity*, Theorems 2.1--2.2, describe local triviality via uniform
Puiseux data and interpolation. Primary text inspected:
https://math.univ-cotedazur.fr/~parus/publis/WhitneyFibration5.pdf .
The above resolution argument must itself be audited, especially the
relative infinity LINE marking and descent through blowdown; the citation
does not excuse those global checks.

## 4. Carry the ORIGINAL source labels, do not deform a Keller pair

Assume the original curve is the complete nonproper set of an actual Keller
map. Apply h to the target of its complement cover, keeping its original
sheet set. Carry along every retained test, positive meridian, local group
inclusion and peripheral subgroup via this SAME homeomorphism. Retained
local systems and their peripheral invariance are thus unchanged records.
Local numbers of retained source points and the source Euler ledger are
unchanged as well. No assertion that h composed with the Keller map is
holomorphic or polynomial is made or needed.

Apply the geometric construction of C244 to the real target. Its joint
generation and local normal-torus argument use only the marked topological
data just transported. Equivalently pull its based paths back by h^-1 and
apply the conclusion on the ORIGINAL actual source. We obtain local groups
K0,K1 with <K0,K1>=G and one retained set R of size d, with

    n0=|Fix(K0) intersect R|,  n1=|Fix(K1) intersect R|.

For mu>1, transitivity makes their fixed sets disjoint, hence n0+n1<=d.
The original source Euler equation, with N=s-1-a-b nodes, remains

    1=N*mu-(1+2N)*d+n0+n1+N*(2d-mu)=n0+n1-d.

Contradiction. This proves the stated complete-divisor exclusion if the
marked simultaneous-resolution construction above passes independent audit.

## Boundaries

No special degree bound, finite enumeration, equality of analytic moduli,
or existence of a real original Keller map is used. The argument excludes
only the stated coprime trigonal two-unibranch-plus-nodes stratum. It does
not cover a repeated critical point of p, noncoprime infinity, additional
nonordinary multibranch singularities, or reducible complete divisors.
Novelty unresolved. All source imports retain their C244--245 scopes.

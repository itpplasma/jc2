# Sole-active quartic A4+2A2 sources with arbitrary smooth contacts

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Frozen base: a1ddb6b5f19458649f805e5f776c363799fd6e15. Mode REPAIR.

## Exact theorem

Let a hypothetical noninvertible plane Keller map have sole irreducible
active target support B. Suppose its normalization has polynomial
parametrization (p,q), deg p=4, deg q=s odd, s>=17, with p' having three
simple roots. Suppose their images are distinct isolated unibranch
singularities A4,A2,A2, and every other finite singularity is a contact of
exactly two smooth branches. Then this source is impossible under the
reviewed original-normalizer branch-separation and saturation contracts.
Inactive components of the complete nonproper divisor are permitted.
Distinct critical VALUES of p are not required.

This is a source exclusion at the displayed admission hypotheses. It does
not prove arbitrary quartic admission, cover other cusp profiles or low
degrees, exclude multiactive supports, close row 8c, or prove JC2.

## Imported reviewed interfaces

1. `r7-quartic-hermite-deformation/proof.md` and its Luna Low review give
   fixed-jet nodal deformation and the full marked F4 contact quotient
   when critical values are distinct. Section 1 below removes only that
   restriction for the present profile.
2. `quartic-unbounded-marked-transport/proof.md` and its Luna Low review
   give, for every odd s>=17, the full-complement inequality for the
   resulting nodal carrier, allowing repeated critical values.
3. `research/connector-20260923/multi-active-saturation/proof.md` and
   `review-luna/review.md` give branch factors on disjoint sheet supports
   in the ORIGINAL finite normalizer, zero defect for smooth branch
   factors, and the saturated active-support Euler budget. These statements
   retain every index-one omitted prime. They are applied to that original
   source, never to a deformed polynomial map.

The first two packet names in this list are relative to
`research/coord-20260924/`. Frozen dependency hashes accompany this proof.

## 1. Nodal deformation with repeated critical values

Label the A4 parameter c0 and A2 parameters c1,c2. Set

    R=(t-c0)^6 (t-c1)^4 (t-c2)^4,  q_h=q+R h,
    H={h in C[t]: deg h<=s-14}.

Here dim H>=4. Multiplication by R preserves the cusp jets through order
five at c0 and three at c1,c2. In the Morse coordinate for p at each
simple critical point, these preserve the first nonzero odd term and
hence the stated cusp type. All three cusp images are fixed.

On the regular off-diagonal equal-p curve, the two equations for an
equal-q pair with equal dq/dp impose two independent linear conditions
on h, by cubic Hermite interpolation. Their incidence has dimension at
most dim H-1. Triple equal-image incidences likewise impose two independent
conditions over a one-dimensional equal-p parameter space, by degree-two
value interpolation. Generic h avoids both bad incidence projections.

It remains to check the only place where the prior producer used distinct
critical values. If p(ci)=p(cj), their cusp images stay distinct because
their q-values are fixed and were distinct initially. A regular parameter
t over a critical value has R(t)!=0, so coincidence with any cusp image
excludes a proper affine hyperplane of H. There are only finitely many
such parameters and images. Collisions among regular parameters in these
fibres were already included in the regular-pair/triple incidences.
Thus the same dense open good set exists without distinct critical values.
It meets arbitrarily small balls about h=0; retain the nonzero top
coefficient to keep degree s. Finiteness follows from p, birationality
from gcd(4,s)=1. All remaining finite singularities are nodes.

There is no hidden boundary from regular diagonals: p is locally injective
near each regular parameter by the inverse function theorem, uniformly
in a small coefficient neighbourhood. This also excludes partial regular
diagonals in triple incidences. At critical diagonals the preserved first
nonzero odd cusp coefficient prevents extra nearby collisions. Infinity
has one fixed coprime pair (s-4,s) and contact s with the infinity line;
nonzero leading coefficients prevent collisions from escaping there.
This explicitly incorporates the regular-diagonal clarification required
by the unbounded marked-transport review.

## 2. One marked quotient, retaining the original action

Every remaining original branch is a graph over x=p because its parameter
is regular for p. At a two-branch contact of order n, choose a pair disk
disjoint from the other fibre points and one fixed external connector.
Its braid in the common F4 reference frame is gamma sigma^(2n) gamma^-1.
Small nodal deformation splits it into n nodes with the same boundary
braid. The embedded B2 Artin relations replace the old contact relation
by the commutator [r,s]=1 of those same based branch meridians.

Different contact points in the same x-fibre use disjoint pair disks:
overlap would give a triple image. Cusp points in that fibre are distinct
from those contacts and from one another, so their disks are also disjoint.
The fixed jets retain their local braids. This is precisely the reviewed
F4 quotient construction; coincident x-values only require using these
disjoint disks simultaneously. With all external connectors transported,

    G_h = G_B / <<[r_j,s_j] for the original contacts j>>.

The quotient retains all three actual based cusp subgroup images and a
positive generic meridian. In the original source representation rho,
branch separation gives disjoint supports to r_j and s_j. Hence they
commute, rho factors through G_h, and its image and transitivity remain
unchanged. No new source realization is assumed for the perturbed curve.

## 3. Negative and positive defect in the same action

Write mu for the original sheet degree and w for a positive meridian's
support. Let K0,K1,K2 be the three transported cusp groups, and set
delta_i=|supp rho(K_i)|-w. The reviewed unbounded nodal marked-frame
theorem applies to B_h. It supplies four generating positive meridians
g1,...,g4 with cusp groups the consecutive pair subgroups. In this very
action their union covers all mu sheets, while adjacent cusp supports
share the support of g2 or g3, of size w. Thus

    mu <= sum_i |supp rho(K_i)| - 2w
        = w + delta_0 + delta_1 + delta_2.              (1)

In the ORIGINAL finite normalizer take its etale saturation U, and let u
count the index-one omitted primes. Its reviewed budget is

    w + sum_y Delta_y = mu - 1 - u.

At an isolated cusp, Delta_y=delta_i. At every other point the branches
are smooth: each branch factor is cyclic with support w, and distinct
branch factors have disjoint supports even at a tangency. The local
budget therefore gives Delta_y=0. Consequently

    mu - w - delta_0 - delta_1 - delta_2 = 1+u > 0,    (2)

contradicting (1). Inactive decorations are filled in U; they are neither
deleted from this ledger nor introduced as extra punctures in G_B.

## Scope, controls, and novelty

The new assembly removes the nodal-only hypothesis from the reviewed
unbounded A4+2A2 quartic source exclusion. The only added deformation
detail is treatment of repeated critical values; cusp images remain
distinct. The neighbourhood and dirty-frame controls do not carry the
reviewed full-complement frame or this one marked quotient. No inference
from an abstract group isomorphism or independently conjugated cusp
subgroups is used. The dimension-two input is the plane-curve complement
and its original-plane saturated Euler/branch contract, not a
dimension-free normalization assertion. No finite computation is needed.

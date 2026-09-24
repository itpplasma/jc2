# Quartic fixed-jet nodal deformation: a uniform producer

24 September 2026. AUTHOR-PROOF; independent review required.
Base e39a9f6f4b80f6e6ba16d90effbc9971315e6e80.
Mode REPAIR. No source exclusion is claimed.

## Carrier and result

Let p in C[t] have degree four and three distinct simple critical points
c1,c2,c3 with distinct critical values. Let nu=(p,q) be finite birational,
deg q=s odd, and suppose each critical image is an isolated unibranch
A_(2ai) point, ai>=1, with no other normalization preimage. Assume every
other singularity is a contact of exactly two smooth branches. Set

    R(t)=product_i (t-ci)^(2ai+2), D=deg R=2 sum ai+6.

If s>=D+3, q admits arbitrarily small degree-s polynomial deformations
preserving all its jets through order 2ai+1 at ci, preserving the exact
three cusp germs' analytic types, and having only nodes elsewhere.
The deformations have the form q_h=q+R h, deg h<=s-D.

In particular this supplies an unbounded higher-projection producer beyond
the reviewed r=3 theorem, including the three ordinary-cusp carrier at
every odd s>=15. This is an exact target-curve carrier; no claim is made
that a hypothetical Keller source must enter it. Prior projection-three,
shared-end multi-component, and LC-k exclusions are not contradicted.
Any actual-source subclass already eliminated by those imports should
be subtracted before using the result. No concrete surviving source passport
is asserted here.

## Proof by Hermite interpolation

At a simple critical point ci, choose an analytic Morse coordinate z with
p=p(ci)+z^2. The germ is A_(2ai) precisely when, after subtracting its even
analytic part in z, q has first odd term of degree 2ai+1. Perturbing by a
function of order at least 2ai+2 in t-ci preserves this condition and its
nonzero leading odd coefficient. The proposed R h has that order.

Consider the smooth affine collision curve

    X={(t,z): p(t)=p(z), t!=z, p'(t)p'(z)!=0}.

Smoothness follows because the gradient of p(t)-p(z) is nonzero. Each
component has dimension one. A collision is nontransverse exactly when

    q_h(t)-q_h(z)=0,
    q_h'(t)/p'(t)-q_h'(z)/p'(z)=0.                 (1)

For each fixed (t,z) in X these are two independent affine linear conditions
on h. Indeed degree<=3 Hermite interpolation prescribes h(t),h'(t),h(z),
h'(z) arbitrarily. Multiplication by R gives invertible triangular maps
on these first jets, because neither t nor z is a critical point. The two
linear functionals (1) on these four jets are independent. Hence the bad
incidence has dimension dim(H)-1, where H=C[t]_(<=s-D). Its projection to
H has Zariski closure of dimension at most dim(H)-1. Outside that proper
closed set no two regular branches have nontransverse intersection.

Next consider ordered distinct triples t,z,w of regular points with equal
p-value. Their configuration variety has dimension one, since it is finite
over the p-line. The equations q_h(t)=q_h(z)=q_h(w) impose two independent
linear conditions: degree<=2 interpolation prescribes the three values
of h, and R is nonzero at all three points. The same dimension argument
excludes every triple image for generic h. Fourfold images contain triples.

At a critical value p(ci), any other normalization preimages are regular
and distinct from every cj, since critical values are distinct. There are
finitely many such points. Avoiding q_h(t)=q(ci) is the complement of a
proper affine hyperplane, because R(t)!=0 and constant h changes the value.
Thus each cusp remains isolated from all other branches. Possible collisions
among the other regular points in these fibres are already treated by (1).
There are no other critical parameters and thus no further singular branches.

Finally the degree-s leading coefficient remains nonzero on a Zariski open
neighbourhood of h=0. Intersecting these finitely many Zariski open dense
conditions gives a dense open subset of H, meeting every Euclidean ball
around zero. Choose arbitrarily small h there. The map is proper because p
is polynomial of positive degree. It is birational: otherwise there would
be a one-dimensional set of double images and consequently a positive-
dimensional zero locus of q_h(t)-q_h(z) on X, whose derivative also vanishes,
contrary to (1). At finite points its only remaining singularities are the
three specified cusps and transverse double points. This proves the claim.

No bounded search, finite-field certificate, or inference from genericity
without a jet-surjectivity check is used. The bound s>=D+3 is sufficient;
necessity is not claimed. It preserves stronger jets than the cusp type alone.

## Marked quotient and its source-compatible conditional suffix

For a sufficiently small generic deformation above, every original smooth
two-branch contact splits into nodes inside a small Milnor neighbourhood;
the fixed cusp types persist. At infinity the degrees (4,s) remain fixed
and coprime, hence the single infinity branch has the same Puiseux pair.
The original curve has only finitely many contacts. Their local graph
differences, by the argument principle, conserve their zero multiplicities
under a small perturbation. No additional singularity is forced at infinity.

The same B2 calculation used in the reviewed trigonal proof applies in F4:
a contact with braid gamma sigma^(2n) gamma^-1 is replaced by n nodes, whose
relations add just the commutator of its two based branch meridians. The
other two strands are outside the pair disk. If two contacts share an
x-value, their pair disks are disjoint: the no-triple assumption prevents
overlapping pairs. Their local braid actions commute and the replacements
can be made simultaneously. If another regular pair collides in a cusp
fibre, it likewise lies in a disk disjoint from the isolated cusp pair.
Use disjoint Milnor balls, fixed connectors and one common F4 reference
fibre. Outside those balls the marked complement is unchanged. Therefore

    G_near = G_old / normal_closure{[r_j,s_j]: old contacts j},

with all three cusp subgroup markings preserved. This assertion retains
the full marked presentation, not just an abstract isomorphism of groups.
For an actual Keller source satisfying the reviewed finite-normalizer branch
separation contract, these commutators act trivially because the two smooth
branch factors have disjoint sheet supports. Thus its representation factors
through G_near without changing cusp defects or generic meridian support.

The original saturated source identity then reads

    d - delta1 - delta2 - delta3 = 1+u > 0.

Consequently a marked full-complement theorem for this quartic nodal class
proving delta1+delta2+delta3>=d would exclude the original source carrier.
That theorem is missing. It is not supplied by the trigonal two-cusp result.

A sufficient exact producer would identify four meridians g1,...,g4 of
support w, generating G_near, and its three actual based cusp subgroups as
the edge-pair subgroups of a spanning tree on these four generators. For
edge e let A_e be its support. Growing the tree from one edge, each new
edge shares a vertex meridian of support w with the acquired union; hence

    mu <= sum_e |A_e|-2w = w+sum_e delta_e.

This proves the desired inequality at every index, conditional on that
specific common-frame producer. Abstract generation by conjugates, local
tube membership, or mere knowledge of the normalization's branch tree
does not prove it.

## Controls, provenance, and next decisive task

The neighbourhood-group N1/F_s controls at
research/coord-20260922/bp1-ff-review-theorem-e-residue/proof.md delimit the
last inference: local node relations and Euler-compatible actions alone
do not supply full-complement common-frame acquisition. The reviewed
r7-nodal-quotient-gate proof and topology review provide the B2 quotient
calculation; multi-active-saturation/proof.md supplies the source ledger.

First remaining task: a full marked quartic nodal-complement tree theorem,
or a source-compatible positive-defect counteraction disproving that target.
Do not describe interpolation as a closure of R7. The near-saturated range
s<2 sum ai+9, non-simple quartic critical profiles, and unrestricted source
admission also remain outside this producer.

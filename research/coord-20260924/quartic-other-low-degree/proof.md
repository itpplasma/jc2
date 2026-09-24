# Low-degree quartic 2A4+A2 source exclusion

24 September 2026. AUTHOR-PROOF; independent review required.
Base: 356f339fa3d8b03c48f4e94ffa21b0cd3f82a15c. Mode REPAIR.
Owner: quartic_other_low_degree; only this research packet is owned.

## Claim, carrier and first checkpoint

For each s in {7,9,11,13,15,17}, let p,q in C[t] have degrees (4,s).
Assume p' has three simple roots, their images are distinct isolated
cusps of types A4,A2,A4, and every other finite singularity is a contact
of exactly two smooth branches. Under the reviewed original-plane
branch-separation and saturated-source contracts, this cannot be the sole
irreducible active support of a noninvertible plane Keller map. Inactive
decorations covered by that contract and repeated p-critical values are
allowed. There is no assertion of arbitrary quartic source admission.

For the nodal subcarrier there is one full-complement generating frame
g1,...,g4 with based cusp groups

    K_A4,1=<g1,g2>, K_A2=<g2,g3>, K_A4,2=<g3,g4>.

Every transitive finite action therefore satisfies
mu <= w+sum_i delta_i, where delta_i=|supp K_i|-w.

The removed hypothesis is s>=19 for this profile in the reviewed arbitrary
cusp theorem (a1,a2,a3)=(2,1,2). The first checkpoint was a real, genuinely
nodal anchor in every missing odd degree; the exact certificates below
supply it. The consumer is the same original-source defect contradiction.
Together with that reviewed high-degree theorem this covers all odd s>=7
at the displayed carrier. All-A2 and A4+2A2 were subtracted before work.

## Reviewed dependencies and exact extension

All dependencies are frozen by file hashes in freeze.json at the base above:

* `quartic-unbounded-marked-transport/proof.md`, sections 1,3,4,5,
  and its Luna Low review: exact A4 jet criterion, real corridor, marked
  ambient transport and support inequality.
* `quartic-low-degree-a4/proof.md` and its Luna Low review: low-degree
  complex collision certificate and varying-p,q contact quotient method.
* `quartic-arbitrary-cusp-profile/proof.md` and its Luna Low review:
  changing cusp exponents does not change the pair subgroup corridor,
  and the high-degree theorem covering s>=19 here.
* `quartic-all-contact-source/proof.md` and its Luna Low review:
  original-normalizer branch-separation and saturation interfaces.

These paths are relative to `research/coord-20260924/`. Their degree
thresholds are not assumed satisfied: the new coefficient space and anchors
below replace the high-degree nonemptiness input. The imported local and
topological steps are applied with their individual hypotheses verified.

## 1. Constant-rank coefficient space at every s>=7

Label the A4 parameters c1,c3 and the A2 parameter c2. Write

    p'=a(t-c1)(t-c2)(t-c3), p(0)=b, q'=p'H, q(0)=d.

Here a!=0 and the ci are pairwise distinct. At a simple critical parameter
c, the exact A2 condition is H'(c)!=0. The exact A4 conditions are

    H'(c)=0, E(c):=p''(c)H'''(c)-p'''(c)H''(c)!=0.

For verification, with u=t-c, p-p(c)=k u²+l u³+..., H=h0+h2 u²+h3 u³+...
after H'(c)=0, subtract h0(p-p(c)) and [h2/(2k)](p-p(c))² from q-q(c).
The first possible odd term is (2/5)(k h3-l h2)u5. Its nonvanishing
is precisely E(c)!=0 and gives A4 in the Morse coordinate of p.

Both A4 vanishing conditions are parametrized without rank jumps by

    H(t)=h0+integral_0^t (z-c1)(z-c3)J(z) dz,
    deg J=s-7, leading coefficient J !=0.

The labelled base, h0, and coefficients of J form a smooth irreducible
space. Integration only divides by positive integers; all formulas are
polynomial in the displayed parameters. Impose E(c1)E(c3)H'(c2)!=0,
an open condition. This includes EVERY parametrization of the stated
profile: q' is divisible by p', and H' vanishes at c1,c3. For s=7,
J is a nonzero constant; no interpolation bound is needed.

Finiteness follows from p. The function-field degree divides both 4 and s,
hence is one. In this exact-cusp locus the nodal, isolated-distinct-cusp
locus U_s is Zariski open by the reviewed incidence argument. Its boundary
checks apply here: regular diagonals are excluded by local injectivity of
p; at critical diagonals the fixed nonzero first odd cusp coefficient
excludes residual collisions; distinct cusp images exclude mixed critical
limits. At infinity the four q-values have distinct leading coefficients
on the four p-sheets since gcd(4,s)=1. Thus collisions cannot escape.

## 2. Six exact real anchors

Set p=t4-2t². For s=7 set H=t³/3-t. For s>7 in the stated degree set set

    H=t³/3-t+(t^(s-4)/(s-4)-t^(s-6)/(s-6))/10.

Set q=integral_0^t 4z(z²-1)H(z) dz. These are exact rational odd
polynomials of degree s. H'=(t²-1) for s=7, and
H'=(t²-1)(1+t^(s-7)/10) otherwise. The exact checker verifies
E(-1)E(1)H'(0)!=0 and q(1)!=0: the outer cusps are A4, the middle
cusp is A2, and all three plane images are distinct.

Here is a complete collision certificate over C. Off the diagonal,
p(t)=p(z) splits as z=-t or t²+z²=2. On the complementary component
use U=t+z and V=tz=(U²-2)/2. Compute the symmetric divided difference
F=(q(t)-q(z))/(t-z), replacing V by (U²-2)/2. Exactly

    F(U)=(U²-4)² R_s(U).

The checker proves R_s is a polynomial, squarefree, and nonzero at
U=0,±2. The squared factors remove the two A4 diagonals; their exact
multiplicity is also certified by R_s(±2)!=0. Each remaining U root
determines exactly one unordered pair from
T²-UT+(U²-2)/2=0; its discriminant 4-U² is nonzero. U is a local
coordinate of this unordered collision component, so a simple R_s root
is a transverse double point when the parameters are regular.

On the opposite component write q=t³ A_s(t²). The checker proves A_s
squarefree, A_s(0)A_s(1)A_s(2)!=0, and
gcd(A_s(y),A_s(2-y))=1. Each root gives one simple opposite node.
The checks at 1 exclude outer critical parameters; the check at 2 excludes
extra preimages of the middle cusp at ±sqrt(2). The fibre p=-1 contains
only ±1, whose q-values differ. These facts also exclude critical
parameters from complementary collisions. U=0 is the intersection of
the two pair components and has already been excluded.

A triple image among {a,-a,b,-b}, a²+b²=2, contains an opposite pair,
so q(a)=q(b)=0. The displayed gcd excludes it. Degenerate fibres were
handled by the cusp checks. Thus every finite singularity has been covered,
including nonreal collisions. The node counts are respectively

    s:      7, 9,11,13,15,17
    nodes:  4, 7,10,13,16,19.

As an independent geometric oracle, projective arithmetic genus is
(s-1)(s-2)/2. The unique infinity branch has coprime pair (s-4,s)
and delta (s-5)(s-1)/2. The three finite cusps have total delta 5.
The residual is 3(s-1)/2-5, exactly the enumerated count. This oracle
does not replace collision analysis. `check.py` works over QQ with
Euclidean polynomial gcds and exact divisions; no numerical or modular
root test is used. Its deliberately mutated H removes the outer cusp
constraints and is rejected. The initial weight-one degree-nine trial
failed the exact A4 test; the frozen anchors uniformly use weight 1/10.

## 3. Universal marked frame and original-source exclusion

The anchors make U_s nonempty, hence dense and path connected in the
irreducible coefficient space. At an anchor the real corridor -1<x<0
has four ordered normalization roots -b,-a,a,b and real q-values.
Every crossing is a certified node, whose actual commutator makes the
pair-supported half-twist conjugation trivial in the full complement.
The endpoint disks acquire outer pairs (1,2),(3,4) at x=-1 and middle
pair (2,3) at x=0. This is one based frame with all node relations retained.
The A4 outer exponents change only the internal two-strand cusp relations.
The generic four-punctured fibre generates the full affine complement.

The reviewed simultaneous marked resolution transports these inclusions
along any path in U_s: all finite types are fixed, no collision escapes,
and the infinity pair (s-4,s) and line contact s are fixed. Therefore the
three groups have the asserted consecutive-pair form for every nodal
member, not merely for the anchors. Their support union gives
mu<=sum|supp K_i|-2w=w+sum delta_i in every transitive finite action.

For an original smooth-contact member, density of U_s supplies an
arbitrarily small nodal deformation varying both p and q in this same
exact-cusp space. Choose a small analytic arc nodal off its centre.
Simple p-critical points and the three exact cusp types persist; all
other parameters are regular for p. The local cusp braid and its external
connector therefore transport with the Morse projection. At an order-n
smooth two-branch contact the branches are graphs over x; their difference
has n zeros with multiplicity in a pair disk and splits into n nodes.
The boundary braid is unchanged. Distinct plane points use disjoint disks
even at repeated critical x-values. Exterior and infinity transport and
the cusp/regular diagonal checks exclude other changes.

Precisely the reviewed varying-p,q contact construction now gives, in
one common F4 frame,

    G_near=G_original / <<[r_j,s_j] for original contacts j>>.

The original finite-normalizer branch-separation contract makes the two
branch permutations commute. Hence the SAME transitive action factors
through G_near, retaining the meridian support and all cusp subgroups.
The nodal inequality applies to that action. On the ORIGINAL saturated
normalizer the budget is mu-w-sum delta_i=1+u>0; smooth branch contacts
have zero defect, and all index-one omissions remain counted in u.
This contradicts the nodal inequality. No deformed Keller map is asserted.

## Scope and controls

The information beyond the dirty-basis and neighbourhood-only controls is
one real full-complement corridor and one simultaneous marked transport.
The closest dirty-frame control is
`research/coord-20260922/w4r3-gen-p-shelling/proof.md`, section 4;
we never mix independently conjugated local bases. The dimension-two
inputs are the plane curve complement and original-plane saturated
source ledger; the three-dimensional normalization control in
`docs/control-normalization.md` has neither this carrier nor that ledger.

No first bad bridge was found by the author. Independent review remains
required. Other profiles, nonsimple critical parameters, extra branches
at cusps, triple points, multiple-active supports, arbitrary source
admission, row 8c and unrestricted JC2 remain open.

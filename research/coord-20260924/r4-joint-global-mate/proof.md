# The actual R4 normalizer excludes all triple-fibre passports

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Base: `356f339fa3d8b03c48f4e94ffa21b0cd3f82a15c`.

## Claim and original carrier

On the exact reviewed original-plane R4 `mu=11,f=2,r=4` three-polar
carrier, the actual proper surface

    Z = normalization of A1_u x P1_v in C(a,b)

is smooth. Consequently every special fibre is nodal, no seminormal
triple-point fibre occurs, and the six reviewed count passports reduce to

    (a,b,s,n) = (4,0,0,4), (2,1,0,4), (0,2,0,4).

In particular this excludes all three passports with `s>0`: `(2,0,1,5)`,
`(0,1,1,5)`, and `(0,0,2,6)`. No remaining passport or unrestricted R4
source is excluded.

Here `X=A2_(a,b)` is the original source, `(u,v)=(y,x) o F` is the
same polynomial Keller pair, and `Y` is its full finite normalizer over
`A2_(u,v)`. Its complete missing divisor consists of the actual disjoint
primes `E(3,2)` and `E'(2,1)`; their images are the cusp `v^2=u^3`
and the partner curve with A1 normalization and u-degree four. The
five-horizontal adapter identifies this same Y with the finite-v open
in Z. No modification or contraction of Z is made in this proof.

The consumer is the joint global polynomial-mate problem. The new input
beyond the generic rational control is the reviewed smoothness of the
ENTIRE actual index-three residue-two missing prime, together with the
index-two source contract. These are original-plane source statements,
not consequences of the two generic quartic critical equations.

## 1. Smoothness on the finite chart

Theorem C3 in `docs/cubic-ramification-and-residue-cover-bound.md`,
with the substitutions and exact scope in
`docs/audits/cubic-ramification-luna-20260923.md`, explicitly proves:
for an actual missing prime of normal index three and global residue
degree two, the full finite normalizer is smooth along the ENTIRE prime.
The source document calls that finite normalizer X; here it is Y.
Thus Y is smooth along E. This is stronger than smoothness of E itself.

One can also recover this input from the independently reviewed
`torus-cusp-residue/source-applications.md`, section 4. For the actual
ordinary-cusp image and e=3 the odd-prime formula has `K=2` and
`g=K/f=1`. The residue polynomial is a pure square, so its only ramified
point lies above the cusp. At all other points the selected image branch
is smooth and the local summand is the smooth cyclic model. Thus this
second reviewed route also makes Y smooth along all of E, including
the point above the cusp. It does not disregard intersections with D'.

For E', the same reviewed ADM source contract permits at a singular point
on a prime of normal index e only quotient orders `2<=g<=e-1`.
At e=2 there is no such integer. Therefore Y is smooth along E'. This
is also the already reviewed index-two smoothness assertion identified
as ADM D1 in section 3 of `source-applications.md`. It does not require
D' to be an embedded smooth curve: separate normalization points may
map to intersecting target branches.

The original source X is smooth. The reviewed actual-source ADM contract
places every singular point of Y on a missing prime. The complete
missing-prime list is E,E', and Y is smooth along both. Hence Y is smooth
everywhere. This explicitly uses the source contract even if one allows
isolated points in a general formulation of the complement of an open
immersion; generic divisorial data alone would not suffice.

## 2. Smoothness at infinity on the same Z

The reviewed three-polar residue adapter, section 2, describes exactly

    Z minus Y = D0 disjoint-union D1 disjoint-union Dinf.

These are the three actual mate-polar sections. It explicitly supplies
smoothness near them and local finite maps `(u,z)->(u,z^h)` in the target
coordinate `1/v`. Thus no additional point at infinity is outside the
smooth charts. Combining with section 1 proves that Z itself is smooth.

The same adapter gives connected REDUCED fibres of arithmetic genus zero.
At any point p of `Z_c`, the scheme-theoretic fibre has equation `u-c`
in the regular two-dimensional local ring `O_(Z,p)`. The element is a
nonzero nonunit and a nonzerodivisor, since Z is integral and u is
nonconstant. Hence the fibre is a Cartier curve on this very smooth
surface. This verifies the required ambient surface and scheme structure;
it is not a statement about a separately normalized abstract curve.

## 3. The embedding-dimension obstruction

The six-passport incidence theorem says every fibre is a tree of smooth
rational components. Besides nodes its only possible intersection type
is a seminormal three-branch point. The completed local ring of that
point is

    C[[r,s,t]]/(rs,rt,st).

Its maximal ideal modulo its square has dimension three, since the
relations have no linear terms. A local quotient of the regular
surface ring `C[[x,y]]` by the single equation `u-c` has embedding
dimension at most two. These two local rings cannot be isomorphic.
Therefore none of the classified fibres has a triple point.

An ordinary PLANAR triple point does not evade this argument: it is
not the seminormal genus-zero triple type in the reviewed classification
(its normalization defect is three rather than two). Reducedness and
arithmetic genus zero were already retained from the same proper family.
Thus every singular fibre has only nodes.

The incidence theorem identifies whole-fibre omissions with precisely
these triple-point fibres, so `s=0`. Its equalities `n=4+s` and
`a+2b+2s=4` then give `n=4` and the three displayed survivors. The
label assignments, node positions, and both degree-four horizontal
curves remain in the carrier.

## Controls, scope, and the next gap

The closest geometric hostile control is the reviewed Veronese
three-polar finite normalizer in
`research/autonomous-20260922/rational-three-polar-model/obstruction.md`.
It has exactly the displayed triple-point local ring at its special
fibre, but its AMBIENT normalizer is singular at the vertex. Thus it
falsifies a family-only smoothness inference while leaving this
source-qualified argument intact. The smooth companion control shows
that smoothness by itself gives no canonical-torsion conclusion; none
is asserted here.

The reviewed generic degree-eleven rational mate has neither this
original-plane missing-prime smoothness contract nor the polynomial A1
residual image. It cannot instantiate one of the excluded passports.
No new rational-function search or additional blowup is used.

First remaining bridge: exclude one of the three NODE-ONLY passports
using the simultaneous embeddings of both degree-four missing curves,
the same mate and its extension on all retained components. Smoothness
and the count identity alone supply no such exclusion.

This is a dimension-two argument: a Cartier curve on a smooth surface
has embedding dimension at most two. The three-dimensional normalization
control has no such genus-zero curve-fibre and marked-prime contract.
The result is a composition of reviewed source inputs with an elementary
local-ring obstruction; there is no bounded computation to universalize.

# Actual polar sections in the directional equality case

22 September 2026. AUTHOR-PROOF; independent review required.
Base: `9f978f7a148acc15d3d644db056768df38f4ac76`.

## Claim and exact carrier

Use the original plane Keller source and notation of the independently
reviewed directional ramification bound. Suppose the noninvertible equality
case `R_U=mu` occurs. Put `K=C(u)` and `L=C(x,y)`. Let `Z` be the
normalization of `A1_U x P1_V` in L, with finite map rho to that product.
On the chart V finite this is precisely the existing finite normalizer Y;
the original source X remains its specified open subset. Define

    D=(rho^{-1}(A1_U x {infinity}))_red.

Then D is finite etale of degree two over A1_U, hence is the disjoint union
of two sections D0 and Dinf. Z is smooth in a neighborhood of D, and the
pole multiplicities m,n of V along those sections are constant positive
integers, with m+n=mu. The generic fibre Z_K is P1_K. There is a rational
coordinate t on it, with zero D0_K and pole Dinf_K, such that

    v=sum_{j=-m}^n a_j(u)t^j, a_j in C(u), a_-m a_n != 0.

The divisor of zeros of the relative differential dv away from its two
poles has degree mu, counting multiplicity. Its entire support is outside
the retained source X_K. These statements retain the actual source
embedding; they do not identify X with a Laurent polynomial surface or
assert that the a_j are polynomials in u.

## Construction and proof

Normalization in the finite extension L/C(u,v) is finite, since the
base is a smooth variety of finite type over C. Thus Z is proper over
A1_U, and D is finite over it. Localization of integral closure identifies
the finite V chart with Y. In particular no alternate source is introduced.

Fix c in A1_U. The reviewed complete-nonproper-support argument gives a
small complex disk B about c and a sufficiently large A such that the
original map over `B x {|V|>A}` is a finite etale cover of degree mu.
This is also the restriction of rho: above that region Y equals X.
Set w=1/V. Each connected component of the cover of
`B x {0<|w|<1/A}` is analytically the standard cyclic cover

    (u,z) -> (u,w=z^e), z != 0,

for some positive integer e. Indeed the fundamental group of that product
is Z; each connected finite cover corresponds to its subgroup eZ. The
covering equivalence is holomorphic, because the covering projections are
local biholomorphisms.

Filling z=0 gives a finite normal analytic extension over the full product
of disks. It is the restriction of Z: finite normal extensions agree with
the integral closure of the base in the given finite meromorphic algebra,
so the extension is unique. Equivalently this is normalization across the
single divisor w=0, component by component. Normalization commutes with
analytification for these finite complex algebraic maps. Consequently near
each point of D the map has the displayed form, D is z=0, and D -> B is
an isomorphism on each component. This establishes algebraic etaleness
of the finite morphism D -> A1_U and smoothness of Z along D.

The reviewed polar-count theorem says there are exactly two such components
over every c. Thus D is a degree-two finite etale cover. Analytically C is
simply connected, so every connected component has degree one. Algebraically
each resulting finite degree-one morphism to the normal curve A1_U is an
isomorphism. This gives two global algebraic sections, not merely two
branches selected on a generic fibre. The cyclic degrees are locally
constant and therefore constant along each section. They are the pole
orders m,n, and their sum is the covering degree mu.

The reviewed equality theorem gives a geometrically integral genus-zero
generic fibre. Normality over the characteristic-zero field K makes Z_K
smooth; it is the smooth projective completion of the actual generic
source fibre. Either section gives a K-rational point. A smooth projective
genus-zero curve with a rational point is P1_K (Riemann--Roch applied to
that point supplies a degree-one function). Choose t with divisor
D0_K-Dinf_K. The only poles of v are these two points, with orders m,n.
The functions on P1_K with poles bounded by m[0]+n[infinity] are exactly
the Laurent polynomials with exponents -m through n. This proves the
stated expansion over K, without extending t across special fibres.

On P1_K, dv has pole orders m+1,n+1, since the characteristic is zero.
Its divisor has degree -2, so its zero divisor has degree m+n=mu.
Equivalently t^(m+1) dv/dt is a degree-mu polynomial with nonzero
constant coefficient -m a_-m and leading coefficient n a_n.
The Keller equation implies dv is nowhere zero on X_K: du,dv form a
basis of source differentials, and dv generates relative differentials
after quotienting by du. Hence every one of these mu zeros lies in
Z_K-X_K. No missing unramified points are reclassified or discarded.

## Controls and first unsupported inference

The polynomial u=x+x^2 y is a smooth submersion: u_y=x^2 and
u_x=1+2xy have no common zero. Its generic fibre is Gm with parameter x
and y=u/x^2-1/x, while its zero fibre has the disjoint components x=0
and 1+xy=0. Thus generic rationality and even two generic punctures
do not imply a global P1 product or irreducibility of special fibres.
For v=x+y, generic fibres have two v-poles, but the zero fibre has three:
one on x=0 and two on the hyperbola. This is not a Keller pair, since
J(u,v)=1+2xy-x^2. The complete-support cover used above is substantive
extra information, absent from this cheap test.

A sharper nonplane calibration satisfies all the new section and critical
divisor conclusions. On Z=A1_u x P1_t put v=t+t^-1 and retain

    X'=A1_u x (P1_t-{0,infinity,1,-1}).

Its finite normalizer over A2_(u,v) is A1_u x Gm_t, with equation
t^2-vt+1=0 and degree two. The retained map is etale because
dv/dt=1-t^-2 is a unit there. The two polar sections are 0,infinity,
both simple; the critical divisor is exactly [1]+[-1], entirely deleted.
Both generic genus zero and R_U=2=mu hold. This is not the original
plane, and its existence refutes any exclusion using only the new cover,
sections, Laurent representation, and etaleness of the retained open.

The first missing implication is therefore an original-plane theorem:
the embedding X=A2 in this normalized fibration, together with the
polynomial Keller mate, must forbid deleting the entire relative critical
divisor. Neither the section splitting nor the Laurent derivative count
proves that theorem. In particular no assertion of global regularity of
the a_j or of a global coordinate t is supplied.

The dimensional restriction here is that a fixed U fibre is a curve;
genus-zero parametrization and the degree -2 of the differential divisor
are curve statements. The source fibres in the actual C3 control are
surfaces. That control is not excluded by the construction or its count.

## Source-pinned evidence and scope

Dependency proof: `../universal-two-map-geometry-max/01-directional-ramification-bound.md`,
SHA256 `aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac`.
Its unchanged scoped audit: `../universal-two-map-geometry-max/review-astra/review.md`,
SHA256 `3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70`.
The exact dependency, audit, mathematical carrier contract, and C3 control
were read. No new external classification theorem is invoked. All control
calculations above are direct identities; no computational cutoff or
numerical evidence enters. No self-review, authoritative promotion,
inverse identity, or counterexample to JC2 is claimed.

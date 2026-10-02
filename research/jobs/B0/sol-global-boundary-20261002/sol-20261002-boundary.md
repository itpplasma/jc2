# Full-source boundary contraction: exact narrowing and control

2026-10-02. Worker evidence; independent review required before promotion.
Base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
No shared state, queue, or graph changes. No JC2 closure or B0 sign claim.

## Exact unbounded hypotheses and result

Let `F=(P,Q):X=A2_(x,y) -> T=A2_(p,q)` be any polynomial Keller map
over C, with `dP wedge dQ=kappa dx wedge dy`, `kappa!=0`.
Use `R=C[P,Q]`, `S=C[x,y]`, `L=C(x,y)`, and `A` the integral
closure of R in L. The actual factorization is

    X --j--> Y=Spec(A) --pi--> T,

where pi is finite and j is an open immersion. No properness of F,
finiteness of S over R, degree cutoff, or boundary-index positivity is assumed.

**Author proof candidate (narrowing):** the rational source-coordinate map

    r:Y -->> P2_source,  r|X=[x:y:1],

extends to an algebraic morphism on all Y. Its image is contained in
`X union {finitely many points of the source line at infinity}`. In
particular every missing prime is collapsed by r to a source-infinity point.
Equivalently the fractional A-ideal `I=A x+A y+A` is invertible.
This is projective-chart extension, not affine-coordinate extension:
`x,y in A` does not follow.

The argument actually requires only a dominant quasi-finite polynomial F
for which its normalization factorization is the indicated open immersion.
Thus it cannot, on its own, use the full constant-Jacobian hypothesis to
exclude missing primes. Historical novelty has not been established.

## Proof with the descent condition made explicit

Resolve the rational projective-plane map induced by the SAME P,Q by
point blowups supported over source infinity. Obtain a smooth projective W,

    p:W -> P2_source,  q:W -> P2_target,

with the original X unchanged. Put `W0=q^(-1)(T)`.
The strict transform L of source infinity has its generic image in target
infinity: homogenizing to `d=max(deg P,deg Q)>0` gives target last coordinate
`Z^d`, and at least one degree-d leading form is nonzero generically on L.
Since q is a morphism and target infinity is closed, the WHOLE L maps there.
Consequently `L intersect W0` is empty. Every boundary component remaining
in W0 is p-exceptional. All such components map under p to finitely many
fixed source-infinity points.

Every element of A is integral over R, so its pullback is regular on the
normal surface W0: locally it satisfies a monic equation over the regular
local ring. This constructs `g:W0 -> Y` with `q=pi g`.
It is proper: its graph is closed in `W0 fiber_T Y`, whose projection to Y
is proper by base change from q. It is birational, since both function fields
are L. Normality of Y gives `g_* O_W0=O_Y` and connected fibers.

Also `g^(-1)(j(X))=X`. On that preimage compare p with the morphism to
P2_source defined by the original source coordinates on j(X). They agree
on dense X and hence everywhere by separatedness. A boundary point has
p-image at source infinity, whereas the second morphism has affine image,
so no boundary point lies in this preimage.

Every g-fiber over `Y minus j(X)` is therefore contained in the boundary
of W0. Its p-image is a finite set of source-infinity points. Connectedness
forces that image to be ONE point. Fibers over j(X) are singletons. Thus
p is constant on EVERY g-fiber, not merely on a chosen negative-definite
subtree. This is the precise descent condition.

Here is an explicit algebraic descent proof, avoiding an assumed quotient.
For `a in Y`, choose an affine projective chart U of P2_source containing
the common point `p(g^(-1)(a))`. The complement of `p^(-1)(U)` in W0 is
closed. Properness of g makes its image closed and disjoint from a.
Hence a has an open neighborhood V with `g^(-1)(V) subset p^(-1)(U)`.
The two regular chart-coordinate functions descend from `g^(-1)(V)` to V
by `g_*O=O`. Their induced morphism `V -> U` pulls back to p. Uniqueness
on dense X glues these local maps to r on all Y.

**Coordinate-ideal basepoint audit.** At an affine-image point use generator
1 of I; the ratios x and y are regular. At a source-infinity image choose
the nonzero homogeneous coordinate x or y. If it is x, the descended
coordinates are `y/x` and `1/x`, regular on V, so `I|V=x O_V` as a
fractional ideal. If it is y, similarly `I|V=y O_V`. Thus I is locally
principal and there is no projective basepoint. Its generator may have
a pole along a missing prime; the audit deliberately does not erase it.

## Why contracting this boundary cannot preserve the finite target map

If M is a missing prime, finite pi maps M onto an affine target curve;
the restriction is finite and nonconstant. The source morphism r is
constant on M. Thus pi cannot factor through r whenever M is nonempty.
This is a direct carrier-level obstruction, not an issue settled by
negative definiteness, a tree graph, or analytic contractibility.

On W, all finite-target boundary closures are p-exceptional, so their
intersection matrix is negative definite. The source algebraic contraction
p already exists. Its target P2_source is not an affine filling preserving
P,Q. Conversely g contracts only target-vertical curves; it retains all
missing-prime dicritical curves. Neither contraction proves X=Y.

For a proposed further contraction c preserving pi, the necessary test is:

    pi is constant on every c-fiber.

A fiber containing a whole missing dicritical fails this test. Grauert-style
analytic contraction cannot change the failure. Negative definiteness alone
also supplies neither an algebraic section ring nor an affine recipient.

## Exact full-A2 affine extension and finite-map falsifier

Take the smooth normal affine surface

    Yc={a b=c^2-1} subset A3.

The map

    j_c(u,v)=(a=u, b=v(uv+2), c=uv+1)

is an open immersion of the ENTIRE A2, with complement

    Mc={a=0,c=-1},  b arbitrary,  Mc=A1.

On the complement the inverse coordinate v is `(c-1)/a` where a!=0,
and `b/(c+1)` where c+1!=0. These charts cover precisely `Yc minus Mc`,
and the equation makes the inverses agree. Smoothness follows because
`(b,a,-2c)` cannot all vanish on this surface.

The target map `pi_c=(s=a+b,t=c)` is finite: Yc has coordinate ring

    C[s,t,a]/(a^2-sa+t^2-1),  b=s-a,

a free rank-two C[s,t]-module. Since Yc is normal and its function field
equals C(u,v), it is the actual normalization for this control. Its
restricted FULL polynomial source map is

    F_c=(u+uv^2+2v, uv+1),
    J(F_c)=u(1-v^2)-2v.

It fails Keller explicitly. It is not an anonymous cover or a Keller
counterexample. It falsifies ONLY the implication from normal affine
extension + full retained A2 + finite target + rational source-contractible
boundary to absence of missing primes.

The source map r_c exists: use homogeneous triples

    [a^2:c-1:a] on c-1!=0,
    [a(c+1):b:c+1] on c+1!=0.

They agree on overlaps by `ab=(c-1)(c+1)`, give `[u:v:1]` on the retained
source, and collapse Mc to `[0:1:0]`. Yet `pi_c|Mc=(b,-1)` is nonconstant.
Thus even an existing algebraic source contraction fails target descent.

The boundary is literally source-exceptional. Near `[0:1:0]` put
`alpha=u/v`, `beta=1/v`. Three point blowups admit the chart

    alpha=-2 beta^2+h beta^3.

Then `a=-2 beta+h beta^2`, `c=-1+h beta`, `b=h`. At beta=0 the exceptional
curve maps isomorphically onto Mc. Its projective closure is a rational
exceptional curve in a source-contractible blowup tree; this is not merely
a graph label. No Keller property is inferred from the control.

## Gain, falsifier, and first unsupported bridge

Gain: a uniform basepoint-free PROJECTIVE inverse chart on the actual finite
normalizer, with all missing primes retained, and a precise constant-fiber
test separating the two available contractions. This supplies no B0 marked
conductor inequality, boundary-index sign, or inverse degree conclusion.

A falsifier of the author theorem would be an actual admitted polynomial
source whose inverse chart has a basepoint on Y. The proof pinpoints what
that would have to defeat: proper normalization resolution, connected
fibers, or the fact that strict source infinity is absent from W0.

The first unsupported bridge toward inversion is

    I invertible / r algebraic  ==>  x,y regular on Y.

The quadric control shows this bridge fails for the weaker geometric inputs:
v has a pole along Mc although the projective ideal is invertible. A NEW
Keller-specific argument must eliminate these affine-coordinate poles or
exclude every nonempty missing-boundary configuration. Source-contractible
rational boundary and finite target alone cannot supply that argument.

## Read record

Read `docs/agent/mathematical-contract.md`, `b0-path.md`, supporting-paths
section O, and `docs/normalization-boundary-budget.md` sections 1-8.
The boundary-budget document already contains the source resolution and
finite-target forest reasoning; this packet does not re-promote it.
No external paper or contraction theorem is used as a new premise.
Context SHA256: contract `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`;
b0 path `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`;
boundary budget `c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74`.

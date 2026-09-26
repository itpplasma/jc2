# One boundary valuation does not force a proper source ideal

22 September 2026. Author: single_pole_ideal_low (Astra Low).
Status: AUTHOR-PROOF, awaiting independent review.
Base revision: 53a8c37b25a604f17d7a0254739f8ebc0f7e2180.

## Exact implication and scope

On the original S=C[x,y], a nonsingular degree-seven polynomial u has a
horizontal boundary divisor E0 of residue degree one and volume order -2.
The FULL space V={a in S: deg(a)<=5, ord_E0(a)>=1} excludes 1 but generates
the unit ideal of S. This refutes the implication from positive order at
one such boundary divisor to a proper source ideal, even with these source
and smoothness hypotheses. It does not refute a full-adjoint implication.
The consumer is the geometric adjoint unit-section producer in PLAN.
The closest abstract control is span{x,xy-1}; the information added here is
an actual plane polynomial submersion, actual boundary valuation, and the
full valuation-cutoff space rather than a selected subspace. The first
checkpoint is the explicit unit certificate and submersion proof below.

Put

    h=x^3 y-1, z=x^2 y h, r=h+x,
    u=z+2h+1+x=x^5 y^2+(2x^3-x^2)y+x-1.

Then xz=h(h+1) and xu=r(r+1). On x=0, u_x=1, so there is no
critical point there. On x!=0, (x,y)->(x,r) is an isomorphism, with
inverse y=(r-x+1)/x^3. The graph of u is the open x!=0 part of the
quadric xu=r(r+1). Projection to u has a critical point only if the
fibre equation has both x- and r-derivatives zero: u=0 and 2r+1=0.
These contradict xu=r(r+1). Thus u is a submersion everywhere.
An independent exact gradient-ideal computation in checker.py gives [1].

## Actual horizontal divisor and the full single-valuation space

The birational chart x=t, y=t^-3+s t^-2 has inverse t=x,
s=(x^3 y-1)/x. It is an isomorphism for t!=0 onto x!=0. Adjoining
t=0 defines a genuine divisorial valuation of C(x,y), absent from A2
because y has a pole. In this chart

    h=st, u=s+1+t(s+1)^2, dx wedge dy=t^-2 dt wedge ds.

Consequently the residue of u on E0=(t=0) is s+1, of degree one;
E0 is horizontal and ord_E0(dx wedge dy)=-2. This chart may equally
be included in a common smooth model of the two birational surfaces.

Both x and h belong to the FULL space V defined above: their degrees
are 1 and 4 and their E0-orders are exactly 1. The element 1 is not in
V. Nevertheless

    1=x^2 y*x-h

proves S V=S. No assertion that span{x,h} equals V is used. A valuation
ring containing S would forbid this phenomenon, but this boundary valuation
does not contain S: ord_E0(y)=-3.

## Full generic-curve computation: no conflation of markings

Let B=C[u], K=C(u). On the generic fibre x cannot vanish, since at x=0
one has u=-1. The preceding coordinates therefore give its exact ring

    S tensor_B K = K[r,1/(r(r+1))],
    x=r(r+1)/u, y=u^2(u-r)/(r^3(r+1)^2).

In particular the generic fibre is geometrically integral. Its smooth
completion is P1_K, and its entire reduced boundary is
E=[0]+[-1]+[infinity]. The coordinate formulas have genuine poles at
both finite punctures (y) and at infinity (x), so none is spurious.
Computing the Jacobian of (x,y) in coordinates (u,r) gives the relative
form characterized by du wedge alpha=dx wedge dy:

    alpha=-u dr/(r^2(r+1)^2),
    div(alpha)=-2[0]-2[-1]+2[infinity].

Its residues at 0 and -1 are 2u and -2u. Derivatives of rational functions
have zero residues in characteristic zero, so alpha has no rational
primitive. Thus no polynomial Keller mate exists. This is a geometric
hostile control, not a Keller example or new Keller exclusion. Already
x=0 is an affine line on the fibre u=-1, placing the example in a familiar
excluded entrance class.

For a reduced marking T define

    W_T={a in K(r): a alpha is in H0(P1_K,omega(T))},
    M_T=W_T intersect S.

Let D=[0]+[-1], the FULL pole support of alpha (not the pole support of
an actual mate, since none exists). Divisor inequalities and genus-zero
Riemann--Roch give, without any selected-space substitution,

    W_D=K*x, W_E=K*x + K*xr.

Indeed div(x)=[0]+[-1]-2[infinity], so for D the quotient a/x is
regular on P1; for E it is regular away from infinity with pole order at
most one there. Hence a/x is respectively constant or linear in r.
Here xr=x^4 y-x+x^2 is a polynomial of degree five.

Both lattices are saturated over B:

    M_D=B*x, M_E=B*x+B*xr, S M_D=S M_E=(x).

For completeness, take e_i=x or x,xr and write a polynomial element of
their K-span as sum b_i(u)e_i/q(u), with b_i,q in C[u]. If c is a root
of q, reduction modulo u-c gives sum b_i(c)e_i=0 in S/(u-c). A nonzero
constant linear combination of the e_i has degree at most five, whereas
any nonzero multiple of u-c has degree at least seven. Thus the reduction
map is injective on their C-span, forcing every b_i(c)=0. Cancel u-c and
repeat, including multiplicities. This removes every denominator and proves
the stated literal intersections. The same argument ensures K-independence.

The full geometric spaces therefore give proper source ideals. Only the
single-boundary-valuation inference is defeated. Rational primitive
existence, the actual polynomial-mate marking, and the Keller equations
are explicitly absent. No universal JC2 statement is claimed.

## Verification and provenance

Run python3 research/autonomous-20260922/single-pole-ideal-low/checker.py.
It uses exact QQ algebra, variables y,x for the gradient Groebner basis,
and rational functions with explicitly inverted t or u*r*(r+1).
The gradient oracle is independent of the quadric proof; the coordinate
Jacobian independently checks the relative-form calculation. Positive,
negative and deliberately mutated cases check the valuation and gradient
oracles. Fullness and saturation are proved above, not inferred from a
finite scan. freeze.json pins this proof, checker, base and owned-file patch.

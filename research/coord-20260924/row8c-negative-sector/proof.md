# Arbitrarily negative xy at a nodal ramified prime of a rational full-J map

2026-09-24. AUTHOR CONTROL; independent review required.
Owner: row8c_actual_adapter. No original polynomial Keller source is built.

## Exact no-go statement

For every a>=1 and e>=2 there is one explicit connected finite normalizer
of a rational map in the ORIGINAL rational function field C(x,y), together
with a regular etale open source U, satisfying all of the following:

- the rational functions P,Q have J_xy(P,Q)=1 identically;
- one omitted prime M has residue degree one, index e, and nodal polynomial
  image (P,Q)=(w^2,w^3+w), with complete normalization A1_w;
- v_M(xy)=-a, while ord_M(dx wedge dy)=e-1;
- P dQ-x dy has an exact rational primitive regular on U.

For e=3,a=1 this prime contributes the signed vector (-2,-3), exactly the
negative-prime V row of the reviewed signed capacity ledger. At fixed e=3,
-a is arbitrarily negative with the SAME nodal target restriction.

This refutes an upper bound on -v_M(xy), or its exclusion, based only on
full local/rational J, the same function field, finite normalization,
(e,f), nodal (2,3) restriction, volume order and rational Liouville exactness.
It does NOT refute a bound using global polynomiality on the entire source
A2, the literal split E chart, its two positive primes, the complete active
projection hypothesis, or the original-source missing-curve separation.
Those stronger contracts are explicitly violated or absent below.

## 1. One exact rational source, without gluing unrelated charts

In independent rational variables z,w put

    x=z,
    y=z^(-a-1)+z^(e-1) w,
    P=w^2,
    Q=w^3+w-z^e/(2e w).                                  (1)

This is a birational change of source field, not a finite enlargement:

    z=x, w=(x^(a+1)y-1)/x^(a+e).

Write D=x^(a+1)y-1. In the original source coordinates the SAME outputs are

    P=D^2/x^(2(a+e)),
    Q=D^3/x^(3(a+e))+D/x^(a+e)-x^(a+2e)/(2e D).           (2)

They are regular on U={x D !=0}, which is isomorphic to (C*)^2_(z,w).
Direct differentiation gives

    dx wedge dy = z^(e-1) dz wedge dw,
    dP wedge dQ = z^(e-1) dz wedge dw.                    (3)

Since z!=0 on U, the map is etale there and J_xy=1. Equation (3) is an
identity of rational two-forms, so this is a full Jacobian identity, not a
finite-jet condition. Nevertheless (2) has genuine poles: at x=0, D=-1,
so P has pole 2(a+e). In particular the outputs are not polynomials on A2.

## 2. The actual finite normalization of this rational map

Eliminating z,w gives the finite algebra

    A=C[P,Q,w,z]/(w^2-P, z^e-2e w(w^3+w-Q)).              (4)

It is free of rank 2e over C[P,Q], using the monic quadratic and monic
degree-e equations. Its fraction field is exactly C(w,z): solve
Q=w^3+w-z^e/(2e w) in the fraction field. The relation defining A is
irreducible: over C(w)[Q], z^e-2e w(w^3+w-Q) is Eisenstein at the linear
prime Q-w^3-w. Thus A is a domain, with the stated fraction field.

After eliminating P, (4) is one hypersurface in A3_(w,z,Q). Its singular
locus is exactly w=z=Q=0: the Q derivative is 2e w, the z derivative
is e z^(e-1), and at w=z=0 the w derivative is 2e Q. The domain is
Cohen-Macaulay and regular in codimension one, hence normal. Therefore
Y=Spec A is the finite normalization of the target in THIS source field.
This is an actual connected finite normalizer, not an assigned list of
local indices.

On w!=0, solving for Q identifies Y with Spec C[w,w^-1,z]. Removing z=0
then gives precisely U. Thus U is an open immersion into this same Y,
and the finite map on it is the rational map (1).

## 3. Exact omitted prime and its ramification

In Y let

    M={z=0, Q=w^3+w}.

Its coordinate ring is C[w], so M is smooth A1 and omitted from U. Its
reduced image is the irreducible nodal cubic

    g(P,Q)=Q^2-P(P+1)^2=0.

The image normalization is birational: w=Q/(P+1) generically. Thus f_M=1,
and its projection degrees are exactly (2,3). The ordinary node (-1,0)
has distinct preimages w=+i,-i. Both lie in the smooth part of Y, since
the Q derivative of its equation is nonzero there.

At a general point of M, w is a unit, z is a uniformizer, and substitution
in the REDUCED image equation gives

    g(P,Q)=-(w^2+1) z^e/e + z^(2e)/(4e^2 w^2).             (5)

The leading coefficient is nonzero generically. Hence v_M(g)=e, proving
the normal index directly, independently of volume order. Also

    xy=z^(-a)+z^e w,
    x^3y^2=z^(1-2a)(1+z^(a+e)w)^2.

Therefore v_M(xy)=-a and its source volume order is e-1 by (3).
Cancellation of source differentials permits this positive volume order
despite the negative xy valuation. Nothing in the normal index controls a.
The signed vector is -a f_M(n_P,n_Q)=(-2a,-3a).

## 4. Complete omitted-set audit and failure of actual-plane hypotheses

Setting z=0 in (4) gives w(Q-w^3-w)=0. Thus the WHOLE omitted set Y\U
has exactly two curve components: M and

    N={w=z=0}, with coordinate Q.

They meet at the singular point (w,z,Q)=(0,0,0). At generic N, Q is a unit
and the equation solves w=-z^e/(2e Q)+higher powers of z. Consequently
v_N(P)=2e and the finite map has index 2e and residue degree one over
its image line P=0. Also v_N(xy)=-a. This second omitted prime contributes
(0,-a) to the signed projection vector. It is not silently discarded.
The aggregate omitted-prime signed vector is (-2a,-4a), distinct from
M's selected contribution (-2a,-3a).

The source U has nonconstant units z,w; it is not the original polynomial
plane. Its omitted curves M,N intersect, whereas the reviewed actual-A2
source theorem makes missing curves disjoint. The active line P=0 has
P-projection degree zero, violating the split application’s complete bound
n_P>=2. These are substantive missing hypotheses, not notation changes.
The two positive split primes are NOT realized in this model, and no common
boundary containing them is inferred by gluing the model to their charts.

Accordingly this is a local/rational negative-sector control only. It does
not satisfy the global CAP/FC/signed ledger hypotheses on an original
polynomial A2 source; one must not insert its global totals into those
identities. It does realize the precise V-prime signed vector and full-J
local package used in a proposed pointwise negative-prime exclusion.

## 5. Even the rational Liouville obstruction vanishes

There is an exact primitive on this same U:

    H=(3/5)w^5+(1/3)w^3
      -(2e-1)/(2e) z^e w -(a+1)/a z^(-a),
    P dQ-x dy=dH.                                      (6)

This follows by differentiating (1), and holds for every a,e in range.
Thus the associated periods on U vanish and the local transverse residue
at M vanishes. H is regular on U but has a pole on the omitted boundary;
it is not a polynomial on the entire original source. The already reviewed
fibre-period controls warn against confusing rational or fibrewise
exactness with a global polynomial primitive. Equation (6) preserves that
distinction while falsifying this additional local shortcut.

## 6. Exact consumer and remaining source step

A proposed proof that the split source cannot have a negative-xy third
active prime must use information absent here: for example simultaneous
original-polynomial output support, the actual disjoint omitted curves,
and constraints tying the negative prime to both positive split primes
and to the polar contributions R_P,R_Q on one resolved plane source.
The full Jacobian, nodal residue-one index-three restriction, finite
normalizer and positive volume order alone cannot perform that step.

No new bound on R_P,R_Q has been proved. No actual-source negative prime
has been constructed or excluded. This packet establishes the precise
local no-go above, rather than recounting the scalar capacity identity.

## Provenance and checks

Closest reviewed inputs read before the construction:

- research/coord-20260924/row8c-capacity-next/proof.md (signed V row and
  its scope; parent reports fresh Luna pass);
- research/coord-20260924/row8c-global-active-support/{proof.md,
  review-luna-low/review.md};
- research/autonomous-20260923/row8c-fullj-admission-low/proof.md,
  sharp rational local index control;
- docs/route-ledger.md, B0 fibre-period obstruction and exact multi-place
  countercontrol: existing exactness does not imply global plane closure.

The formulas are uniform symbolic proofs. check.py additionally verifies
the original-coordinate rational Jacobian, normal-form image equation,
ramification orders and primitive in representative exact cases. These
checks calibrate the construction, not a bounded universal inference.
The checker ran under timeout 120, exit zero; exact results are retained
in check-results.json.
No new literature was imported. Base and exact patch digest are frozen
beside this file; no authoritative files are changed.

# The entire minimal three-addition family has critical points

STATUS: Controller-proposed mechanism independently reconstructed: PASS.
Bernstein's theorem is QUOTED AND APPLICABILITY CHECKED; its general proof
is not reproved here. All support and initial-form arguments below are
proved directly. No JC2 exclusion or historical novelty is claimed.

## The family theorem

For integers

    2<=r<=31, 2<=s<=39, 0<=u<=31

and any nonzero complex c,d,e, put

    P=x+x^32*y^40+c*x^r+d*y^s+e*x^u*y.                    (1)

Then P_x and P_y have a common point in (C*)^2. Hence P has no polynomial
Keller mate of any degree. This includes all 30*38*32*8=291,840 sign cases
of the proposed minimal pilot extension and removes its coefficient
alphabet and mate-degree restrictions.

The proof uses the nondegenerate form of Bernstein's theorem: a system
whose every nontrivial weight-initial system has no torus zero has exactly
its positive mixed volume of torus roots, counted with multiplicity.
The precise statement and positivity criterion for plane Newton polygons
were checked in Theorem 3.3 and Lemma 3.2 of this primary research article:
[The Łojasiewicz exponent of nondegenerate surface singularities](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/lojasiewicz-exponent-of-nondegenerate-surface-singularities/C99A4B2ED850E8446C7A87FF284DDF23).
That article attributes the root-counting theorem to Bernstein (1975).

## 1. No exposed edge contains three support points

Before adjoining (u,1), the support points

    a=(1,0), b=(r,0), c0=(32,40), d0=(0,s)

are the four vertices of a strictly convex quadrilateral in that cyclic
order. The additional point cannot lie on any of its four edges:

- Its y coordinate is not zero, so it is not on a--b.
- Collinearity with b--c0 would require 40(u-r)=32-r, impossible since
  the right side is an integer between 1 and 30.
- The segment c0--d0 has y>=s>=2, while the line at x>=0 has y>=s;
  it cannot contain (u,1).
- Collinearity with d0--a would require s*u+1=s, impossible for integer u.

The diagonal a--c0 also cannot contain (u,1), because that would require
40(u-1)=31. The other diagonal b--d0 can be collinear with (u,1) for some
parameters, but its line separates a from c0, so it cannot be supporting
for the full convex hull. The original quadrilateral has no collinear
vertex triple. This exhausts every way three of the five support points
could lie on a supporting line.

Therefore every edge initial of P has exactly two nonzero terms for
every nonzero c,d,e. Vertex initials are monomials.

## 2. Non-axis weights: derivative initial forms are harmless

Take a nonzero weight w=(w_x,w_y) with both coordinates nonzero, and let
P_w be the sum on its minimum-weight face, of weight h.
If P_w is a monomial, at least one of its derivatives is a nonzero
monomial. The corresponding derivative of P has that monomial as its
initial form, ruling out a common torus zero.

If P_w is an edge binomial, both of its derivatives are nonzero unless
the entire edge lies on a coordinate axis. Such an edge has an axis
normal and is not under consideration. Differentiation subtracts the
same weight from every surviving monomial, so in this case

    (P_x)_w=(P_w)_x,       (P_y)_w=(P_w)_y.                 (2)

The face weight h cannot be zero. If w_x,w_y have the same sign, every
support point has strictly that sign of weight. If their signs differ,
the two pure-axis support points (1,0),(0,s) have opposite weight signs,
so a zero-weight line cannot be supporting. This covers both minimum
and maximum choices by replacing w with -w.

Weighted Euler gives

    w_x*x*(P_w)_x+w_y*y*(P_w)_y=h*P_w.

A simultaneous zero of the derivatives would therefore also be a zero
of the binomial P_w. But if its two nonzero monomial values are M and
-M, its logarithmic derivative equations give
(i-k)M=(j-l)M=0 for its two exponent vectors (i,j),(k,l). The distinct
vectors and M nonzero make this impossible. Hence every non-axis
initial gradient system has no torus zero.

## 3. Axis weights checked directly

The exact derivatives are

    P_x=1+32*x^31*y^40+c*r*x^(r-1)+e*u*x^(u-1)*y,
    P_y=40*x^32*y^39+d*s*y^(s-1)+e*x^u,

where the last term of P_x is absent for u=0.

For minimum y weight, the initial of P_y is the monomial e*x^u.
For maximum y weight, P_x has its unique top monomial 32*x^31*y^40.
For maximum x weight, the same top monomial is again the unique initial
of P_x, since r-1,u-1<=30.

For minimum x weight, the initial of P_x is 1 unless u=1. In that
exception it is 1+e*y, but the initial of P_y is then the monomial
d*s*y^(s-1). Thus this last direction has no common torus zero either.
This explicitly handles derivative terms lost on pure-axis faces and
does not assume (2) in those directions.

All nonzero weight directions are now covered, proving Bernstein
nondegeneracy of the actual gradient system for all the stated coefficients.

## 4. Its mixed volume is positive

The Newton polygon of P_x contains the noncollinear points

    (0,0), (r-1,0), (31,40).

The support of P_y is exactly

    (32,39), (0,s-1), (u,0).

These points are noncollinear because their determinant based at
(0,s-1) is

    32*(1-s)-u*(40-s)<0.

Thus both Newton polygons are two-dimensional, and their mixed volume
is positive. The quoted theorem now gives a nonempty finite critical
locus in the torus, with multiplicity counted by that mixed volume.
Every polynomial mate has zero Jacobian at each such point.

## Scope and computational consequence

This proof excludes the complete three-addition family (1) for arbitrary
nonzero complex coefficients and all polynomial mate degrees. No further
cluster enumeration of its sign cases is needed for counterexample search.
Previously checked finite certificates remain valid evidence at their
original bounded scope; the all-degree conclusion comes from this proof.

The claim is not that generic nondegeneracy suffices. It is the stronger
support calculation above proving nondegeneracy at EVERY stated coefficient
choice. Adding another term on an exposed edge can invalidate that step
by producing a multiple face factor, so the proof does not cover such
extensions or arbitrary first components in the sector.

FIRST BAD BRIDGE: none after making the derivative-initial transfer and
the nonexposed diagonal collinearity explicit. The global root existence
uses precisely the quoted Bernstein theorem, not a newly proved replacement.
No external proof prose or implementation was imported.

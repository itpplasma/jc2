# Polynomial realization of the full polar identity

2026-10-07. Read base: `c9dcfb11dc3c7db1e3db028f6c02400ac98fe47f`.
Author proof; independent reconstruction is required before promotion.

The complete polar curve of a polynomial G carries less Keller information than
its polynomial inverse might suggest. Over C, nonsingularity alone produces a
polynomial H with `J(G,H)=1 mod G_Y`, including scheme multiplicities. A single
explicit pair below also retains the whole source plane, its full finite
normalization, and a mixed-sign missing prime of index one. Its Jacobian is
nonconstant away from the polar curve.

BEFORE/AFTER: the proposed polar pivot had a calibration with H=Y that failed
its full-curve identity. Replacing H by an explicit polynomial makes that same
source geometry pass the identity on the entire polar scheme. Consequently
that identity and polynomial derivative compatibility alone cannot exclude the
control. The hypothetical Keller counterexample class is unchanged. This is a
scoped falsifier of a proposed weakening, not a new Keller exclusion or JC2 proof.

## 1. Question and provenance

The first implication tested is whether a globally nonsingular G, a polynomial
H satisfying `G_X H_Y=1 mod G_Y`, and a mixed-sign actual missing prime of the
pair's full normalization force an obstruction. The control satisfies all these
premises. It does not satisfy `J(G,H) in C*` on the whole source.

The nearest attempt is section 7 of
`research/experiments/source-first/weighted-pole-descent-20261007/result.md`.
That section correctly labels the polar identity as starting data and supplies
no forcing theorem. Its H=Y test rejects a particular mate, not the existence
of a polynomial realization of the identity. The unsigned critical-budget
failure in `research/experiments/cross-library/off-fibre-critical-budget-20261005/`
is separate; no such inequality is reopened here. A focused reservoir search
and direct search for the polar identity found no earlier integrated-Bezout
realization. This is not a literature-wide novelty claim.

OpenAI's math collection supplied a methodological prompt, not a theorem:
the Kaplansky reasoning summary separates an algebraic identity from its
nonzero defect and from faithful realization of its carrier. Here the exact
defect is `J(G,H)-1`; passing to the polar quotient annihilates it. Sources are
pinned to external commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`:

- [Catalogue](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/overview.tex):
  screened for affine geometry, derivations, Jacobian and Keller results.
- [Kaplansky reasoning summary](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/reasoning_traces/kaplansky-direct-finiteness-characteristic-two.pdf):
  read pages 1--6; later stages were searched, not reconstructed.
  Local copy: `literature/openai-math-kaplansky-reasoning-20261006.pdf`.
- [Free tangent-sheaf manuscript](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf):
  read pages 1--2 and screened its overview. Its claimed singular construction
  is not imported. A commuting frame on the plane supplies no extension to the
  normalizer. Local copy: `literature/openai-math-lipman-zariski-20260923.pdf`.

No characteristic-two conclusion, external conjecture resolution, or singular
surface construction is a premise of the proof below.

## 2. The identity is equivalent to nonsingularity

For any `G in C[X,Y]`, the following conditions are equivalent:

    (G_X,G_Y)=C[X,Y];
    there exists H in C[X,Y] with J(G,H)-1 in (G_Y).

Indeed a Bezout identity `A G_X+B G_Y=1` gives the polynomial
`H=integral A dY`, integrating coefficients in C[X]. Then

    J(G,H)=1-G_Y*(B+H_X).

Conversely `J(G,H)-1=G_Y T` gives
`G_X H_Y-G_Y*(H_X+T)=1`. Over C, the unit gradient ideal is equivalent to
the absence of a critical point by the Nullstellensatz. The proof also covers
`G_Y=0` and constant nonzero `G_Y`. It is an identity in the entire polynomial
ring, so no reduced-component approximation or localization is used.

This assertion does not characterize restrictions of a prescribed Keller mate.
It proves that retaining a polynomial H and its compatible partial derivatives
does not by itself turn the polar identity into additional source input.

## 3. One explicit pair on the whole plane

Set `s=X-Y^2` and define

    G=s+s^2 Y=X^2 Y-2XY^3+X+Y^5-Y^2,
    H=Y-XY^2+(5/2)Y^4.

The source change `(s,Y)->(s+Y^2,Y)` has polynomial inverse
`(X,Y)->(X-Y^2,Y)`. Direct differentiation gives

    G_X=1+2sY,                 G_Y=s^2-2Y-4sY^2,
    H_X=-Y^2,                  H_Y=1-2XY+10Y^3,
    G_X H_Y+4Y^2 G_Y=1,
    J(G,H)=1-3Y^2 G_Y.                                      (1)

Thus G is globally nonsingular and (1) holds on every component of the full
scheme `G_Y=0`, with the actual polynomial restrictions of H,H_X,H_Y.
It also holds on every normalized component as an identity of rational
functions, hence controls its complete unit divisor, including all infinity
places. There is no omitted polar component in this assertion.

Nevertheless `J(0,0)=1` and `J(0,1)=-8`. For example on Y=1 its zeros have
`3X^2-18X+8=0`, and these zeros lie off the polar curve because J is one on it.
The pair is generically finite, with field degree eight as proved below.
It is a non-Keller control, not a counterexample to JC2.

The weaker choice H=Y in the nearest attempt has `J=G_X` and fails the polar
identity. Equation (1) supplies the missing polynomial inverse that this
calibration did not test.

## 4. The actual full normalization and missing prime

First form the closed surface Z in `A2_(g,y) times P1_[S:V]` defined by

    y S^2+S V-g V^2=0.                                     (2)

On V nonzero, `s=S/V` gives `g=s+s^2 y`, so this chart is the whole plane
`Spec C[s,y]`. On S nonzero, `t=V/S` gives `y=t^2 g-t`, so that chart is the
whole plane `Spec C[t,g]`. The surface is smooth, integral, and has fraction
field `L=C(s,y)`. Projection to `(g,y)` is projective with finite fibers:
the coefficient of S V is one, so its homogeneous quadratic never vanishes
identically on a fiber. Thus projection is finite, as in the prior two-chart
host. Its ring A0 is the full integral closure of C[g,y] in L. The entire
complement of the source chart is the line `E={t=0}`, with parameter g.

The new h=H extends regularly to Z. On the second chart, writing g=z,

    y=t^2 z-t,
    h=-2t+3t^2 z-t^3 z^2+(3/2)t^4(1-tz)^4.                 (3)

We must check finiteness for the NEW pair, rather than merely reuse the old
normalizer. Put `A=y+(3/2)y^4-h`. On the source `A=s y^2`, and

    A^2+yA-g y^3=0.                                       (4)

Equation (4) has y-degree eight with constant leading coefficient 9/4; after
division by that coefficient it is monic over `R'=C[g,h]`. Hence y is integral
over R'. The ring A0 is finite over C[g,y], so the same finite generators make
it finite over `R'[y]`, and consequently over R'. Also `R' subset A0` by (3).
Normality and the fraction field identify A0 with the FULL integral closure
of R' in L. No alternate carrier or unproved properness of the plane is used.

For the field degree, over `C(h)[y]` the left side of (4), viewed as a
polynomial in g, is linear with coefficient `-y^3`; its constant term has
value h^2 at y=0. These coefficients are coprime. Gauss's lemma therefore
makes it irreducible in `C(h)[g,y]`, and then in `C(g,h)[y]` because its leading
y-coefficient is constant. The map is dominant: its Jacobian is not the zero
polynomial. Finally `s=A/y^2` in the fraction field, so

    [C(s,y):C(g,h)]=8.

By (3), E maps isomorphically onto the target line h=0 and its normal index
is one: `h/t=-2 mod t`. This is an actual MISSING UNRAMIFIED prime of the
new pair's full normalization. The normalized source coordinates have

    v_E(X)=-1, v_E(Y)=1, deg G=5, deg H=4,
    v_E(dX wedge dY)=0, v_E(J)=0.

The first equality for the volume follows from
`ds wedge dy=-dt wedge dz`; (3) gives `J mod t=-2`. Thus the control even
satisfies the local volume-index equality at this prime, while retained
ramification away from the polar curve prevents it from being Keller.

## 5. Result and next admissible input

The polar quotient forgets the nonzero polynomial `-3Y^2 G_Y`. Nonsingularity,
polynomial derivative compatibility, the full polar unit identity, and the
mixed-sign index-one normalizer data coexist on this single source. No
full-conjunction argument using a globally constant Jacobian is refuted.

Any continuation must consume `J(G,H)-1=0` in the WHOLE source, or another
proved Keller consequence that distinguishes this control, at its first hard
step. Requiring a sign for the unit divisor or iterating its automatic norm
does not supply that input. No successor search or new architecture is proposed.

`verify.py` checks differentiation, the chart transport, the monic integral
equation, the boundary Jacobian, positive polynomial automorphisms and a
deliberately changed mate over Q. The universal equivalence and irreducibility
argument are written proofs, not consequences of a degree cutoff.

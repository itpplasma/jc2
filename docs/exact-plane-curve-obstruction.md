# Exact plane curves of every positive genus

Author construction, 9 September 2026; independent review pending.
Exactness of the coordinate form `Y dX` on a smooth closed affine plane
curve does not force rationality. The examples below have nonconstant
units, so they do not settle the constant-unit case needed for the reduced
Keller generic fiber. They are not Keller maps or counterexamples to JC2.

## Construction

Fix any integer `g>=1`, put `n=2g+1`, and define

    f(X)=X^n-X,    p(X)=f'(X)=n X^(n-1)-1.

Let `C` be the closed affine plane curve

    H(X,Y)=4 f(X) (p(X)^2 Y+p'(X))^2-p(X)^6=0.

The polynomials `f,p` are squarefree and relatively prime. Moreover `p'`
does not vanish at a zero of `p`: such a zero is nonzero. No point of `C`
has `f=0`, since then `H=-p^6 != 0`. No point has `p=0`, since then
`H=4f(p')^2 != 0`. Consequently both `f` and `p` are units on `C`.

On this curve set

    z = 2f(p^2 Y+p')/p^3.

Its defining equation gives `z^2=f`. Conversely, on the curve `z^2=f(X)`
with `fp != 0`, set

    Y = pz/(2f)-p'/p^2.

These two regular formulas are inverse and preserve `X`. They give an
isomorphism from `C` to the principal open `fp != 0` of the smooth affine
hyperelliptic curve `z^2=X^(2g+1)-X`. In particular `C` is irreducible and
smooth as a closed embedded plane curve, not merely the image of an
immersion. Its smooth projective completion is a double cover of the
projective line branched at the `2g+1` simple zeros of `f` and at infinity.
Riemann-Hurwitz gives genus `g`.

## Regular primitive

The regular function

    B=z+1/p

satisfies

    dB = (pz/(2f)-p'/p^2) dX = Y dX.

All denominators are units on the actual affine curve. The primitive also
has an explicit ambient polynomial representative. Choose polynomials
`a,b` in `C[X]` with

    a p + b (4f(p')^2-p^6)=1,

which exist because the two factors have no common zero. Modulo `H`,

    u = a-b(4f p^3 Y^2+8f p p' Y)

satisfies `p u=1`. Therefore the polynomial

    2f(p^2 Y+p')u^3+u

represents `B` in the affine coordinate ring. Exactness here is algebraic
exactness with a polynomial representative, not a multivalued integral.

## Remaining unit condition

The functions `f(X)` and `p(X)` are nonconstant units. Thus this construction
does not refute the more restrictive proposal involving constant units.
That proposal remains unproved. Constant units must not be identified with
a single point at infinity: one point is sufficient for constant units,
but the converse fails in general.

For the actual Keller pair, the polynomial identity
`dR=Q dP-kappa y dx` makes `y dx` exact on every smooth `P`-fiber.
The present examples show that this consequence alone cannot supply
rationality. Any use of exact plane curves must retain additional information
such as the generic-fiber unit group or the simultaneous polynomial
companion on the original source plane.

## Provenance

The Luna worker constructed the genus-one example with `f=X^3-X` and
`B=z+1/f'`. The controller extended the same calculation to every `g>=1`
and supplied the ambient polynomial representative. All formulas and their
verification are derived here. No external proof prose or code is imported,
and no historical novelty is claimed. The genus calculation uses only
Riemann-Hurwitz for the displayed double cover.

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

## Relative primitives reconstruct a polynomial companion

Let `P` be any nonconstant polynomial in `S=C[x,y]`, put `k=C(P)`, and
let `B=(C[P] minus {0})^(-1)S`. Suppose `B*=k*`. Then

    y dx is exact in Omega^1_(B/k)
      if and only if
    there is Q in S with Jac(P,Q)=1.

No submersion hypothesis is needed for this equivalence. In particular,
the forward implication includes removal of denominators from a genuinely
localized primitive.

First, `B*=k*` is equivalent to irreducibility of every polynomial `P-c`.
If these polynomials are irreducible, unique factorization proves the unit
statement. Conversely, every irreducible factor `f` of `P-c` is a unit in
`B`, and hence lies in `k intersect S=C[P]`. To check that intersection,
write a member as `a(P)/b(P)` with coprime `a,b`; their Bezout identity
makes `b(P)` a unit of `S`, so `b` is constant. The quotient `(P-c)/f`
also lies in the intersection. Factorization in `C[P]` now forces `f` to
be a scalar multiple of `P-c`. This excludes nonreduced fiber polynomials
as well as reducible ones.

Assume a relative primitive `R` belongs to `B`. The exact sequence of
differentials identifies `Omega^1_(B/k)` with
`(B dx direct-sum B dy)/(B dP)`. There is therefore `H` in `B` such that

    dR-y dx=H dP.

Taking the absolute exterior derivative gives `Jac(P,H)=-1`. Write
`-H=A/s(P)` with `A` polynomial and `s` a nonzero polynomial in one
variable. Then `Jac(P,A)=s(P)`.

For a root `c` of `s`, the derivation `D=Jac(P,-)` induces a nonzero
derivation on the fraction field of the integral curve `P=c`. Indeed,
the irreducible polynomial `P-c` cannot divide both partial derivatives
of `P`, whose nonzero members have smaller degree. The constants of this
derivation are exactly `C`: a nonconstant element in its kernel would
make the curve's function field a finite separable extension of a field
on which the derivation is zero, forcing the whole derivation to vanish.

Since `D(A)` vanishes modulo `P-c`, the residue of `A` is a constant
`a_c`. Thus `A-a_c=(P-c)A_1` with `A_1` polynomial, and

    D(A_1)=s(P)/(P-c).

Repeating for every factor, including multiplicities, produces a polynomial
`A_final` with `D(A_final)=lambda` for some nonzero constant `lambda`.
Then `Q=A_final/lambda` is the required polynomial companion. This argument
also works when an intermediate integral fiber is singular.

Conversely, `Jac(P,Q)=1` makes the polynomial form `y dx-Q dP` closed.
Polynomial integration gives its polynomial primitive; reduction modulo
`dP` proves relative exactness.

Consequently, on actual generic fibers the constant-unit exactness
conditions already recover a Keller pair with irreducible fibers.
Proving rationality from them still requires the missing global argument;
the reformulation has not weakened that requirement. A theorem for curves
over `C` alone would also need care over `C(P)`: constant units over the
ground field need not remain constant after algebraic extension.

## Derivation record

The Luna worker constructed the genus-one example with `f=X^3-X` and
`B=z+1/f'`. The controller extended the same calculation to every `g>=1`
and supplied the ambient polynomial representative. All formulas and their
verification are derived here. No external proof prose or code is imported,
and no historical novelty is claimed. The genus calculation uses only
Riemann-Hurwitz for the displayed double cover.
The Astra-low worker and controller derived the reverse reduction using
the differential sequence, unique factorization and separability, with
the complete denominator argument written above. It is an author proof,
not independent certification or a proof of JC2.

## Tangent fields and transverse jets

The primitive does not determine tangent-field indices. Let C={F=0} be
smooth and geometrically integral, and let B lift a primitive of y dx.
Write X_G=G_y partial_x-G_x partial_y. Then

    D_B=X_B+y partial_y,       div D_B=1,
    i_(D_B)(dx wedge dy)=dB-y dx.

Thus D_B is tangent to C. Smoothness gives Der(O(C))=O(C) X_F:
the partial derivatives of F generate the unit ideal on C, and their
syzygy is generated by (F_y,-F_x). But replacing B by B+F H changes
this restriction by h X_F, because

    D_(B+FH)=D_B+H X_F+F X_H.

Every h in O(C) has a polynomial lift. The same primitive therefore
allows any tangent restriction, including zero or the nowhere-zero X_F.
This freedom remains under the constant-unit hypothesis. In the zero
choice D_B=F E, the exact global identity is div(F E)=1.

Moreover every smooth plane curve admits this last identity to every
finite transverse order, even without an exact primitive. Choose E_0
with E_0(F)=1+F q, possible since (F,F_x,F_y)=S. Initially
L(E_0)=div(F E_0)=1+F a_1. If L(E^(N-1))=1+F^N a_N, set

    E^N=E^(N-1)-F^N a_N E_0/(N+1).

The product rule gives

    L(F^N a_N E_0)=(N+1)F^N a_N
       +F^(N+1)((N+1)a_N q+div(a_N E_0)).

Hence L(E^N)=1 modulo F^(N+1). The compatible fields yield a formal
solution in the F-adic completion, but no polynomial degree bound or
termination. Formal solvability alone consequently supplies no genus
constraint. A polynomial solution would give exactness by integrating
the globally closed polynomial form i_(FE)(dx wedge dy)+y dx;
that ambient polynomial integration does not follow from a formal solution.

For the actual Keller coordinate F=P, the given companion already gives
E=X_Q/kappa with div E=0 and E(P)=1. Constructing that stronger transverse
field is therefore not a new missing premise for JC2. The remaining
question is global genus or inversion despite its existence.

These are author derivations, with independent review pending. The
invariant-curve notation was compared with Christopher, Llibre and Pereira,
[Multiplicity of invariant algebraic curves in polynomial vector fields](https://msp.org/pjm/2007/229-1/pjm-v229-n1-p04-s.pdf),
Sections 2A-2B, printed pp.67-68, checked 9 September 2026. A foliation
obtained by dividing the common factor F out of F E is transverse to C;
an invariant-leaf theorem for that reduced foliation cannot treat C as
its leaf. No such theorem is used to infer genus zero here.

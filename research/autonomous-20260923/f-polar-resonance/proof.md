# Finite leading-coefficient resonance in the mixed F rectangle

23 September 2026. AUTHOR-PROOF; independent review pending. Base commit
`00ce8519e30f6ec5c7764309935cfbcc33c20fcc`.

## Statement and scope

Let

    B=C[x,w,z]/(z²-1-4x²w),

and let `A in C[x,w]` have `m=deg_x A>=2`, `n=deg_w A>=2`, with
`[x^m]A` and `[w^n]A` nonzero constants. Fix an integer
`2n<d<m-1`. There is an explicitly defined **finite** set
`E(A,d) subset C*` such that, for every polynomial `h(z)` of degree
`d` whose leading coefficient is outside `E(A,d)`, the regular function
`F=A(x,w)+h(z)` has an actual critical point on `Spec B`. In particular,
it cannot have a regular nonzero-constant Poisson mate. All lower
coefficients of `h` are arbitrary.

This removes all but finitely many leading-coefficient hyperplanes from
the exact middle-degree gap of the reviewed mixed-rectangle theorem.
The result says nothing about the exceptional hyperplanes, and does not
produce an arbitrary-pair normal form or a JC2 proof. For `d<=2n`, the
reviewed VL-B theorem already excludes rational mates; for
`d>=m-1`, the reviewed mixed-rectangle theorem gives a critical point
without exceptional coefficients. Thus the present statement is only
new in the displayed gap.

The original carrier is the displayed surface, with the actual
Poisson bracket from the F endpoint. Its consumer is the F bracket-one
producer. The two-dimensional relation, its retained lines, and the
complete polar curve are essential; this argument makes no assertion
about the three-dimensional Keller control.

## The polar curve and its omitted places

Put `D=x A_x-2w A_w`. On `x!=0`, `(x,z)` are regular coordinates with
`w=(z²-1)/(4x²)`, and

    F_x=D/x,                 F_z=h'(z)+R,
    R=z A_w/(2x²).                                              (1)

The coefficients of `x^m` and `w^n` in `D` are respectively the
nonzero constants `m[x^m]A` and `-2n[w^n]A`. Hence on every irreducible
component of `D=0`, each of `x,w` is integral over the polynomial ring
of the other. Neither coordinate is constant on such a component:
specializing either one leaves a nonzero polynomial of positive degree
in the other. No component is contained in `x=0`. Passing to the finite
double cover `z²=1+4x²w` preserves these properties componentwise.
Every component of this polar double cover therefore has a place at
infinity. At every such place, both `x,w` have poles. If their pole
orders are `p,r>0`, then `z` has pole order

    q=p+r/2>0.                                                  (2)

This is the reviewed mixed-rectangle polar construction, with no new
source transfer.

If `F` has a critical point on either retained line, we are done.
Otherwise every finite place omitted by `x!=0` is a **pole** of `R`,
as follows. At such a place `x=0`, `w=w0` is finite, `z=±1`, and
`D=0` gives `w0 A_w(0,w0)=0`. On the retained lines `dz=0`, so
`A_x(0,w0)` and `A_w(0,w0)` cannot both vanish under our assumption.
If `w0!=0`, then `A_w(0,w0)=0` and the polar identity gives
`R=z A_x/(4xw)`, a pole. If `w0=0` and `A_w(0,0)!=0`, the expression
`z A_w/(2x²)` has a pole. In the remaining case `A_x(0,0)!=0`, and
the same polar identity gives a pole: `w` cannot vanish identically
on the component because `D(x,0)=x A_x(x,0)` is nonzero. Since
`h'(z)` is regular at all these finite places, every such place is
a pole of `F_z`.

## The finite exceptional set

Let `P` run through the finitely many infinite places on the smooth
projective normalizations of all irreducible polar-double-cover
components. Write `q_P=-ord_P(z)>0` and `rho_P=-ord_P(R)`, with
`rho_P=-infinity` if `R` is identically zero on a component. Define
`E(A,d)` by considering only places satisfying

    rho_P=(d-1) q_P.                                           (3)

At such a place choose a uniformizer `t`, and write

    z=z_P t^(-q_P)+higher terms,
    R=R_P t^(-(d-1)q_P)+higher terms,

where `z_P,R_P` are nonzero. Insert the single number

    c_P=-R_P/(d z_P^(d-1))                                    (4)

into `E(A,d)`. The ratio is unchanged by changing the uniformizer,
because the pole orders in (3) match. The finite set may be empty.

Let `h(z)=c z^d+` lower terms with `c!=0`. At any infinite place,
`h'(z)` has pole order `(d-1)q_P`; lower coefficients have strictly
smaller pole order. If (3) fails, the larger of the two distinct pole
orders of `h'(z)` and `R` survives. If (3) holds and `c!=c_P`, their
leading coefficients do not cancel. Consequently `F_z` has a pole at
**every** infinite place whenever `c` lies outside `E(A,d)`.

Take any polar-double-cover component. Its projective normalization
has an infinite place, where `F_z` has a pole. A nonzero rational
function with a pole on a complete curve has a zero. No zero lies at
an infinite place or a finite omitted place, since all are poles.
Therefore a zero lies in the actual `x!=0` surface chart. Equation
(1) also gives `F_x=0` there. This is an actual critical point, even
if its image is a singular point of the polar curve. A regular mate
with nonzero constant bracket would make `dF` nowhere zero, so no such
mate exists.

## A concrete resonance, and what it does not show

For `A=x^9+x^8w+w²+x`, `m=9`, `n=2`, and the middle degree `d=6`, the
infinity edge `x/w -> -2/3` has `q=3/2` in `w`-valuation units.
There `R` and `h'` have equal pole order, and equation (4) gives
the possible leading coefficient `-1/432`. The other edge is
`x^8/w -> 2/3`; there `h'` strictly dominates `R`. Thus
`E(A,6)={-1/432}`. In particular all degree-six `h` with another
leading coefficient give actual critical points. The exceptional
coefficient is a **necessary condition to evade this proof**, not
evidence of a submersion. Both retained restrictions have degree two,
and `A_x(0,w)=1`, so the example has no retained-line critical point.

The first meaningful falsifier of the theorem is an exact critical-free
`A+h` with a leading coefficient outside the computed finite set; it
must pass the ambient relation-plus-minors unit-ideal test. Testing the
exceptional coefficient instead probes the remaining open case.

Closest unchanged source: `research/autonomous-20260923/f-mixed-rectangle/proof.md`
and its independent Astra review. The finite set here is a valuation
construction, not a finite CAS search or a claim that any exceptional
member has a mate.

# Contracted curves in the Darboux triad

22 September 2026. Author: Astra Max, `next_universal_strategy_max`.
Writing base: `08cd5b15e16ce2ead2d14c17cf7a79fda9b77767`.
**AUTHOR-PROOF; fresh independent review required.**

The reader is the source-proof worker testing the birational contraction
step after [the Low handoff](low-handoff.md). This continuation proves a
stronger obstruction to affine-line components, but refutes the proposed
general producer of such a component. The full nonsingular-triad
contradiction remains OPEN. The frozen residue adapter is unchanged.

## 1. The contraction bridge is false

There exists a birational morphism

    phi:A2_(x,y) -> A1_U x P1_T

whose first coordinate is a submersion and whose only contracted curve
is isomorphic to `C*`. In particular the source being the affine plane,
the target being smooth, and the first coordinate having no critical
points do not force a contracted affine line.

Put

    w=xy-1,      u=xw=x^2 y-x,
    phi(x,y)=(u,[w:y]).                                (5)

The projective pair `(w,y)` has no common zero, since `xy-w=1`.
Thus (5) is a morphism on the whole original plane. Its first coordinate
is nonsingular: `u_x=2xy-1`, `u_y=x^2`, and the exact certificate

    -(2xy+1)u_x+4y^2 u_y=1

puts one in the gradient ideal.

On the source chart `y!=0`, write `t=w/y`. Direct differentiation gives

    Jac(u,t)=-t^2.                                    (6)

On the complementary source chart `w!=0`, write `s=y/w=1/t`. There

    Jac(u,s)=1.                                      (7)

The two charts cover the plane. Equation (7) implies that no curve in
`w!=0` is contracted, and (6) shows that the remaining critical locus
is exactly `E={w=0}`. This curve is `xy=1`, hence isomorphic to `C*`.
It is sent to `(U,T)=(0,0)`, so it is indeed contracted. These statements
prove that it is the **only** contracted curve, rather than merely one
punctured contracted component among others.

The inverse on a dense finite-`t` target chart is

    x=Ut/(U-t),          y=(U-t)/t^2.                 (8)

On the `s` target chart it is

    x=U/(Us-1),          y=s(Us-1).                   (9)

Both compositions in (8) are the identity as rational functions. More
precisely, (9) identifies the whole open subset `{w!=0}` with
`{t!=0, Us!=1}`. This also supplies a direct birationality proof.

The line `x=0` is not contracted: on it `u=0` and `t=-1/y`, interpreted
projectively at `y=0`. Thus the example does not hide the additional
contracted affine line present in the polynomial map `(xw,w)`.

The missing target curves make the boundary issue explicit. They are

    L={t=0},          Gamma={t=U}.

Both are affine lines in `A1 x P1`, meeting at `(0,0)`. The image of
(5) is precisely

    (A1 x P1 minus (L union Gamma)) union {(0,0)}.

The intersection point is replaced by the contracted `C*`. Indeed
`chi(A1 x P1)=2`, `chi(L union Gamma)=1`, and `chi(C*)=0`, so this
description gives `chi(A2)=1`. Euler characteristic therefore yields
no contradiction. The second missing curve is a section over `U`,
not a second fixed value of the projective coordinate.

## 2. Every triad component needs a nonconstant unit

Assume polynomials `u,A,B` satisfy the actual algebraic checkpoint

    (A,B)=S=C[x,y],        (u_x,u_y)=S,
    W=B-A,                A B W!=0,
    B D(A)-A D(B)=A B W,   D=Jac(u,-).                 (10)

Birationality is not needed in this section.

**Unit obstruction.** Every irreducible component `E` of `{ABW=0}`
has a nonconstant unit in its coordinate ring. In particular no such
component is isomorphic to `A1`.

First, comaximality and (10) give polynomial cofactors

    D(A)=A a,       D(B)=B b,       a-b=W,
    D(W)=W(b-A).                                      (11)

For example, reduce (10) modulo `A`; the image of `B` is a unit, so
`D(A)` is divisible by `A`. The other identities follow in the same
way or by subtraction. In characteristic zero every irreducible factor
`p` of any of `A,B,W` consequently satisfies `p | D(p)`.

Every such curve `E={p=0}` is vertical for `u`. The derivation induced
by `D` on its function field is nonzero: the vector field `D` has no
zero on the source, and is tangent to `E` at a smooth generic point.
It annihilates the restriction of `u`. A nonconstant element of a
one-variable function field in characteristic zero has a finite
separable extension over the rational field it generates. A derivation
annihilating that element would therefore vanish on the whole function
field. It follows that `u|E=c` for a constant `c`.

The fibre `u=c` is smooth and reduced. Hence `E` is smooth, its distinct
fibre components are disjoint, and

    u-c=p H,               H|E is a unit.              (12)

The last assertion follows directly from `du|E=(H|E) dp|E` and the
absence of critical points of `u`.

Suppose now that `O(E)^*=C*`, and first suppose that `p` divides `A`.
Write `A=p^m H_A`, `m>=1`. All other components of `A=0` are vertical
for `u`. They cannot intersect `E`: any intersection would put them
in the same smooth fibre. Thus `H_A|E` is a unit. Comaximality makes
`B|E` a unit as well. Under the assumption on the unit group,

    H|E,       H_A|E,       B|E

are all nonzero constants.

There is no need to straighten `E` by a polynomial automorphism. From
(12),

    D(p)/p=Jac(H,p).

The derivation `Jac(p,-)` is tangent to `E` and kills every function
whose restriction to `E` is constant. Consequently `(D(p)/p)|E=0`.
Likewise the derivation induced by `D` kills the constant restrictions
of `H_A` and `B`. Restricting the polynomial cofactors in (11) gives

    a|E=(m D(p)/p+D(H_A)/H_A)|E=0,
    b|E=(D(B)/B)|E=0.

But `(a-b)|E=W|E=B|E!=0`, a contradiction.

If `E` is a component of `B`, interchange `A,B` and retain `u` in
(10). If it is a component of `W`, use the pair `W,B` and replace `u`
by `-u`. Direct substitution preserves (10), with the appropriate
sign. The same argument therefore treats all three divisors.

The proof uses only source algebra, smoothness of `u`, and the unit
group of the actual curve. It includes the affine-line case without
an Abhyankar--Moh premise. When the generic `u`-fibre is rational, its
finite fibre components are also rational; the conclusion requires at
least two punctures on each component in `{ABW=0}`.

## 3. Scope of the failed producer

For the triad, set `t=B/W`. Equations (10)--(11) make the three divisors
`t=0,1,infinity` vertical for `u`, and hence contracted by
`(u,[B:W])`. Away from `{ABW=0}`, the differential identity gives

    Jac(u,t)=AB/W!=0.

Thus, under the separate birational field condition, the contracted
curves are exactly the components of `{ABW=0}`. The unit obstruction
would give a contradiction if one could prove that this particular
exceptional divisor contains an affine line.

Example (5) refutes the proposed broader claim that a nontrivial
birational morphism from the plane to `A1 x P1`, with nonsingular
first coordinate, must contract an affine line. It also refutes that
claim with generic rationality added: its generic `u`-fibre has
parameter `x`, with `y=(u+x)/x^2`, and is `C*`.

It does **not** refute the narrower triad implication. In (5), the
fibre `t=1` is `y(x-1)=1` and `u` is nonconstant on it; the fibre
`t=infinity` is `y=0` and maps isomorphically by `u=-x`. Only `t=0`
is contracted. Taking the displayed projective pair and defining
`B=w`, `W=y`, `A=w-y` does not satisfy (10). The example therefore
does not provide a nonsingular triad or a polynomial Keller mate.

The precise surviving producer is an affine-line existence theorem
that uses the **three specified contracted projective fibres** (or
uses the exact Hamiltonian identity itself). Smooth target geometry,
birationality, rational fibres, source factoriality and the Euler
characteristic alone are insufficient, as (5) realizes all of them.
No classification theorem giving the strengthened assertion has been
proved or imported here. This bounded continuation stops at that
decisive countercontrol, without adding another special-family search.

## 4. Exact checks

The following identities were checked with SymPy over the rationals
in `/Users/ert/code/infra/.venv/bin/python` on 22 September 2026:

* the gradient and projective-pair Bezout certificates;
* the Jacobians (6) and (7);
* both rational compositions in (8), and substitution of (9) into
  `(u,s)`;
* contraction of `xy=1` and noncontraction of `x=0`.

All final checks passed. An initial incorrectly typed gradient Bezout
identity failed and was replaced by the displayed exact certificate.
The geometric claim does not depend on a bounded search. The intrinsic
unit obstruction is a proof in characteristic zero, rather than an
extrapolation from these computations. Neither result is independently
reviewed by its author.

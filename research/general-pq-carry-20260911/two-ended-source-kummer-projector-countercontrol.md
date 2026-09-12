# Two-ended source-finite support does not annihilate a Kummer character

12 September 2026. EXACT HOSTILE CONTROL; independent review pending. The
unrestricted JC2 target remains OPEN.

This is the smallest exact separation found between the source-character
finite-support condition and the deck-complete Kummer projector condition. It
is an auxiliary-cover control, not a JC2 counterexample.

## 1. Genuine polynomial Keller base

Use plane coordinates `(x,y)` and

    A=x,                 B=y+x.

Then

    J(A,B)=1,
    g_1(r,q)=r,          g_2(r,q)=q-r,

and all four polynomial inverse identities hold. Put the independent Kummer
cover over the same `x`-line:

    C: Y^2=x^2+1,
    sigma(Y)=-Y.

The deck involution fixes `x`, `y`, `A`, and `B`. Define the complete retained
element and its selected-sheet tail by

    T=y+Y = B+S_-,       S_-=Y-x.

The element `T` is regular on the affine Kummer surface
`C[x,y,Y]/(Y^2-x^2-1)`, but

    Pi_1(T)=(T-sigma(T))/2=Y != 0.

Thus affine regularity of the complete auxiliary element does not imply
Kummer field membership in the original plane field.

## 2. Both selected endpoint charts are regular

At infinity, set `u=x^(-1)` and choose the branch `Y/x -> 1`. Then

    Y=x(1+u^2)^(1/2)
      =x + (1/2)u - (1/8)u^3 + (1/16)u^5 + O(u^7),

so

    S_-= (1/2)u - (1/8)u^3 + (1/16)u^5 + O(u^7).

At zero, choose `Y -> 1`. Then

    S_-=1-x+(1/2)x^2-(1/8)x^4+O(x^6).

The two endpoint symbols of the radicand are respectively `x^2` at infinity
and `1` at zero, both squares. The selected negative tail is regular in both
displayed endpoint parameters, while `Pi_1(T)=Y` remains nonzero.

The other infinity sheet changes the polynomial part: its expansion has
`Y=-x-(1/2)u+...`. Hence selected-sheet tail regularity is not the same as
regularity of the projector on the complete endpoint fibre.

## 3. Commuting source chart and exact finite-support annihilator

Add a separate source chart and normalized coefficient algebra

    x=z^2,       w=zt,
    (z,t)->(-z,-t),

and lift the source action by fixing `Y`. It commutes with `sigma`, fixes
`x,w`, and preserves `Y^2=z^4+1`. A compatible depressed normalized source
polynomial is, for example,

    A_src=t^4+t^2,

with the only nonzero lower coefficient `u_2=1`. The retained element is
`T=w+Y`, hence is source invariant. This coefficient has

    uhat_2=z^2 u_2=x in C[x],       deg_x(uhat_2)=1<=2,

and, with `E=z*d/dz`,

    (E+2) E (E-2) u_2=0.

So the exact source finite-support Euler annihilator is satisfied, including
its zero/constant mode, while the independent Kummer projection remains

    Pi_1(T)=Y.

This shows that source finite support controls the coefficient-field modes but
does not constrain an independent Kummer character carried by the complete
retained element. The source polynomial is included only to realize the exact
source hypotheses algebraically; it is not asserted to satisfy the Magnus
recursion or to be coupled to the Keller base.

## 4. Exact boundary and non-claims

The example falsifies only the implication

    selected two-ended endpoint regularity
    + affine regularity
    + source covariance/finite-support control
    => all nontrivial Kummer projectors vanish.

It does not satisfy the stronger hypothesis that every `Pi_j(T)` is regular
at every affine divisor and every point of both complete endpoint fibres. That
stronger pole-budget condition is precisely the valid annihilation hypothesis:
properness then makes each projector constant, and a nontrivial character
forces it to be zero.

The source-root cover, auxiliary Kummer cover, and Keller-sheet normalization
remain distinct. No Magnus realization, original-plane counterexample,
global tail construction, or unrestricted JC2 conclusion is claimed.

Replay:

    check_two_ended_source_kummer_projector_countercontrol.py

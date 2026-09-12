# The selected D-adic place is not a dicritical place

12 September 2026. AUTHOR PROOF with exact replay; original unrestricted plane
JC2 remains OPEN.

## Exact valuation dictionary

For

    A=D^p+sum_(h=0)^(p-2) C_h D^h,
    deg_t D=beta,       deg_t C_h<beta,

the Laurent expansion at \(t=\infty\) defines

    v_infty(f)=-deg_t(f),       v_infty|_{C(z)^*}=0.

The monic leading terms are unique, because for \(h\le p-2\),

    v_infty(C_h D^h) >= -(beta-1)-beta*h > -beta*p.

Hence

    v_infty(A)=-beta*p.                                  (1)

For the polynomial Magnus part with top effective column \(q\), its leading
term is \(t^{beta*q}\), so

    v_infty(B)=-beta*q.                                  (2)

On the selected branch \(Y^p=A\),

    v_infty(Y)=-beta.                                     (3)

These formulas retain arbitrary digits, moving lower coefficients, fixed
Magnus constants and the complete later tail. Multiplication by a nonzero
coefficient-field factor does not alter them.

## Dicritical distinction

An original-plane dicritical divisor for a nonproper component requires a
valuation \(v\) of \(\mathbb C(x,y)\) with

    v(x)<0 or v(y)<0,
    v(P)>=0, v(Q)>=0,

and a nonconstant residue map from the boundary divisor to the nonproper-value
curve. The selected D-adic place instead has negative values on the target
polynomial coordinates represented by A,B, as (1)--(2) show. It is the
auxiliary target-infinity place and cannot simply be renamed an original-plane
dicritical place.

The missing characteristic/Puiseux construction must therefore select a
different place and produce simultaneous expansions

    x=x(u,xi),       y=y(u,xi),

such that a source coordinate has a pole, both P,Q have nonnegative order,
and their residues vary with xi. The D-adic expansion supplies none
of these three conditions by itself. Auxiliary Kummer ramification can remain
over an affine divisor even when the original Keller map is an automorphism.

This is an exact obstruction to the direct identification shortcut, not a
proof that an attachment theorem cannot exist. G1 remains the construction of
that second place from the linked complete equations and a surviving
source/Kummer projector.

Replay: check_dadic_infinity_not_dicritical.py.

# Canonical Euclidean reduction need not preserve closed rows after localization

Author derivation, 9 September 2026; independently reviewed by Sol low.
The complete revised proof at SHA-256
`44a9e2d2d37aab500e7fabcd1fadc78425b84a1a06787988004591fc038c6681`
passed review, including the polynomial-source qualification. Negative
transfer result only; unrestricted JC2 remains open.

## Exact source and proposed transfer

QIso base: `43cd295ae7ce4c36dfade3e5bb5da5368f11c952`.
`docs/rational-stabilizer-normal-closure.md`, Section 2, factors every matrix in
SL2(C[q]) by Euclidean row operations over the one-variable polynomial PID.
That argument concerns an already realized polynomial gauge group. It places
no differential integrability requirement on intermediate matrix rows.
Source SHA-256:
`3786a485616fa31049bc0cb529d54ba7a6ad95f3700789bf1fee3050197913c5`.
The source worktree patch against this base was empty when frozen.

The attempted transfer is to apply the canonical Euclidean algorithm to the
x-derivative column of a plane Jacobian matrix, after passing to C(y)[x], and
integrate each row operation as a coordinate change. The example below shows
that determinant 1 and initially closed rows, over this PID, do not suffice.

## Universal identity locating the missing condition

Use Jac(U,V)=U_x V_y-U_y V_x. Let P,Q belong to C(y)[x],
Jac(P,Q)=1, and deg_x Q>0. Perform canonical Euclidean division

    P_x = a Q_x + r,       deg_x r < deg_x Q_x,

with zero remainder permitted. Put b=P_y-a Q_y. Then

    r Q_y-b Q_x = 1,
    b = (r Q_y-1)/Q_x,
    Jac(a,Q) = r_y-b_x.

The last identity follows by differentiating P_x with respect to y and P_y
with respect to x and equating their mixed derivatives. In particular,

    dP-a dQ = r dx+b dy,
    d(dP-a dQ) = -Jac(a,Q) dx wedge dy.

Thus a primitive for the reduced row is possible only if Jac(a,Q)=0. The
determinant identity by itself does not impose this condition.

## Exact canonical-quotient countercontrol

All entries already lie in the smaller localization L=C[x,y,y^{-1}], endowed
with the usual commuting derivations d/dx,d/dy. Set

    P = x + 2 x^3/(3 y^3),
    Q = y + x^2/y^2.

These are regular on y!=0, and

    P_x = 1+2x^2/y^3,       P_y = -2x^3/y^4,
    Q_x = 2x/y^2,           Q_y = 1-2x^2/y^3.

Direct multiplication gives Jac(P,Q)=1. Their x-degrees are 3 and 2, so the
larger-degree row is oriented first. Canonical Euclidean division in C(y)[x]
gives exactly

    a=x/y,       r=1,       b=-x/y,
    P_x=(x/y)Q_x+1,         deg_x r=0<1=deg_x Q_x.

Both original rows are exact, and the reduced matrix still has determinant 1:

    [[r,b],[Q_x,Q_y]] = [[1,-x/y],[2x/y^2,1-2x^2/y^3]].

Nevertheless,

    Jac(a,Q)=1/y=r_y-b_x,
    dP-a dQ=dx-(x/y)dy,
    d(dP-a dQ)=-(1/y) dx wedge dy != 0.

Consequently this particular canonical row operation has no primitive even
locally on a nonempty open subset of y!=0. In particular it does not give a
polynomial coordinate reduction or an elementary target shear.

## Scope and first unresolved bridge

The control refutes the field-level claim that canonical Euclidean reduction
preserves closed Jacobian rows merely from determinant 1 and initial closedness.
It does not refute that claim under the stronger hypothesis P,Q in C[x,y].
P and Q above have genuine poles along y=0. No automorphism of the localization
is asserted, and no counterexample to JC2 or to the QIso theorem is asserted.

For a genuine polynomial Q of total degree n, a generic linear source change
can make its coefficient of x^n a nonzero constant: choose the x direction v
with Q_n(v)!=0, where Q_n is the leading homogeneous part. Complete v to a
determinant-one source basis. Then Q_x has leading x coefficient n Q_n(v),
a nonzero scalar. Euclidean division of a polynomial P_x by Q_x consequently
stays in C[y][x], and a,r,b are all polynomial. Thus coefficient denominators
can be removed in this orientation; they are not an established obstruction
for polynomial Keller pairs.

The remaining unproved bridge is Jac(a,Q)=0 for that canonical quotient of a
genuine polynomial Keller pair. The example does not decide it. It proves that
the new QIso PID factorization, used merely with determinant 1 and initially
closed rows over C(y)[x], cannot supply it. The group-theoretic normal-closure
computation adds no curvature equation. The new HC4 QG6 rank exclusion supplies
no equation that repairs it either. No conditional inversion criterion is
promoted from this calculation.

## Replay and provenance

Companion script:
`research/check_canonical_euclidean_localization_20260909.py`.
The controller replay passed nine exact assertions with SymPy 1.14.0.
Replay from the repository root:

    uv run --no-project --with sympy==1.14.0 python -I research/check_canonical_euclidean_localization_20260909.py

It independently differentiates P,Q and uses symbolic Euclidean division;
the displayed calculations above are the complete proof, not an inference
from sampled pairs. No external theorem is needed for this control.

HC4 new inputs inspected at `36a8e80fd2eff1150886adb003ae2778a5cd755d`:
`docs/quadratic-gradient-rank-six-bound.md` and
`docs/qg6-nonconverse-control.md`. Their author-premise rank conclusions are not
used in the proof and no universal claim in them is independently promoted.

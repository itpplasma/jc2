# Long bracket-row countercontrol

12 September 2026. AUTHOR PROOF / EXACT FINITE-DEPTH NEGATIVE CONTROL;
independent review pending. Original unrestricted JC2 remains OPEN.

This control tests whether repeatedly imposing intermediate bracket rows, by
itself, forces a square defect to disappear on a common-factor stratum. It
does not: an exact recursive polynomial lift survives through row 60.

## 1. Common-factor square system

Let `gamma^3=36` and define

    H=z+gamma*x/6,
    V=gamma^2*z/6+x,
    U=H*V,
    R=H*S,
    Q=H*V^2-x^2*S,                                  (1)

where `S` is a formal power series in `x` with polynomial coefficients in
`z`. The square identity

    U^2=H*Q+x^2*R

is exact for every `S`. At `x=0`,

    (H_0,U_0,Q_0,R_0)
      =(z,gamma^2*z^2/6,gamma*z^3,z^4),

so the leading data lie on a proper-power zero-resultant stratum.

## 2. Exact recursive bracket cancellation

Use the normalized bracket with `delta=3`, `rho=2`:

    B=(x*U_x-4U)Q_z-U_z(x*Q_x-5Q)
      -2*((x*H_x-3H)R_z-H_z(x*R_x-6R)).             (2)

Start with

    s_0=z^3,
    s_1=gamma*z^2/2,
    s_2=-gamma^2*z*(3z^2-4)/48,
    s_3=-9z^2/8,

and write `S=sum s_j(z)x^j`. At order `k>=4`, the coefficient of a fresh
polynomial `s_k` in `[x^k]B` is exactly

    L_k(s_k)=2z*(3z*s_k'+(k-3)s_k).                    (3)

For a monomial `z^d`, this is

    L_k(z^d)=2*(3d+k-3)z^(d+1),

which has no resonance for `k>=4,d>=0`. The exact recurrence checker computes
the forced polynomial `s_k` through `k=60`; every forcing term is divisible by
`z`, and the resulting full bracket satisfies

    [x^k]B=0,   0<=k<=60.                              (4)

The coefficient degrees remain at most three in the replay, so this is a
small exact rational recurrence rather than a numerical or modular search.

## 3. Boundary and missing hypotheses

This is not an all-order formal Keller proof, a source-compatible plane pair,
or a terminal counterexample. It omits the independent source-root action,
the opposite endpoint chart, scalar/post-scalar rows, and original-plane
polynomial descent. Its exact conclusion is narrower:

    any proposed transport theorem using only finitely many intermediate
    bracket rows can be defeated on this retained zero-resultant stratum
    unless it also uses source and two-ended descent data.

The replay depth is explicitly bounded at 60; no universal conclusion is
drawn from the observed nonresonance beyond that checked recurrence.

Replay:
`check_long_bracket_row_countercontrol.py`.

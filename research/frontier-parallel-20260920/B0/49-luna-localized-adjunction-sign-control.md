# B0 localized adjunction-sign control

20 September 2026. **LUNA REVIEW; SCOPED FALSIFIER, NOT A KELLER SOURCE.**

This note records an exact control for the live B0 target
`ord_p(eta_i) <= ord_p(H_i)`. It shows that the adjunction identity and
`J=1` alone do not supply that sign when the source is allowed to be
localized/rational.

## Control

On the Laurent localization in which `x` and `z=x^2+1` are invertible, put

    h = x*y - 1,
    P = z^2,
    Q = z^3 + h/(4*x^2*z).

Direct differentiation gives

    J(P,Q)=1.

For `T=Q^2-P^3` and `R=(4*x^2*z)^(-1)`, exact factorization is

    T = h*R*(2*z^3 + h*R).

Thus `h=0` is a component of the normalized zero locus. Parametrize it by
`t=x`, `y=t^(-1)`, so `z=t^2+1`; `t=0` is a finite nonzero-`z` point.
For the normalized branch, the residue differential is `eta=dt/t`, hence
`ord_0(eta)=-1`. The cross-factor quotient restricted to `h=0` is

    H|_{h=0} = z^2/(2*t^2),

so `ord_0(H)=-2` and

    ord_0(eta)-ord_0(H)=1.

The proposed sign `ord(eta)<=ord(H)` therefore fails exactly.

## Scope and nonclaims

The source is a Laurent localization and the target coordinates are rational
in the unrestricted source coordinates. This is not a polynomial `A^2`
Keller pair and is not an RNS rectangle control. It only kills a proof based
on boundary/divisor degree, the adjunction identity, and `J=1` without an
additional whole-polynomial-source argument. The exceptional strata (zeros of
`z`, infinity, collisions, and singular carrier points) are not being used.

**First unsupported implication:** literal RNS support plus the constant
Jacobian has not been converted into an effective finite-boundary inequality
for `div(eta)-div(H)`. The live B0 target remains the source-global sign or an
equivalent aggregate inequality.

## Finite replay

Verify the displayed Jacobian, factorization, normalization, and valuations;
then test the three source-boundary strata of a literal RNS factor separately.

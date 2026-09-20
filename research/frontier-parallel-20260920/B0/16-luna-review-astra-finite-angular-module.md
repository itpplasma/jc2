# Luna review: B0-15 Astra finite angular module

20 September 2026. **PASS WITH SCOPE; FAIL WITH SCOPE for the RNS
application.** Fresh review of `15-astra-finite-angular-module-classification.md`
at author commit `0b29f37d47a931aa0812acb6a8a42151d15ba253`.

The canonical one-form is closed under `J(P,Q)=1`, the primitive `S` exists,
and `X=Cx partial_x-J(S,-)` satisfies `XP=rP`, `XQ=sQ`, `XS=C x S_x`.
The covariant spectral identity is valid only for `X+ad_S=CE`; removing
`ad_S` is not justified. Target-shear formulas are correct, but no descent
invariant follows.

The coupled RNS identities, including
`dS=H^r dW-sH^(r-1)W dH+rU dV-sV dU-Cx dy` and
`(X-s)W=beta*s(s-r)H^(s-r-1)UZ`, are correct. For the restricted family
`S=-sxy+a(xy)N+Phi(N)`, `N=x^m y^n`, `m!=n`, the formulas for `XN`, `Xz`,
`R_Phi`, the finite-orbit classification, and the factorial infinite-orbit
control all pass. The fixed-point/eigenvalue non-Keller argument is valid at
its stated scope.

## Correction

The southwest control wording needed repair: with
`H=xy^2`, `U=x`, `V=y+x^2y^4`, the displayed coupled definition gives
`W_c=2y+2x^2y^4-3 beta x^2y^2`; `W_0=2x` is only an independently chosen
uncoupled comparison. The Jacobian expression
`1+4x^2y^3+2xy^4+6 beta x^3y^5` is correct.

## First invalid bridge

No argument shows that the full coupled RNS equations and reviewed filters
force the actual canonical `S` into this restricted angular family (or into
the displayed `Phi` condition). No source adapter, filtration descent, or
coefficient argument is supplied. Therefore the special theorem does not
constrain arbitrary literal RNS supports, and B0/JC2 remain open.

**Status:** independent pass with scope for the special-family theorem and
control; exact failure of the universal RNS application.

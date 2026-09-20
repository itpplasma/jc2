# B0/07 independent Luna review

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Reviewer: Luna Max
`luna_review_coprime_power_bridge`; reviewed against `origin/main` after
`3ef2fdae`.

## Accepted statement

For `P,Q in C[x,y]` with `J(P,Q)=1`, and

```text
dS = r P dQ - s Q dP - (r+s) x dy,
```

the displayed Euler identities are correct. If `S=F(P,Q)`, the pulled-back
one-form has target coefficients

```text
a=(-sT-F_Z)/(r+s),  b=(rZ-F_T)/(r+s).
```

Keller pullback preserves coefficient content, so `gcd(a,b)(P,Q)=lambda*x`.
Dividing by that target gcd gives a closed polynomial target one-form; its
polynomial primitive constructs target polynomials `U,V` satisfying all four
inverse identities. Conversely an automorphism has `S in C[P,Q]`.

Under the stated centering `P(z0)=Q(z0)=0`, the positive Euler spectrum also
proves `f in C[P,Q]` iff `f` has a finite `X`-orbit (equivalently a polynomial
annihilator): formal `P,Q` coordinates and positive weights force finite
support.

## Controls and boundary

Identity and triangular-shear controls pass, including the corrected shear
coefficient. Rational and non-Keller controls are explicitly outside scope.

## First unsupported implication

The full native/RNS support equations have not been shown to give a finite
`X`-orbit for the canonical potential `S` (or any equivalent exact seed).
Thus this is a valid inverse consumer/source adapter, not B0 closure.

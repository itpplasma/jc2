# Two-derivation source-constraint check: precise block

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. This advances the assigned
full-module / higher-Fitting discriminator by testing the direct local
consequences of the two exact-J derivations against the retained finite
invariant-germ control. It does not alter the polynomial source pair or identify
the control with an actual source chart.

## Local calculation on the hostile control

Take `T=C[[u,c]]`, the scalar `mu_2` action `(u,c) -> (-u,-c)`, and the
invariant germs

```text
F=c^4+4uc,       G=c^6+6uc^3+6u^2.
```

The ideal `(F,G)` is primary for `(u,c)`: if `c=0`, then `G=6u^2`; if
`c!=0`, `F=0` gives `u=-c^3/4`, and substitution into `G` gives
`-(1/8)c^6`, so a common zero has `u=c=0`. Thus this is a finite local germ.
Direct differentiation gives

```text
J_(u,c)(F,G) = F_u G_c - F_c G_u = -48u^2.
```

The uniquely determined inverse-Jacobian derivations are

```text
delta_F = (G_c partial_u - G_u partial_c)/(-48u^2),
delta_G = (-F_c partial_u + F_u partial_c)/(-48u^2).
```

They satisfy `delta_F(F)=delta_G(G)=1` and
`delta_F(G)=delta_G(F)=0`. They commute: on the finite separable fraction
field extension of `C(F,G)`, these are the unique extensions of the commuting
coordinate derivations. They are invariant under the scalar action because
`F,G` are invariant and their inverse basis is unique. Hence they descend as
rational derivations of `Frac(T^mu_2)`. To check the coefficient orders
explicitly, their coefficients in the ordered basis
`(partial_u,partial_c)` are

```text
delta_F: (-(c^5)/(8u^2) - 3c^2/(8u),  c^3/(8u^2) + 1/(4u)),
delta_G: ( c^3/(12u^2) + 1/(12u),    -c/(12u^2)).
```

At the generic point of `u=0`, where `c` is a unit, each leading numerator
is nonzero, so all four coefficients have order exactly `-2`. This is exactly
the order forced by the Jacobian, with no extra pole condition. The full relative
presentation still gives `Fitt_0(Omega_(T^mu_2/C[[F,G]]))T=(u^2)` as recorded
in the preceding packet.

Consequently the natural local restrictions supplied by the exact-J pair—finite
germ, exact determinant, commuting inverse derivations, group descent, and the
ramification pole order—are simultaneously compatible with the explicit
unsaturated point ideal. They do not force a stronger local Fitting or module
condition that excludes this control. This is a compatibility check only; it
does not assert that either derivation preserves an actual global normalization
`A`.

## Precise remaining block

For the unchanged global source `P,Q in C[x,y]`, the source exact-J derivations
are polynomial on `X=Spec(C[x,y])`, but no reviewed condition says they preserve
the finite normalization `A` at the actual missing primes. Commutation and
their wedge are already fixed by the source Jacobian and are reproduced by the
finite control. A useful next restriction therefore needs an additional global
input linking the actual unsaturated `A`-module at every missing point to the
same two polynomial derivations, together with a lawful local adapter to the
quotient germs. The current evidence supplies no such adapter or higher-Fitting
identity. Inferring one from height-one orders or from source-open saturation
would erase exactly the point data under test.

**Outcome: precise block for this discriminator.** No new exclusion or genuine
narrowing of the global source branch follows. The exact missing bridge is a
source-derived unsaturated relation at an actual missing point, valid for the
same complete polynomial pair and all actual boundary primes; the finite
`(2,3)` control shows the elementary two-derivation identities alone cannot
serve as that relation.

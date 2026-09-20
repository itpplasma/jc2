# Luna review: retained-companion moment control

**Frozen base:** `e7d86783` (Astra note), replayed against current main
`36cba00e`. **Verdict: PASS WITH SCOPE / REPAIR.**

## Passed replay

For

```text
q=w^4+s w,  E=s+4w^3,  t=s+q^2,
x=E^(-1),  y=-E^3 w,
```

the finite normalizer is `C[s,w]`, finite free of rank four over
`C[s,q]=C[t,q]`, and direct differentiation gives
`dP ^ dQ = dx ^ dy` on the localized source. Eliminating `E=0` and `E=1`
gives

```text
D0=27s^4+256q^3,
D1=256q^3-(1-s)(1+3s)^3.
```

Their resultant is
`-2^24(18s^2+8s+1)^3`; the two roots in `s` and three cube roots in `q`
give six distinct transverse finite intersections. `D1` has the claimed
ordinary triple point `(-1/3,0)` with one retained and three deleted sheets;
`D0` has the unibranch cusp `(0,0)` with an entirely deleted fibre.

For `g=q w^3/E^3=x^14 y^4+3x^24 y^7`, the generic `E=0` valuation is
`-3=1-2e` for `e=2`, while the `E=1` component is regular. The residue
calculation reduces to

```text
Lambda(g)=125 t/(6912 t^5+3125),
Res_{t=T(a)} Lambda(g) dt = -a/120 = -a^6/20 != 0,
```

when `a^5=1/6`. Thus the displayed nonzero moment and the retained-companion
geometry are consistent. The infinity valuation bounds remain conditional on
the exact bounded-module definition and must not be promoted from plausibility.

## Scope and first gap

The control has nonconstant units and principal deleted divisors; it is a
localized Jacobian-one source, not `C[x,y]` and not a JC2 counterexample. It
falsifies only the weakened implication

```text
retained companions at every finite multibranch value => Lambda(g)=0.
```

The proposed class/norm mechanism does not establish

```text
unit-free polynomial source => every bounded aggregate residue vector lies
in the logarithmic residue span L_log.
```

Divisor orders and logarithmic norm identities do not generate arbitrary
additive principal-part coefficients. No JC2 conclusion follows.

## Finite follow-up

Replay the two infinity Puiseux branches and compare `ord_infty(g dq)` with
the exact bounded-module thresholds. Until that check is done, retain the
finite replay as scoped control evidence only.

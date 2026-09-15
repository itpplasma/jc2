# R9-03 adversarial audit: the actual opposite-end transition is not slope reciprocity

Status: exact coordinate calculation on the worker branch. This note is included because endpoint reversal is an explicit adversarial gate of the mission.

## 1. Exact transition

Start from the literal U1 spectral chart

```
x=u t^rho,
y=t^(-h),
J_(u,t)(F,G)=-h*kappa t^p,
p=rho-h-1>=0.
```

The actual coordinate change interchanging `t=0` and `t=infinity` is simply

```
s=t^(-1),
t=s^(-1),
u=u.                                           (1)
```

For the same whole functions

```
F^op(u,s)=F(u,s^(-1)),
G^op(u,s)=G(u,s^(-1)),
```

the chain rule gives

```
dt/ds=-s^(-2),
J_(u,s)(F^op,G^op)
 = (-s^(-2)) J_(u,t)(F,G)|_(t=s^-1)
 = h*kappa s^(-p-2).                           (2)
```

Thus the opposite source exponent is `-p-2`, not a nonnegative H9 spectral source order.

## 2. Exact inverse polynomial marking

An original polynomial monomial

```
x^i y^q = u^i t^(rho*i-h*q)
```

becomes

```
u^i s^k,
k=h*q-rho*i.                                   (3)
```

The inverse mark is

```
q=(k+rho*i)/h in Z_{>=0},                      (4)
```

plus the original rectangle and face inequalities. Therefore polynomial descent at the opposite end is again stronger than Laurent regularity or deck invariance.

If `ell=ord_t F`, then the corresponding largest `s` exponent is `-ell` with coefficient `A_-=[t^ell]F`. In the U1 stratum `ell<0` this gives a positive upper `s` row of degree `-ell`; for `ell=0` it is degree zero; for `ell>0` it is still negative. Hence the opposite endpoint is genuinely rank/type dependent, exactly as U1 records.

## 3. No reciprocal-slope law

A local monomial `delta^r t^j` becomes `delta^r s^(-j)`. The original edge weight

```
-a*r+b*j
```

becomes

```
-a*r-b*k,  k=-j.                                  (5)
```

The `s` coefficient has sign `-b`. It is not a positive normal `(-a,b_op)` with `b_op/a=1/(b/a)`, or with any positive `b_op`, unless one changes the valuation itself. Multiplying the whole weight by `-1` also reverses the sign of the `delta` weight and selects a different face.

Therefore endpoint reversal does **not** send the H9 first-edge slope to its reciprocal. Any argument that does so loses the actual face order.

## 4. Deck/source character

In `(u,t)`, a deck element `zeta^h=1` acts as

```
(u,t)->(zeta^(-rho)u,zeta t).
```

Under (1),

```
(u,s)->(zeta^(-rho)u,zeta^(-1)s).                (6)
```

Equation (2) transforms with its corresponding character; no subgroup quotient has been taken. The boundary theorem never averages this source and therefore cannot annihilate its character.

## 5. Consequence for R9-03

The opposite-end transition is exact but does not land in the positive-source-order H9 state class without an additional, independently justified normalization. It is therefore **not** used to rescue `Z<=0` or `theta<=1`.

Instead:

- `Z<=0` is handled by selecting a positive-defect nonzero root of the same top polynomial;
- `theta<=1` is handled at the original endpoint by the all-normal source equation;
- U1's opposite-end data remain attached equations transported through the exact composite pullback.

This avoids both forbidden inferences: no reciprocal slope and no local negative exponent promoted to a global pole.

## Persistence decision

**FOLLOW THROUGH.** The endpoint gate passes: the successful proof route does not rely on a false reversal. Continue the adversarial audit of the well-founded invariant and terminal contact interface.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb

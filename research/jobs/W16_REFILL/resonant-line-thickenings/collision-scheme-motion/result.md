# Motion of the saturated off-diagonal collision scheme

**Disposition:** exact local motion law, with its singular and ramified boundary stated. It yields no uniform exclusion of the resonant branch: the law is singular precisely where the endpoint tangent directions become dependent, a case allowed by `J=kappa`.

## Scheme and differential law

Keep the same source pair and actual affine coordinate `s` as in the resonant-line packet. Set

```text
delta=t1-t2,
F=(P(s,t1)-P(s,t2))/delta,
G=(Q(s,t1)-Q(s,t2))/delta.
```

The off-diagonal collision scheme is

```text
C=Spec C[s,t1,t2]/J,
J=((P(s,t1)-P(s,t2), Q(s,t1)-Q(s,t2)):delta^infinity)
  =((F,G):delta^infinity).
```

This saturation matters: it takes the closure of the collision locus from `delta!=0` and removes any components supported on the diagonal. On that open set the equations are exactly `F=G=0`; no diagonal point is counted as a collision. Saturation can retain nonreduced structure on the closure, so it is not replaced here by a set of distinct pairs.

On the off-diagonal open set, the scheme-theoretic differential equations for a moving collision `(s,t1(s),t2(s))` are

```text
F_s ds + F_1 dt1 + F_2 dt2 = 0,
G_s ds + G_1 dt1 + G_2 dt2 = 0,
M (dt1,dt2)^T = -(F_s,G_s)^T ds,
M = [[F_1,F_2],[G_1,G_2]].                         (1)
```

These are identities in the conormal/Kähler differential module of the collision scheme, not an assumption that the scheme is smooth or that its points form separate branches. Write `D=det M`. At a collision (`F=G=0`), with `V_i=(P_t(s,t_i),Q_t(s,t_i))`, direct differentiation of divided differences gives

```text
M = (1/delta) [[P_t(t1),-P_t(t2)],[Q_t(t1),-Q_t(t2)]],
D = -det(V1,V2)/delta^2.                           (2)
```

Thus, only where `D` is a unit on a local branch, (1) gives the unique ordinary motion:

```text
dt1/ds=(-F_s*G_2+F_2*G_s)/D,
dt2/ds=(-F_1*G_s+G_1*F_s)/D.                        (3)
```

The same law in endpoint vectors makes the role of the exact same-pair Jacobian transparent. Let `U_i=(P_s(s,t_i),Q_s(s,t_i))`; then differentiating the original equal-value equations gives

```text
V1*t1' - V2*t2' = U2-U1,
det(U_i,V_i)=kappa.
```

If `d=det(V1,V2) != 0`, taking determinants with `V2` and `V1` yields

```text
t1'=(kappa+det(V2,U1))/d,
t2'=-(kappa+det(V1,U2))/d.                           (4)
```

Equations (2)–(4) agree. The constant Jacobian makes each individual endpoint pair `(U_i,V_i)` transverse, but imposes no nonvanishing condition on `det(V1,V2)`. Hence it does not remove the denominator or settle collisions where `D=0`.

## Ramification and singular collisions

At a smooth point of a one-dimensional component of `C` off the diagonal, the projection `pi:C->A^1_s` is ramified exactly when `D=0`: its tangent has `ds=0` precisely when `M` has a nonzero kernel. If `D!=0`, (3) is the unique tangent lift and `pi` is unramified there. At `D=0`, the correct retained equation is still (1); it may impose a compatibility condition on `F_s,G_s`, have a vertical tangent, or be part of a singular/nonreduced point. One cannot divide by `D` to infer a motion or discard that point. Intrinsically, singular points are detected by rank drop of the full `2 x 3` Jacobian of `(F,G)` (on the off-diagonal open); there the tangent equations alone need not capture higher scheme structure. Saturation preserves that structure on the closure.

Therefore this computation gives an exact branch-motion equation and an exact ramification discriminator, but no branch-independent scalar ODE and no contradiction. The next discriminator is to analyze the saturated locus `J` on `D=0`, separating its smooth vertical/ramified branches from its singular or nonreduced locus, using the higher same-pair `R/J/H` coefficients there. The reviewed `d=6,h=2,k=3` prefixes show that the first off-line coefficients pass, so this requires later rows or a uniform constraint on the `D=0` stratum.

## Scope

Everything is for the actual line family in the unchanged source coordinates and the same pair `P,Q`. No injectivity of the restricted curve is assumed; distinct parameters remain represented by `delta!=0`, with diagonal saturation explicit. This does not prove a full resonant solution or a resonant-branch no-go.

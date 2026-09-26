# The (D=0) collision stratum is ramified or singular

**Disposition: exact scoped narrowing; no resonant-branch exclusion.** On the saturated off-diagonal collision scheme, a smooth point of a one-dimensional component lying on (D=0) is necessarily ramified over the actual line parameter (s). The only alternative allowed by the undivided conormal equations is a singular point (which may carry nonreduced structure). The corrected displayed finite collision prefix lies on (D\ne0), but its prescribed lower jets have no order-six repair satisfying the next Jacobian and power-support rows.

## Rank argument on the saturated scheme

Keep (\delta=t_1-t_2\ne0), (F=(P(s,t_1)-P(s,t_2))/\delta), and (G=(Q(s,t_1)-Q(s,t_2))/\delta). The scheme is defined by the diagonal saturation of the original two equal-value equations. On this open set its equations are (F=G=0), with conormal matrix

```text
M = [[F_1,F_2],[G_1,G_2]],
D = det(M) = -det(V_1,V_2)/delta^2,
V_i=(P_t(s,t_i),Q_t(s,t_i)),
U_i=(P_s(s,t_i),Q_s(s,t_i)).
```

The undivided differential system is (M(dt_1,dt_2)^T=-(F_s,G_s)^Tds). It remains necessary at singular and nonreduced points; saturation does not permit deleting them. Since (J(P,Q)=\kappa\ne0), each (V_i\ne0). Thus at (D=0), (M) has rank exactly one, not zero.

At a smooth point of a one-dimensional component cut out by (F,G), the full (2\times3) Jacobian ([F_s\;M]) has rank two. Since (M) has rank one, this rank condition forces ((F_s,G_s)^T\notin\operatorname{im}(M)). The differential equations then have no tangent solution with (ds\ne0); the tangent line is vertical and (\pi:(s,t_1,t_2)\mapsto s) is ramified. If instead the left-kernel compatibility holds, then ((F_s,G_s)^T\in\operatorname{im}(M)), the full Jacobian has rank one, and the point is singular for this expected one-dimensional complete intersection. This distinction is stronger than merely saying that compatibility is necessary at (D=0).

Equivalently, write (V_2=\rho V_1) with (\rho\ne0). Differentiating the original same-pair collision equations gives

```text
V_1 t_1' - V_2 t_2' = U_2-U_1,
det(U_i,V_i)=kappa.
```

For a hypothetical (s)-parametrized lift, the left side lies in (\mathbb C V_1), so compatibility requires (\det(U_2-U_1,V_1)=0). But the endpoint Jacobian equations give

```text
det(U_2-U_1,V_1) = kappa*(1/rho - 1).
```

Hence an (s)-parametrized lift on (D=0) requires (\rho=1). This does not produce a smooth unramified point: there the full conormal Jacobian has rank one, so the point is singular. For (\rho\ne1), the compatibility fails and any smooth one-dimensional branch is vertical/ramified. The statement is local on the off-diagonal scheme; it says nothing that removes singular or nonreduced points from the saturated closure.

## Check against the corrected finite prefix

In `../collision-full-support-control/result.md`, the displayed line pair collides at (t_1=1,t_2=-1) for (s=0). Its endpoint derivatives are

```text
V_1=(6,83/8),  V_2=(-2,-37/8),
U_1=(-14564/2641,-102495/10564),
U_2=(-860/2641,-2673/10564).
```

Direct exact arithmetic gives (\det(V_1,V_2)=-7), hence (D=7/4\ne0) (as (\delta=2)). Also (\det(U_i,V_i)=1). Thus this particular finite collision is a smooth, unramified collision for any full pair extending these first (s)-jets; its local motion is governed by the invertible-(M) formula. It is not evidence for a full source pair: the control satisfies the power-support rows through (s^5), Jacobian rows through (s^4), and literal membership, but the exact order-six repair problem has coefficient/augmented ranks (27/28) for 30 correction variables, so no repair with the fixed lower jets can meet the next Jacobian row and all forbidden (s^6t^j) power coefficients (9\le j\le23). This excludes only that fixed prefix.

## Boundary

The result preserves the diagonal saturation, nonreduced/singular collisions, and ramification. It identifies the geometry on (D=0) but does not show that the full same-pair power, Jacobian, or literal-membership arrays avoid that locus, nor does it classify the singular saturated scheme. The next falsifier is a full-array elimination on the (D=0) stratum, retaining its singular and nonreduced components; for the known (t=\pm1) prefix, the next row is already incompatible with every degree-compatible order-six repair.

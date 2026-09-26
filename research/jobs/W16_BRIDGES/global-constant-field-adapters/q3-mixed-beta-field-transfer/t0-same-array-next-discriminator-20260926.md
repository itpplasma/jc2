# t=0 same-array discriminator: scoped block

26 September 2026. Capsule: `W16_BRIDGES/global-constant-field-adapters/q3-mixed-beta-field-transfer`.
Frozen base: `cad573c12911ab688aa21afc9cea734e9539237a`.

## Scope and finding

Retain the actual q=3 chart

```text
x=u^(-3), y=u^4*c-a*u^2-b*u, beta(w)=a*w^2+b*w^3,
```
with actual beta support intact: `b!=0` includes `a=0` and `a!=0`, while `b=0,a!=0` is the pure quadratic stratum. Keep one unchanged source pair `P,Q` and `J_(x,y)(P,Q)=kappa!=0`. The requested next coefficient relation cannot be derived or tested from the available capsule evidence: neither `P,Q`'s coefficient arrays nor an ordered list of their lower membership/Jacobian coefficient equations and terminal endpoints is specified. The review explicitly leaves those exact same-array systems open. No substitute pair or chart is introduced here.

The first missing membership equation is nevertheless identifiable exactly. Put `Y0(u)=-a*u^2-b*u`. For every `r>=0`, the chart pullback has

```text
[c^r] P(x,y) = u^(4r)/r! * (partial_y^r P)(u^(-3),Y0(u)),
[c^r] Q(x,y) = u^(4r)/r! * (partial_y^r Q)(u^(-3),Y0(u)).
```

Membership in `C[u,c]` requires the Laurent coefficients of every negative power to vanish. Thus the first (least negative) still-unprovided row is, for every `r`,

```text
[u^(-1)c^r] P(u^(-3),u^4*c-a*u^2-b*u)=0,
[u^(-1)c^r] Q(u^(-3),u^4*c-a*u^2-b*u)=0.
```
The capsule does not give the `P,Q` coefficients needed to expand these equations, say which lower rows were already imposed, or supply the paired Jacobian row/endpoints. Consequently there is no well-defined “next” later row after lower equations to eliminate, and no evidence here forcing a stable curve field, excluding nonzero constant Jacobian, or realizing one.

## Disposition

Scoped block: provide the exact same-source coefficient arrays and the ordered lower membership/Jacobian rows with both endpoints (or their frozen source location). Then the next discriminator can be computed while retaining `{2,3}` support and the same `P,Q`. This does not revisit `t!=0`, import q=1 rows, use nonconstant-J controls as counterexamples, select a source chart, or assert a source-global result.

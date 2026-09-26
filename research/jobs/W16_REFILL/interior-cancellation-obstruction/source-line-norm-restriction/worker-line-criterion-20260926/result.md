# Actual-line criterion and current obstruction

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: scoped narrowing;
no source exclusion and no parent promotion.

## Fixed source scope

Keep one hypothetical polynomial Keller pair over `C`, its actual rings
`R=C[P,Q] subset A subset S=C[x,y]`, the actual finite normalizer, and the
complete actual missing boundary. Let `H=(s=0)` be an actual affine source
line, with restrictions `p=P|H`, `q=Q|H`, and equation `f(U,V)=0` for its
image. Immersion gives `gcd(p',q')=1`. For the unique conductor polynomial
`c(t)` of `C[p,q] subset C[t]` extended to `C[t]`, transverse differentiation
with the same Jacobian `kappa != 0` gives

```text
f(P(s,t),Q(s,t)) = s E(s,t),       E(0,t)=kappa c(t).
```

This is an exact same-source identity. Since `C` is algebraically closed,
`E(0,t)` has no affine zero exactly when `c` is a nonzero constant. In that
case the finite birational normalization `H -> f=0` is an isomorphism: the
image curve is smooth and the actual source-line map is injective. The
reviewed one-line injectivity consumer would then apply to the unchanged
Keller pair. This is a valid conditional closure criterion, not an argument
that any actual line meets it.

## Why the present complete data stop short

The complete plane-curve conductor formula is

```text
 deg(c) + c_infinity = (d-1)(d-2),
 d=max(deg p,deg q).
```

It retains the conductor at the unique normalization point over infinity.
The actual residual normalizer algebra also retains all components, genera,
finite order indices `eta_z`, and infinity points; its discriminant degree is
`n + b_infinity + 2 sum(g_j) - 2r + 2 sum(eta_z)`. These identities do not
bound `deg(c)` or force it to vanish. In particular, omitting `c_infinity`,
any residual component, or `eta_z` would not prove the criterion.

The explicit nodal control has `p=t^2`, `q=t^3-t`, `c=1-t^2`, and a formal
transverse extension with exact Jacobian one. Its required equation
`h+(3/4)h^2=s` has no nonconstant polynomial solution: if `deg h=m>0`, the
left side has degree `2m`, so it cannot equal degree one. This rejects the
control as a polynomial Keller source and shows that exact transverse rows
alone do not imply the criterion. It does not rule out other polynomial
terminations under the full source hypotheses.

## Exact next discriminator

For one actual affine source line, prove `E(0,t)` is a nonzero constant (equiv.
`c` is a unit), including polynomial termination in `s`; or derive a bound on
the *complete* infinity/genus/pole data of the actual residual algebra that
contradicts its exact degree identity while retaining every `eta_z`. Any
termination argument must reject the nodal formal control above. Generic
avoidance of denominator zeros, a finite transverse prefix, or scalar norm
balance does not establish either discriminator. No source-to-cover transfer
is used.

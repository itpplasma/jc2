# Newton--Magnus bifiltration for tied digit/carry faces

12 September 2026. AUTHOR-PROOF / exact universal expansion. Original
unrestricted plane JC2 remains OPEN.

## Frontier packet

The source-width attack is decisive only on isolated faces. To retain linked
digit and moving-D paths without saturating a zero or discriminant component,
organize the complete common-Magnus series by the number of digit insertions
before taking its simultaneous Newton initial form.

## Exact expansion

Write

```text
A=D^p+sum_h C_h D^h,
delta_h=p-h,
E=sum_h C_h D^(-delta_h),
Theta_m(X)=sum_r a_r*binom(r/p,m)*X^r.
```

Then, for every finite Magnus support and as a formal complete D-adic series,

```text
S=sum_r a_r A^(r/p)=sum_(m>=0) Theta_m(D)*E^m.
```

The coefficient of a digit multi-index `nu` with `|nu|=m` is exactly

```text
a_r*binom(r/p,m)*multinomial(m;nu)
  *prod_h C_h^(nu_h)
  *D^(r-sum_h delta_h*nu_h).
```

All tied digit multiplicities and carry paths are retained before taking a
face. The Magnus coefficient functions satisfy the factorial-moment identity

```text
D*partial_D Theta_m
  =p*(m*Theta_m+(m+1)*Theta_(m+1)).
```

The same identity holds after the source-root hatted substitution
`x=z^beta`, `w=z^(beta-alpha)t`, because the substitution changes the
coefficient ring and Newton weights but not the binomial moment relation.

## Conditional filter and exact boundary

Take a simultaneous Newton initial form of the hatted `D` and `E`. On a face
with a unique extremal D-degree, the top effective Magnus mode contributes

```text
a_q*binom(q/p,m)*in(E)^m,
```

and cannot cancel when the displayed binomial factor is nonzero. This is a
family-level elimination criterion beyond fibre isolation. It is conditional:
on a tied face the different `m` and carry paths lie in the same graded piece
and the moment recurrence does not annihilate their kernel. The exact
two-path and coupled two-digit controls in the adjacent frontier notes show
that this tied-face kernel is nonempty.

## Boundary

The bifiltration is a faithful organization of the full common-Magnus object,
not a producer theorem. The first unsupported bridge remains

```text
full linked pre-scalar ideal + both endpoints + plane descent
  => no nonzero top-mode element in the tied-face moment kernel.
```

Zero coefficients, singular/discriminant strata, later tails, and independent
digit paths are not removed. No original-plane membership or JC2 resolution
follows.

Replay: `check_g0_newton_magnus_bifiltration.py`.

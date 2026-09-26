# Singleton norm-divisor audit

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: scoped block with
an exact narrowing. This is fresh Luna analysis, not a proof of singleton
exclusion.

## Actual-profile reconstruction

The available packet does not contain a surviving *actual polynomial Keller
source* with exactly one missing prime from which to compute numerical
`d,q,f,deg(Gamma),mu` in the common generic source frame. The concrete
singleton normalization `pi_d(a,t)=(a,t^d+a*t)` is only etale on
`U=Y_d\M`, not the polynomial plane source; the cubic family in the pivot is
also not a constant-J polynomial Keller source (`J=s`). Conditional chart
coefficient profiles do not provide complete actual source polynomials and
their exact Jacobian. Substituting either cover or a chart prefix would violate
the source-transfer constraint. Therefore no admissible numerical instance
can be reconstructed from these inputs.

## Exact remaining term

For an actual source in the author-level norm packet, the complete projective
divisor identity is

```text
d = q*f*deg(Gamma) + sum_j F_j*m_j,   sum_j E_j*F_j=mu,
 m_j >= E_j+1.
```

The proposed upper bound `d <= q*f*deg(Gamma)+mu` is exactly the new assertion
`sum_j F_j*m_j <= mu`. The reviewed infinity calculation instead gives
`sum_j F_j*m_j >= mu+sum_j F_j`, so a same-source proof of that upper bound
would contradict the target-infinity calculation. The unprovided relation is
between the degree `d` of the unchanged map on a generic retained source line
and the degree of the image of the actual missing divisor `Gamma`; equivalently
one needs a source-global constraint on this complete infinity contribution.
No affine divisor, normal-index count, or formal compatible ledger supplies it.

## Controls

- `P=X,Q=Y+X^2`, `x=X+Y`: polynomial automorphism, `r=0`, `d=2`, `mu=1`;
  `Norm(x)=P+Q-P^2`, with infinity data `(E,F,m)=(1,1,2)`. Thus the proposed
  upper bound needs the `r>0` premise.
- Identity map: `d=mu=E=F=m=1`; the added `+F` bound fails at this endpoint,
  as expected because the infinity argument assumes `d>1`.
- `P=X^2,Q=Y^2`, `x=X+Y`: `J=4XY`, `mu=4`, and `Norm(x)=(P-Q)^2`;
  the infinity pole order is `m=1`. This is outside the Keller hypothesis and
  shows why constant nonzero `J` is essential to the differential estimate.

These are exact algebraic controls, not examples of singleton Keller sources.

## Discriminator

The next falsifier is a complete actual-source singleton instance: unchanged
polynomial `P,Q`, exact nonzero constant `J`, all literal chart memberships and
endpoints, and complete affine and target-infinity divisor data in one lawful
generic frame. Compute `d-q*f*deg(Gamma)-mu` there. A chart-only or finite-cover
stand-in cannot settle this source term.

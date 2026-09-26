# Independent audit: quintic-root Euler-field exclusion

**Disposition: PASS WITH SCOPE.** This is an independent mathematical audit
by the GPT-6 session (not a Luna model), so it does **not** satisfy the
capsule's required fresh independent Luna review and cannot serve as that
promotion gate.

## Frozen subject and verification

Audited the candidate at
`research/jobs/W16/delta-one-survivor-lifts/quintic-root/astra-xhigh-20260926T013522Z/result.md`,
SHA-256 `a9895fe3fdaf4e8692174b7936958248fa5e4f5d8ece2c61f3fccf333a9a61d3`,
with frozen patch SHA-256
`71f2e225e09fb7f51dfc091ef63361ab13b06c4bf1b6d6045a4792c8348d6c98`.
The source freeze is `astra-xhigh-20260926T013522Z/freeze.json`, based on
`8d79d4c75b1371c08145689836c485408e20c8ab`.

I independently reconstructed the two chart-membership deductions. In
`T=C[u,c]`, with `t=cu^3-u^2`, polynomiality of `u^3U` leaves the term
`u^3b(1/u)`, forcing `deg b<=3`. Also `partial_s(I) subset I` on the four
listed generators, hence `Z in I`; its `c^0` coefficient is polynomial only
if `e(1/u)` is polynomial after the already bounded terms are removed, so
`e` is constant. The equilibrium relation is `DP·DV=diag(h,k)·DP`; since
`det DP=kappa!=0`, this gives the claimed trace `H=h+k` and determinant
`K=hk`.

For `b0=0`, the actual source line `s=a` is invariant. If both restricted
polynomials are nonzero, the scalar eigenfunction equations force powers of
the shifted line coordinate with degrees `hm,km` for some integer `m>=1`;
as `h,k>=2`, their derivatives both vanish at the shift origin, contrary to
the exact Jacobian. If exactly one restriction vanishes, the Jacobian reduces
to a product of two one-variable polynomials equal to a nonzero constant;
the other restriction is affine and the map is injective on that line. The
cited injectivity theorem then implies an automorphism, contradicting
`s in C[P,Q] subset C[u,c]`.

The transverse argument also checks: roots of `R` are nonzero, correspond to
affine equilibria, and satisfy `-R'(rho)/rho=K`. Nondegeneracy makes them
simple. Degree at least three is impossible by the root count for
`R'+Kx`; the displayed coefficient eliminations for degrees zero, one, and
two contradict `K>0` (for degree two, using `4K<=H^2`).

Command run:

```text
python3 research/jobs/W16/delta-one-survivor-lifts/quintic-root/astra-xhigh-20260926T013522Z/verify_euler.py
```

Outcome: all exact coefficient, raw determinant, pullback/divergence,
hostile E-row, and zero-J control oracles passed. These are algebraic checks;
they do not independently establish source existence or replace the proof
review requirement.

## Exact scope and limitations

The audited implication is uniform for even `d>=6`, coprime `h,k>=2`, and the
exact quintic leading profile in the frozen common field, assuming the full
power identity, unchanged polynomial pair, exact nonzero constant Jacobian,
and both literal memberships/endpoints stated in the candidate. The argument
uses the full shifted power tail to derive the Wronskian and then uses both
membership bounds.

It proves no chart admission, no transfer to another ODE profile or to `q>1`,
no universal literal-target-ring integrality, and no JC2 conclusion. Any
other-profile transfer must rederive its Wronskian leading term and endpoint
membership bounds; an unbounded remainder or absent nonzero leading
coefficient would stop the Euler argument. No files outside this review
directory were changed.

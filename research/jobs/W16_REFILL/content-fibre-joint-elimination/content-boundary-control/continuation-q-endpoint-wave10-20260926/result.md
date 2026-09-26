# Q-content endpoint exclusion for the fixed delta-one profile

## E1 excludes the Q-content endpoint at s=1 throughout this R2 family

There is a family-wide endpoint obstruction already before E2. In the fixed
profile, the reviewed first-Jacobian/ODE reduction applies to every first layer
satisfying E1:

```text
Z=G_1/G_0-A_1/A_0,       2r Z'+r'Z+kappa/c_0=0,
G_0=c_0 r^2,              r=s^3(s-1).
```

For rational `Z`, the unique solution is `Z=-kappa/(c_0 s^2)`. Indeed this
is a solution by substitution, and the difference of any two rational
solutions satisfies `2rY'+r'Y=0`, hence `Y=C/sqrt(r)`, which is not rational
unless `C=0`. Writing `f=A_1`, this fixes

```text
G_1=c_0 f-kappa*r^2/s^2.
```

Every polynomial R2 lift has `s^2(s-1)|f`, as established above. Therefore
`f(1)=0`, and `r(1)=0`, so the E1 identity gives `G_1(1)=0`. A Q-content
endpoint at `s=1` instead requires the coefficient of `t^3` in `Q` to be
nonzero; in this array notation that is `G_1(1)=-c_1^3` with `c_1!=0`.
This contradiction excludes every same-array extension with Q-content at
`s=1` in this fixed profile, irrespective of E2, later rows, and membership.
It includes the two-endpoint case from the preceding prefix, so that prefix
cannot extend to the requested nonzero-content array.

This does not exclude P-content at either root, since its first required
nonzero fibre coefficient is `G_2(a)`, and does not settle `Pi=1`. The broader
test combining E1, E2, later rows, and all literal H rows remains open on the
P-content strata and on the endpoint-free boundary.

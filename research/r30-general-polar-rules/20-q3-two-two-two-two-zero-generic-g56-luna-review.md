# R30 note 20 — Luna review of the generic two-zero g5/g6 checkpoint

19 September 2026. **INDEPENDENT-PASS, EXACTLY GENERIC-CHART-SCOPED.** The
candidate is frozen at
`ad78d29d469d81a4580d9220b0551dbcd3dc4371`, based on
`a9cde1d06593b75786b1e3a0083b12b1d0d995d9`.

Reviewed-file SHA-256 digests:

```text
19-q3-two-two-two-two-zero-generic-g56.md
424e85ec6ed368478e6026663c64aa4e6bff96772a70fca6b0ec3ce3ab1e1072

check_q3_two-two-two_two_zero_g56_generic.py
b3e81b5f7199919cd3af8081414bc5fb83dc0b3c614056a2393b9c3a61457d92
```

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_g56_generic.py

PASS R30 q3 [2,2,2] generic two-zero g5/g6 QQ saturation
normalized variables: h=1, q=k/h, p=a/h, T=b^2/h^7
residual fingerprints (g5_a,g6_a,g5_c,g6_c): ((20, 63, 2), (30, 180, 3), (20, 66, 2), (30, 179, 3))
legal divisor: T*k*(k-1)*(2*k-1)*L, L=4*a*(a+1)*k^3*(1-k)^3+T*(1-2*k)
msolve QQbar result: [-1]
```

The directly cited note17 bridge checker also replayed PASS.

## Audit and verdict

**PASS at the stated generic scope; no repair required.** The fractional
normalization
`u=h*u_tilde`, `a=h*a_tilde`, `k=h*k_tilde`,
`b=h^(7/2)*b_tilde`, `s=h^(1/2)*s_tilde` scales every packet band to the
same `h^6` weight. Contacts are unchanged because `h!=0`, and the equations
depend on `p=a/h`, `q=k/h`, and `T=b^2/h^7`; the square-root choice is absent
from the resulting rational equations. The generic legal divisor is exactly
`T*k*(k-1)*(2*k-1)*L`, with
`L=4*a*(a+1)*k^3*(1-k)^3+T*(1-2*k)`. No `a`, `a+1`, leading coefficient,
or `lambda` is divided out.

The Sage worker reconstructs the literal packet after setting `h=1`, solves
the two `J2=J3=0` pivots position-honestly, and generates the full critical
graphs through the orders needed for `g5,g6`. The denominator audit leaves
only `k`, `k-1`, and `2*k-1`; the packet leakage numerator is `-L`. The
residual fingerprints match the note. Passing to `T=b^2` is faithful over
the complex/algebraic closure: every nonzero `T` has a nonzero square root
`b`, while `T!=0` is explicitly saturated.

The exact ideal is the four primitive residual numerators plus `z*D-1` in
`Q[z,T,a,k]`. `msolve` is run in characteristic zero and returns `[-1]`,
meaning no solution over an algebraic closure. Thus no legal generic point
has both `g5=g6=0` at both simple zeros. Combined with note17’s exact
`I_a+I_(a+h)=23` and `I_a,I_(a+h)>=6`, this rules out both `g6` coefficients
vanishing and forces, up to exchange, the sole remaining allocation
`(I_a,I_(a+h))=(6,17)`.

The shared-fiber contradiction is sound. Choosing `K_high` from the order-17
branch gives local delta `8`. If the order-6 branch has the same `s^4`
coefficient, it gives delta `3`, already exceeding note17’s away-corner
capacity `10`; otherwise it gives the exact order-four Morse singularity and
delta `2`. The third root is smooth on this fiber. The packet fiber has
bidegree `(4,6)`, arithmetic genus `15`, corner delta `6`, and at most two
global components. If irreducible, total delta is at least `6+8+2=16>15`,
so it has exactly two components and no further delta or intercomponent
intersection. Since the corner is the `K_high!=0` two-branch case, each
component has x-degree `2`; with u-degrees `e1,e2` summing to `6`, their
intersection number is `2e1+2e2=12`. The corner accounts for `6`, the
order-six point at most `2`, and no other point can account for the remaining
six, contradiction.

The argument is conditional on the literal packet, submersion, and fixed
24-unit budget. It covers only `h*k*(h-k)*(h-2*k)!=0`; midpoint `h=2*k`,
collisions, `b=0`, `lambda=0`, other zero patterns, and later/unresolved
strata remain open. No full `[2,2,2]` or JC2 promotion is made, and no
authoritative dashboard/graph files were edited.

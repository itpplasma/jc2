# Worker 2 continuation: endpoint first-jet coupling

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: exact narrowing for the residual
`b_5=0, b_3!=0` ring; no full-source exclusion. The mixed `b_3,b_5!=0`
branch remains open.

## Scope and freeze

Base commit: `8f80d6be36f361b5f86190bea776a5c936a6eca6`.
This is a new continuation artifact. Its exact worktree patch is frozen in
`provenance.json`; the patch digest there is computed from `git diff --binary`
against the base commit above.

I used the dispatched job and the existing exact source-ring result and review
under this capsule. In particular, the ring in the calculation below is the
literal source intersection for `t=b_5=0, b=b_3!=0`:

```text
H=x*y^3+b^3-3*a*b*y,   B=x*H,
I=C[y,H,B],             y^3*B=H*(H-p), p=b^3-3*a*b*y.
```

The source pair stays one unchanged pair `P=F(y,H,B)`, `Q=G(y,H,B)` and
`J_(x,y)(P,Q)=kappa!=0`. This calculation uses neither a q=1 recurrence nor
any source/cover identification. I do not use the old d=1 cancellation
argument.

## New same-array necessary condition

Evaluate on the actual source line `y=0`, parametrized by the still-free
source coordinate `x`. There

```text
(H,B)=(b^3,b^3*x),
(H_x,H_y,B_x,B_y)=(0,-3ab,b^3,-3ab*x).
```

For any polynomial `T(y,H,B)`, define

```text
D0 T = (T_y - 3ab*T_H - 3ab*x*T_B)|(0,b^3,b^3*x).
```

The chain rule gives `P_x=b^3 F_B` and `P_y=D0 F` on the line, and likewise
for `Q`. Thus the exact-J equation implies the polynomial identity in `x`

```text
b^3*(F_B*D0 G - D0 F*G_B) = kappa,                 (E0)
```
with all displayed derivatives evaluated at `(0,b^3,b^3*x)`. This packages
the cancellation of the `x F_B G_B` terms while retaining the same complete
`F,G` arrays; it is not an independent choice of endpoint coefficients.

Since the Jacobian is the constant `kappa` on the whole source plane, its
first derivative in the transverse source direction also vanishes on `y=0`.
For a composed source function `T(y,H(x,y),B(x,y))`, its first and second
transverse derivatives there are

```text
C0(T)=D0 T,
C1(T)= (T_yy - 6ab*T_yH + 9a^2*b^2*T_HH
        - 6ab*x*T_yB + 18a^2*b^2*x*T_HB
        + 9a^2*b^2*x^2*T_BB)|_(0,b^3,b^3*x).
```

This is the second derivative at fixed source `x`; coefficients of the
ambient Hessian are the products of `(1,-3ab,-3ab*x)` with itself. Also
write

```text
A0(T)=b^3*T_B,
A1(T)=b^3*(T_yB-3ab*T_HB-3ab*x*T_BB)-3ab*T_B,
```

again evaluated at `(0,b^3,b^3*x)`. These are respectively `T_x` and
`T_xy` at the endpoint: `B_x=b^3-3ab*y+2xy^3`, whose first y-derivative
there is `-3ab`, while `H_x=y^3` contributes no first derivative. The
first transverse derivative of the exact Jacobian therefore yields

```text
A1(F)*C0(G) + A0(F)*C1(G)
 - C1(F)*A0(G) - C0(F)*A1(G) = 0.                  (E1)
```

(E1) retains one pair of complete generator arrays. It applies to every
`a` and nonzero `b`, including `a*b!=0`, without assuming generic or missing
coefficients. It is stronger than the endpoint-only equation because it
comes from the next transverse coefficient of the same full Jacobian.

## Scope limits and next discriminator

These identities do not yet contradict one another. For example, the prior
hostile control `a=0, P=B, Q=y` satisfies (E0) with `kappa=b^3`, while its
full Jacobian is `2H-p`; the example confirms that endpoint conditions alone
do not decide the source pair. I have not shown that (E0) and (E1) together
with all membership rows have no polynomial solutions, and I have not
produced a full nonzero-constant-J pair. The `b_5=0,b_3=0` quadratic-interior
eight-generator ring is not covered by this presentation.

For the mixed `b_3,b_5!=0` branch, the available certified facts remain
that `H` has a `u^-1` pole and `K=H+3tb*y` is regular but does not contract
`H=0`. No claim about its full literal intersection follows. The next
falsifier for the `b_5=0,b_3!=0` ring is to combine (E0), (E1), and another
coefficient of the same exact source Jacobian with the complete membership
arrays. No scalar endpoint equation is sufficient.

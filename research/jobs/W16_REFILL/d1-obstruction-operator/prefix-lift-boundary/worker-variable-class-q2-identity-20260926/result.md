# Variable-class first termination identity

**Result: exact narrowing; the boundary parameter is not forced to vanish by the first complete power-recursion identity.** This isolates the first polynomiality condition uniformly over variable `P`; it does not solve its compatibility with the remaining Jacobian, literal-membership, and endpoint rows.

Fix the dispatched `(d,h,k)=(3,2,3)` carrier and write the complete degree-six array as

```text
P = sum_(i=0)^6 A_i(s) t^(6-i),
A_0=s^12, A_1=2s^6,
```

with arbitrary `A_2,...,A_6` still subject to the same literal source membership and all later source constraints. The second coefficient is `A_2=1+2s^6 V`. Its allowed boundary principal part is recorded by the `s^11` and `s^10` coefficients of `A_2`: if `gamma_2=[s^11]A_2` and `gamma_1=[s^10]A_2`, then `V_inf=u^3 V(1/u)` has principal part `(gamma_2/2)u^-2+(gamma_1/2)u^-1`. The full boundary component vanishes exactly when both coefficients vanish.

Put `z=t^-1` and

```text
p(z)=sum_(i=0)^6 (A_i/s^12) z^i,
q(z)=sum_(i=0)^9 (B_i/s^18) z^i,
B_i=[t^(9-i)]Q, and set the absent coefficients `B_10=B_11=B_12=0` for the support test.
```

For any polynomial `Q` satisfying the required full power support `deg_t(Q^2-P^3)<=5`, the exact equations are `q(z)^2=p(z)^3 mod z^13`. Since `q(0)=1`, the unique solution through this order is

```text
B_i = s^18 [z^i] p(z)^(3/2),   0<=i<=12,
```

In particular, the `t^11` power row fixes

```text
q_2 = B_7 = s^18 [z^7]
       (1 + 2s^-6 z + (A_2/s^12)z^2 + ... + (A_6/s^12)z^6)^(3/2).
```

This identity is exact and applies to variable `P`; polynomial termination already requires the displayed Laurent expression to lie in `C[s]`. The row uses `A_2,...,A_6` jointly. Hence the fixed-`P` pole in earlier controls is not a class-wide argument: the missing assertion would have to show that, under the remaining rows and membership constraints, polynomiality of this expression (and subsequent rows) forces `gamma_1=gamma_2=0`, or derive a contradiction whenever either is nonzero. No such implication is established here.

The first-face and common-root principal-part calculation alone leaves `gamma_1` and `gamma_2` free. The exact `t^11` identity records where the variable lower `P` coefficients first enter the termination test; it does not establish that they can be chosen compatibly with all equations. No claim is made that a common lift is a source pair. The corrected `d=1` cancellation is unchanged, and the separate `d=2` monomial case remains unresolved. No profile exclusion, chart-admission result, or W16 conclusion follows.

Scope: one conditional q=1 carrier and its common-root principal-part class. First missing implication: prove or refute, on the complete same-pair power/Jacobian/literal-membership/two-endpoint system, that the coefficient-extraction condition above forces `gamma_1=gamma_2=0`. No finite-prefix extrapolation or fixed-representative rerun is used.

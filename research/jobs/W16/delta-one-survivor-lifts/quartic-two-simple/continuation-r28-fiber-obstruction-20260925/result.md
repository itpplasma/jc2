# Quartic [4,1,1]: the normalized prefix cannot extend through R28

25 September 2026. **Exact pointwise no-go for the normalized sample only.**
The reviewed `d=4,h=2,k=5`, `lambda=1` prefix satisfies `R2`, `J1/J2`, and
the two displayed membership rows for `a=0,2`. Its fixed coefficients cannot
extend to the complete common-power identity: the exact R rows `R21` through
`R28` already have no solution at the fiber `x=s-a=2`. This retains both
marked positions, by taking `(a,s)=(0,2)` and `(2,4)`. It does not exclude
other choices of `A2,B2,G2`, other fibers, or the quartic profile.

## Exact fiber reduction

At `x=2`, the fixed prefix has `A0!=0`, `B0!=0`, `B0^2=A0^5`, and

```text
f=A/A0 = 1 + 2 z + (7/4) z^2 + f3 z^3 + ... + f8 z^8,
g=B/B0 = 1 + 5 z + (95/8) z^2 + g3 z^3 + ... + g20 z^20.
```

Here `z=t^(-1)`, and `f3,...,f8` are the six unknown fiber values. The full
identity is

```text
g^2 - f^5 = z^26 * (G/B0^2),
```

because `D=26`. The fixed right-side coefficients at this fiber are

```text
(G0,G1,G2)/B0^2 = c * (1, 57/16, 3679/192),
c = 1/(2^52 * 3^13).
```

For each `3<=m<=20`, row `Rm=0` uniquely determines `g_m`: its coefficient
in `[z^m]g^2` is `2`, and `[z^m]f^5` depends only on the six `f_i`. The
verifier then imposes `[z^m](g^2-f^5)=0` for `21<=m<=25` and the three fixed
coefficient equations for `m=26,27,28`. It forms these eight exact
polynomials over `Q` in `f3,...,f8` and asks Singular for a Gröbner basis.
Singular reports `reduce(1,std(I))=0`, so the ideal is the unit ideal. Thus
there is no complex solution for those fiber values, even before imposing
the Jacobian or membership rows. Any polynomial arrays extending this exact
prefix would specialize to such a solution, which is impossible.

## Scope and next gap

This contradicts extension of the *particular normalized prefix* at the
chosen fiber; it does not contradict the independently reviewed finite-prefix
calculation. It is not uniform over `s`, `a`, scales, or `d,h,k`, and it does
not eliminate a different `A2` or `G2` compatible with `R2/J2` and
membership. The next useful step is to vary those second-layer choices under
the same first layer, while keeping the endpoint coefficients and remaining
membership rows in the same array.

Fresh independent review should check the coefficient normalization and sign
in `R26`–`R28`, the exact ideal-unit computation, and the specialization
implication. No source admission or W16/JC2 conclusion is claimed.

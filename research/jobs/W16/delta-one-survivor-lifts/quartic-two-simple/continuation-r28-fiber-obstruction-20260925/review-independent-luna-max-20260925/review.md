# Independent Luna Max review: quartic R28 fiber obstruction

25 September 2026. **Disposition: PASS WITH SCOPE.** The exact pointwise obstruction is correct for the one normalized prefix frozen in the packet, at the fiber `x=2`. It excludes extension of that fixed prefix for each marked instance `a=0` and `a=2`. It does not exclude another second-layer choice, another fiber, or the quartic profile.

## Normalization and signs

The source convention is `B(z)^h-lambda*A(z)^k=z^D G(z)`, with `A=sum A_i z^i`, `B=sum B_i z^i`, and the full coefficient system uses the same sign. Here `d=4,h=2,k=5`, so `p=8`, `q=20`, and `D=d(h+k)-2=26`. At the selected fiber, `lambda=1` and `B_0^2=A_0^5`; hence, with `f=A/A_0` and `g=B/B_0`,

```text
g^2-f^5 = z^26 * (G/B_0^2).
```

For either marked instance, `(a,s)=(0,2)` or `(2,4)`, the local coordinate is `x=s-a=2`. Direct evaluation gives

```text
A_1/A_0=2,       A_2/A_0=7/4,
B_1/B_0=5,       B_2/B_0=95/8,
G_0/B_0^2 = c,
G_1/B_0^2 = c*(57/16),
G_2/B_0^2 = c*(3679/192),
 c=1/(2^52*3^13).
```

The absolute leading values are `A_0=2^16*3^4`, `B_0=2^40*3^10`, and `G_0=2^28*3^7`, so `B_0^2=A_0^5` and the displayed `c` is positive. Substituting the displayed `A_2,B_2` into the exact R2 coefficient gives zero. These values agree with the reviewed prefix and the corrected R2 formula; the formula's missing general-`lambda` factor is immaterial here because `lambda=1`.

Thus the equations imposed by the packet have the correct sign: `R_m=[z^m](g^2-f^5)=0` for `21<=m<=25`, while `R_26=c`, `R_27=c*57/16`, and `R_28=c*3679/192`. The latter signs are positive because the right side is `+z^26G/B_0^2` in the frozen identity. I independently checked the exact ratios and R2 residual with rational arithmetic.

## Fiber ideal and exact computation

The degree bounds give `deg(f)<=8` and `deg(g)<=20`. Fix arbitrary complex `f_3,...,f_8`. For each `3<=m<=20`, the coefficient of `g_m` in `[z^m]g^2` is `2`, and all other terms use earlier `g_i`; hence R_m uniquely gives

```text
g_m = ([z^m]f^5 - sum_(i=1..m-1) g_i*g_(m-i))/2.
```

There are no variable denominators or exceptional cases in this recursion. After it, R21--R28 are eight polynomials in the six ordered variables `(f3,f4,f5,f6,f7,f8)`. The verifier constructs these over `Q` and asks Singular for a standard basis in characteristic zero with `dp` order; it neither localizes nor saturates. I reran `python3 verify_r28_fiber.py` (7.3 seconds): it reports `GB_SIZE 1` and `ONE_REMAINDER 0`. Singular 4.4.1 therefore certifies that the generated ideal contains 1. Its extension to `C[f3,...,f8]` is still the unit ideal, so there is no complex fiber solution. This is an exact, reproducible CAS check; the packet does not retain a separate list of ideal-combination multipliers.

## Specialization and scope

Any polynomial arrays extending the fixed prefix for `a=0` would satisfy the common-power coefficient identity when evaluated at `s=2`; for `a=2`, evaluation at `s=4` gives the same `x=2` normalized values. Each hypothetical extension would therefore supply complex values of `f_3,...,f_8` solving the unit-ideal system, a contradiction. This specialization only tests the frozen `A_2,B_2,G_2` choice. It does not range over other choices compatible with R2/J2 and membership, other fibers, or other profile parameters. Since the power rows alone fail, omitting Jacobian and membership constraints is valid for this exclusion of the fixed prefix.

The reviewed coupled-prefix verifier passes for its stated R2/J1/J2 and two membership rows. The corrected-R2 verifier also passes its positive corrected-formula sample; its deliberate nonunit-`lambda` control gives zero residual for the corrected formula and a nonzero residual for the superseded formula. These controls support the inputs but do not broaden the R28 claim.

No source admission, full-profile exclusion, W16 conclusion, or JC2 conclusion follows. The next unresolved question remains whether a different `A_2,B_2,G_2` choice compatible with the same first layer can extend.

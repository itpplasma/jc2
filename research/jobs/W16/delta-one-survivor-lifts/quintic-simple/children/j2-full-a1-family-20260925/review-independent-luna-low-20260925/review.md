# Independent review: corrected J2 gate on the full quintic-simple A1 family

25 September 2026. **Verdict: PASS WITH SCOPE.** The full monic degree-16
`H` family has the stated corrected-J2 gate locus under the fixed top caps,
and the exhibited member supplies an exact same-prefix survivor. The result
does not couple its J2 solution to the later common-power coefficient.

## Frozen slice and family audit

I reviewed the candidate frozen at base commit
`490f88f015aad3475733061899fe82cf9deac4d6`, with worktree patch digest
`b257238179baa937c3a33dec14da389faed17ba0144b884c2c68897eb1a8ccd7`.
The 32 frozen input hashes, both artifact hashes, and the patch digest all
match. The base resolves and is an ancestor of workspace HEAD
`8a4f1b40781a0c98136112ad2c114f4fd3dad5bd`; HEAD has one later commit. The
candidate patch itself adds only the result and verifier files, so the frozen
base-plus-patch input remains identifiable.

Set `x=s-2`, `y=s-5`, and `rho=x^5 y`, with
`(d,h,k,p,q,w,D)=(4,3,2,12,8,6,18)`. Here `A0=rho^6`, `B0=rho^4`, and
`G0=rho^3`. R1 gives `B1=(2/3)rho^-2 A1`. Substitution in R2 gives

```text
A2=(3/2)rho^2 B2 + A1^2/(6 rho^6).
```

For polynomial `A2,B2`, the last term forces `rho^6 | A1^2`, equivalently
`rho^3 | A1`. The first P cap forces `deg(A1)=34` and leading coefficient
12. Thus every first row in this slice is exactly
`A1=12 rho^3 H`, with `H` monic of degree 16, and `B1=8 rho H`.

Writing `K=(3/2)B2`, the complete polynomial R2 family is
`A2=24H^2+rho^2 K`, `B2=(2/3)K`: substitution proves sufficiency, and
subtracting the particular solution leaves exactly
`delta(A2)=(3/2)rho^2 delta(B2)`. The P second-cap expression is
`s^4 A2-11s^2 A1+66A0`; its degree-36 and degree-35 coefficients vanish
exactly when `K_20=42` and `K_19=84 H_15+1260`. Lower coefficients of K
remain free. The reviewed R1/R2/P-cap implication supplies the Q second cap;
the explicit survivor also passes both Q caps directly.

## Corrected J2 gate and its full-family locus

For `Z=eta(2x+3)/(27x^4)`, `G1=6H+rho^3 Z`, and `kappa=-2 eta`, direct
substitution gives `E1=3 kappa B0^2`. The corrected J2 residual includes
`-h(h-1)kappa B0^(h-2)B1=-6 kappa B0 B1`. Put
`a1=A1/A0=12H/rho^3` and

```text
M=-1/2*a1^2 + 6*K/rho^4 + 5*a1*Z,   T=rho'/rho.
```

Using the fixed R1/J1 rows, the exact residual identity is
`F2=rho^9*(M'+T*M)`. Since `rho^9=x^45 y^9`, the corrected gate
`x^29 y^5 | F2` is equivalent to `ord_x(M)>=-15` and `ord_y(M)>=-3`.
For a local term of order `r`, the leading coefficient of `M'+T M` is
multiplied by `r+5` at x and `r+1` at y; below those bounds it cannot
cancel. Multiplication by `rho^4` converts the bounds to `rho | rho^4 M`.

The identity

```text
rho^4 M = 6K - 72*(H/rho)^2 + 5*rho^4*a1*Z
```

forces `rho | H`: if H has insufficient order at either marked root, the
square term has a pole that polynomial K and the Z term cannot cancel. Once
`H=rho J`, the Z term is divisible by rho, so the remaining condition is
`K-12J^2` divisible by rho. Hence the gate is exactly

```text
rho | H,    K=12*(H/rho)^2 + rho*L,    L in C[s].
```
This includes cancellation between the square and K terms and does not use a
genericity assumption. With monic degree-16 H, J is monic degree 10. Combining
this parameterization with the two P-cap coefficients gives
`deg(L)=14`, `L_14=30`, and `L_13=60H_15+1350`; lower L coefficients are
free. Thus the top caps do not empty the corrected gate locus.

## Exact survivor and boundary

Take `H=rho(s+1)^10`, so `H_15=-5`, and
`L=30s^14+1050s^13`. Then
`K=12(s+1)^20+rho L` has the required K top coefficients. With `eta=1`
and `kappa=-2`, exact expansion gives
`F2=x^29 y^5 Q(s)`, with `Q(2)=1636761600` and
`Q(5)=-52734375000000`; the gate orders are exactly `(29,5)`. The solution
`G2=(G0/12)M` is polynomial, has degree 14 and leading coefficient 15,
and satisfies the corrected J2 row and the G second top cap. R1, R2, and the
stated P/Q top caps also hold on these same coefficients. I independently
recomputed the normal-form identity, quotient evaluations, degree/leading
coefficient, and J2 identity by exact rational-polynomial arithmetic.
The candidate verifier also passes, including its constant-K mutation whose
gate orders are `(24,4)`.

**First bad bridge:** none within the exact full-family gate characterization
and same-prefix top-cap survivor claim.

**Conditional suffix:** a full array would still have to set this J2 solution
equal to the forced `R_(D+2)` coefficient. The candidate does not establish
that equality.

**Non-claims:** no later common-power rows, lower H rows, bottom ordinary-t
endpoints, full array, profile closure, chart admission, source transfer,
W16, or JC2 conclusion.

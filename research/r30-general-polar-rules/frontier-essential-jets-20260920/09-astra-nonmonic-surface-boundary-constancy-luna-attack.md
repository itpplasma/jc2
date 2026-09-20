# Luna attack on the boundary-constancy bridge

20 September 2026. **AUTHOR-REVIEW MEMO; no closure.** Reviewed the
nonmonic surface at `main@95607a5f`.

## Exact local reduction

For `S=C[H,K,L,U,V,W]`, `Y=Spec(S)`, and `E={H=K=0}=A1_V`, use generic
boundary coordinates `t=V`, `s=W`. The relations give

```text
H=s^2/A,  K=ts/A,  A=1+3ts-6t^2s^2+28t^3s^3+...
dx wedge dy = rho(t,s) dt wedge ds,  rho=s^3(1+O(s)).
```

Writing `P=sum p_i(t)s^i`, `Q=sum q_i(t)s^i`, the first three coefficients
of `J(P,Q)=1` vanish. They do not force `p_0,q_0` constant: in the completed
local ring, arbitrary `p_0=q_0=t` admits the formal lift

```text
P=t,  Q=t+integral_0^s rho(t,sigma) dsigma.
```

The first failed bridge is precisely proving that this formal lift lies in
the global valuation algebra `S`.

## Canonical/Picard route

If a pair in `S` has `J=1` and nonconstant boundary image, the reviewed
normalizer adapter gives a quasi-finite `Y`-map and transverse index `4`:
locally `v(F_Y)=s^4 unit`. This is compatible with `(t,s)->(t,s^4)`. Picard
data do not contradict it: residual effective divisors can have class
`-4[E]`, as already witnessed by `div(K)=E+C_K` and `div(H)=2E+C_H`.

## Controls and conclusion

The exact control `P*=xK^2,Q*=H` has nonconstant boundary image and degree six,
but `J=2yK(3K+2)`, so it is non-Keller. Localized `J=1` coordinates exist
only after removing `E`; automorphisms cannot lie wholly in `S` because their
inverse would put `x,y` in `S`.

No proof or counterexample to
`J(P,Q)=1 => P|E,Q|E are constant` was obtained. The two independent routes
therefore meet at the same exact unsupported implication: a formal `s^4`
transverse lift must not globalize inside `S`. Exceptional strata include
`V=0`, critical/singular points of the boundary image, and the
constant-boundary case.

Finite next checks: compute the exact `rho(t,s)`, test all-degree coefficient
recurrences for membership of the formal integral in `S`, and classify
residual divisors of class `-4[E]` under source-polynomial constraints.

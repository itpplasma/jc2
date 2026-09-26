# Independent review: mixed-beta simple-pole adapter and the q=3, e=2 family

26 September 2026. Frozen input reviewed at base `ed9230009c89fd517192009ba057ac9b87f4ecdd`; see `freeze.json` for its SHA-256. This review covers only Theorem A (including its all-order intersection identity) and the explicit q=3,e=2 dichotomy in sections 2–3 of the frozen input. It does not review or certify section 5's high-tail theorem or other adjacent claims.

## Verdict

**PASS WITH SCOPE.** Under the admitted chart and exact-degree hypothesis `deg(beta)=n+1=q+e+1`, Theorem A gives a polynomial change of source coordinates, an exact rational inverse, and equality of the full source intersections with the two chart polynomial rings. For the stated q=3,e=2 family, the `alpha=0` branch is excluded by a common polynomial factor in the Jacobian; the `alpha!=0` branch is carried into the same q=1,n=3,beta=s source/chart intersection. This is a conditional reduction, not a uniform ramified-prime exclusion.

## Theorem A reconstruction

Write `s=y`, `v=1/y`, `t=x-f(y)`. Since `deg(beta)=n+1`, the pullback of `y` has a simple pole with leading term `-lambda/u`, so `v` is a local parameter of order one. At fixed `v`, implicit differentiation of `y=u^n(c-beta(1/u))` gives

```text
(du/dc)|v = -u^n/y_u,
(dx/dc)|v = q*u^(e-1)/y_u.
```

Here `y_u=lambda*u^(-2)+O(u^(-1))`; hence `(dx/dc)|v=(q/lambda)u^(e+1)+O(u^(e+2))`. Reversion from `u` to `v` shows that every Laurent coefficient of `x(v,c)` through exponent `e` is constant in `c`, while the coefficient at exponent `e+1` is affine in `c` with nonzero slope `q*(-1)^(e+1)*lambda^e`. Thus the nonpositive Laurent part is an actual polynomial `f(s)` and the coefficients `a_1,...,a_e` are constants. Defining

```text
Cstar=s^(e+1)*t - sum_(j=1..e) a_j*s^(e+1-j)
```

then gives the exact identity `t=sum a_j*v^j+v^(e+1)*Cstar`; its pullback is regular and its residue is affine in `c` with nonzero slope. The inverse relation is rationally exact, so `C(s,t)=C(v,Cstar)` as subfields; the polynomial source change `s=y,t=x-f(y)` has constant nonzero Jacobian.

For any source polynomial `G`, its unique finite expression in the field `C(v,Cstar)` has the form `sum_k v^k G_k(Cstar)` with `G_k` polynomial. If `k0` is the least exponent with `G_k0 != 0`, its leading residue is `G_k0(Cstar(0,c))`, a nonzero polynomial in the transcendental `c`: a nonzero polynomial cannot vanish identically after substitution of a nonconstant affine polynomial. Therefore the chart order of `G` is exactly `k0`. It follows in both directions that

```text
C[x,y] intersect C[u,c] = C[x,y] intersect C[v,Cstar],
```

where each intersection uses its stated embedding of the same source ring. This argument controls every finite source polynomial and does not identify the ambient chart rings.

For an actual Keller pair, `beta_e=0` follows from the residue calculation: `x dy` has residue `-q beta_e du/u`; `P dQ` is regular on the chart; and `x dy-kappa^(-1)P dQ` is a closed polynomial 1-form on the source plane, hence exact. An exact Laurent differential has zero residue. Thus `a_1=q beta_e=0`, as claimed.

## q=3,e=2 dichotomy

For `beta=A w+B w^3+C w^4+T w^6`, `T!=0`, the displayed pullback is

```text
y=-T/u-C*u-B*u^2-A*u^4+c*u^5.
```

The source polynomial `H=y^3+T^3*x-3*T*C*y+3*T^2*B` has `J(y,H)=-T^3`, so `(y,H)` are polynomial coordinates. Direct expansion gives the stated `u^2` coefficient `-3T(AT+BC)=alpha/T^2` and the `u^3` coefficient `3T^2*c-3B^2*T-C^3`; the latter has nonzero slope. With `Cstar=y^3 H-alpha*y`, the negative powers cancel and the exact identity is `H=alpha*v^2+v^3*Cstar`. Its residue has nonzero affine slope in `c`, as needed for the same least-exponent intersection argument.

If `alpha=0`, the identity reduces to `H=v^3 Cstar`. In the polynomial source coordinates `(y,H)`, each monomial pulls back as `v^(3j-i) Cstar^j`; distinct `j` give distinct powers of the transcendental residue. A regular polynomial has no nonconstant term with `j=0`, so the full intersection lies in `C+H*C[x,y]`. Writing `P=p0+H U`, `Q=q0+H V` then makes `J(P,Q)` divisible by `H`, impossible for a nonzero constant Jacobian.

If `alpha!=0`, set `t_new=-H/alpha`, `c_new=-Cstar/alpha`. These are source polynomials and the exact identity becomes `t_new=v^3*c_new-v^2`, with `c_new=y^3*t_new+y`. The same all-order intersection argument applies; it is exactly the q=1,n=3,beta=s intersection in the new source frame. It does not transfer any source-degree or Euler-delay condition from the old frame. Applying a downstream selected-chart consumer therefore requires independently checking that consumer's full hypotheses in `(y,t_new)`.

## Boundary

No gap was found in the reviewed implications at their stated scope. They do not cover arbitrary ramified records. For instance, the parameter record `q=2,e=2,n=4,beta=w^6` has `beta_e=0` but `deg(beta)=n+2`, so the simple-pole hypothesis fails; it also lies outside the stated `d>=2` high-tail predicate because its relevant gcd gives `d=1`. This is only an uncovered chart record, not an asserted Keller-source realization. Higher source poles, other q/e values, and selected-frame delays outside downstream consumers remain open. No universal obstruction, W16 closure, or JC2 conclusion follows.

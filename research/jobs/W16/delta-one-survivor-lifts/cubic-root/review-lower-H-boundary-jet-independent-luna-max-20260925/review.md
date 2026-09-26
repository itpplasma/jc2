# Independent review: cubic-root lower-H boundary jet

**Disposition: PASS WITH SCOPE.** The coordinate transport, endpoint-degree
claims, boundary Jacobian coefficients, power coefficients, and both stated
`k_0` case deductions are correct for the frozen selected chart and fixed
`(d,h,k)=(6,2,3)` profile. No full-array claim follows.

## Frozen scope and reconstruction

The candidate freeze pins base `b0a75568590c51ad77e8bad553e75a6602b5c758`,
fixed `p=12,q=18,w=8,D=28`, and nonzero
`alpha,beta,c_0,kappa`, with `lambda=beta^2/alpha^3`. It keeps one unchanged
`P,Q` in the selected carrier and does not infer chart admission or source
transfer.

The map is `u=1/s`, `c=s^3*t+s`, hence `s=1/u`, `t=u^3*c-u^2`. The strict
membership result gives the exact identity
`F(1/u,u^3*c-u^2)=sum_j H^P_j(u)c^j` (and likewise for `Q`). Thus imposing
every literal `H` row is equivalent here to `F,G in C[u,c]`; it does not
replace the same pair with a freely chosen chart array.

Direct differentiation gives `det d(s,t)/d(u,c)=-u`. Therefore
`F_u*G_c-F_c*G_u=-kappa*u`, with the displayed sign. The original top
`t`-terms yield

```text
[c^12]F = alpha*u^18*(1-a*u)^18,
[c^18]G = beta*u^27*(1-a*u)^27,
[c^8]K = c_0*u^12*(1-a*u)^12.
```

All are nonzero polynomials for every marked `a`, so the exact `c`-degrees
are 12, 18, and 8. Lower `t`-degree terms cannot contribute to these top
`c`-degrees. Since `[c^8]K` vanishes to order 12 in `u` and `K` is a
polynomial in `u,c`, each `k_i=[u^i]K`, `i<=11`, has `c`-degree at most 7.

## Boundary coefficient audit

Writing `F=sum f_i*u^i` and `G=sum g_i*u^i`, the `u^0` coefficient of the
chart Jacobian is `f_1*g_0'-f_0'*g_1`; the `u^1` coefficient is
`2*f_2*g_0'+f_1*g_1'-f_1'*g_1-2*f_0'*g_2`. Equating to `-kappa*u`
gives exactly `J_u0` and `J_u1`. Multiplication in
`K=G^2-lambda*F^3` gives the stated `k_0,k_1` formulas and degree bounds.

If `gcd(f_0',g_0')=1`, `J_u0` implies `f_1=R f_0'`, `g_1=R g_0'` for a
polynomial `R`; substitution gives `k_1=R k_0'`. If `deg k_0=7`, then
`deg k_0'=6`, so `deg k_1<=7` forces `R=0` or `deg R<=1`.

For nonzero `f_0,g_0` with `k_0!=0`, `deg k_0<=7` means either
`max(3m,2n)<=7`, hence `m<=2,n<=3`, or the leading terms cancel. In the
latter case `3m=2n`, so `m=2r,n=3r`; `m<=11,n<=17` then gives `2<=r<=5`.
If exactly one of `f_0,g_0` vanishes, the same degree bound gives the
claimed degree at most 3 or 2 for the other slice.

For `k_0=0`, the nonzero case `g_0^2=lambda*f_0^3` factors in the UFD
`C[c]` as `f_0=A_* phi^2`, `g_0=B_* phi^3`, with
`B_*^2=lambda A_*^3`. For nonconstant `phi`, `J_u0` gives
`g_1=(3B_*/(2A_*))*phi*f_1`. Substitution into `J_u1` yields precisely

```text
-kappa = phi'*(6*B_*phi^2*f_2
               +(3*B_*/(2*A_*))*f_1^2 - 4*A_*phi*g_2).
```

The bracket is polynomial. Since `phi'` divides a nonzero constant over
`C`, it is a unit, so `deg phi=1`; constant `phi` gives degree-zero slices.
The separate degenerate case `f_0=g_0=0` remains open, as stated.

## Verification and limits

I reran `verify_boundary.py`; it exits 0 on exact SymPy identities, including
the chart-Jacobian sign, endpoints, `J_u0/J_u1` and `K_u0/K_u1` extractions,
the coprime-derivative transport, the exact-power factorization, and a
mutated `J_u0` control. I also replayed the frozen patch in an isolated
scratch Git repository; it reconstructs both listed files byte-for-byte.
All 13 artifact/input hashes in the current freeze match, and the pinned base
commit exists.

The verifier uses finite symbolic degree caps for its chart-jet placeholders;
that is a consistency check, not a universal degree proof. The general
coefficient formulas and deductions above follow by direct formal expansion
and polynomial divisibility. The prior R28–R31 result was read and its exact
verifier rerun successfully. No separate independent-review artifact for
that R28–R31 packet is present in the current cubic-root directory; its
result and freeze are nevertheless pinned by this candidate. The nearest
reviewed hostile control has a different fixed profile and `kappa=0`, so it
does not satisfy `J_u1` and cannot contradict this narrowing.

This review confirms only the fixed boundary slice. Balanced `k_0!=0`
degrees, low-degree and degenerate `k_0=0` slices, later `k_i`, the full
`R_0,...,R_36`, Jacobian rows, and all lower membership rows remain open.
There is no full nonzero-`kappa` array, impossibility theorem, source transfer,
or W16 conclusion.

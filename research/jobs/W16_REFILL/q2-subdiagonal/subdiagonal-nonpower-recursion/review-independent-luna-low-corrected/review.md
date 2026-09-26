# Independent Luna Low audit of corrected revision

**Verdict: PASS WITH SCOPE.** The previous defect is repaired: the individual coefficient ceiling is now `deg_X <= j` for even `j` and `deg_X <= j-1` for odd `j`. Its sharpness witnesses and the odd-parity impossibility argument are valid. I found no new gap in the requested row, normalization, pole bounds, affine correction module, or whole-weight intersection predicates.

## Freeze and provenance

Audited the current result at SHA-256 `2c9ca794276936d86610f1cef7ffd667ad1ddccc0a6d3ab02956b00185b6cc6b`, matching `freeze.json`. The freeze's seven recorded inputs all match their SHA-256 values, including both prior review files and the two source results. The base commit is `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`; observed HEAD is `a71c1c3b97618b502ab90ccf5fa34847ddbfddf3`. `proof_context.py job W16_REFILL/q2-subdiagonal/subdiagonal-nonpower-recursion` returns the named open, runnable capsule and consumer `W16_SCOPE_ASSEMBLY`. This new audit is stored separately so the earlier first-gap audit remains intact.

## Algebra and module checks

For `P=aY^p+AY^(p-1)+CY^(p-2)+...` and `Q=bY^s+BY^(s-1)+DY^(s-2)+...`, the three coefficient pairs with total Y-exponent reduction two give

`(s-2)a'D - p aD' + (s-1)A'B -(p-1)AB' + s bC' -(p-2)b'C`.

This is the coefficient at `Y^(p+s-3)` in `P_XQ_Y-P_YQ_X`; it must vanish for a constant Jacobian at this positive exponent.

Put `A=aU`, `B=bV`, `C=aW`, `D=bT`, with `a'/a=h lambda`, `b'/b=k lambda`, `p=dh`, `s=dk`. Dividing by `ab`, then using `V=(k/h)U` from `Z=0`, yields

`k(dW'+2lambda W) - h(dT'+2lambda T) + (k-h)k/h*(dUU'+lambda U^2)=0`.

After division by `k`, this is exactly the displayed `R_2`. In particular, it is one affine linear equation in `W,T` with the claimed quadratic forcing in `U`.

At each root `xi_i` of multiplicity `m_i`, `lambda=m_i/(X-xi_i)+lambda_i^reg`. The conditions `ord(U)>=-h*m_i` and `ord((k/h)U)>=-k*m_i` are jointly equivalent to `ord(U)>=-min(h,k)*m_i`; `ord(W)>=-h*m_i` and `ord(T)>=-k*m_i` are exactly the remaining lift bounds. With absence of other finite poles, these conditions are necessary and sufficient for the four lifted coefficients `A,B,C,D` to be polynomials. The local equations at all roots plus those global lift constraints are equivalent to the stated affine kernel; repeated roots are retained through each `m_i`.

The intersection predicates match the frozen all-row q=2 membership criterion: for every positive integer `nu`, `(z+1)^ceil(nu/2)` divides `C_(nu,E)` and `C_(nu,E)(-z)=(-1)^nu C_(nu,E)(z)`. Applying them to the same coefficients in the lift lattice is an exact whole-array intersection, not a finite-prefix substitute.

## Corrected coefficient ceiling

For a term at `X`-degree `a` and fixed `Y`-degree `j`, its weight is `nu=2a-j`; its coefficient appears as the `z^j` coefficient of `C_(nu,E)`. The whole-weight polynomial has degree at most `j` and parity `(-1)^nu=(-1)^j`.

If `j` is even, `a=j`, `nu=j` is attainable with `C_(j,E)(z)=(z^2-1)^(j/2)`: its degree is `j`, it has the required parity and `(z+1)^(j/2)` factor, and its `z^j` coefficient is nonzero. Thus the bound `a<=j` is sharp.

If `j` is odd and `a=j`, then `nu=j` requires a zero of multiplicity at least `(j+1)/2` at `-1`; odd parity forces the same multiplicity at `+1`. A nonzero polynomial would have degree at least `j+1`, contradicting the degree-at-most-`j` limit. At `a=j-1`, `nu=j-2`; the polynomial `z(z^2-1)^((j-1)/2)` has degree `j`, parity odd, is divisible by `(z+1)^ceil((j-2)/2)`, and has a nonzero `z^j` coefficient, so it witnesses sharpness for odd `j>=3`. For `j=1`, `a=0` gives `nu=-1`, with no positive-weight divisor condition, and `C=z` is the witness. This confirms `a<=j-1` sharply for odd `j`.

A short exact SymPy verifier checked the proposed witnesses' degree, parity, divisor, and top coefficient for `j=0..30`; it also checked the odd `a=j` divisor-degree obstruction. Result: PASS. No verifier script was included in the candidate directory.

## Scope

The result remains conditional on `q=2,e=1,beta=w^2`, `0<R<d`, the stipulated terminal profile, and the previously established `Z=0` relation. It does not prove chart admission, identify `K_source=C(w^2,Y)` with `K_cover=C(w,Y)`, establish nonzero-`U` incompatibility or existence in the correction intersection, or prove W16/JC2. The corrected ceilings do not close that stated remaining bridge.

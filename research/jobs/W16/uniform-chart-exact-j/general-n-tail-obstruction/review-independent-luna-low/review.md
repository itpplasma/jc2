# Independent review: general-n tail interface

25 September 2026. **PASS WITH SCOPE.** The coefficient formulas and the
stated obstruction to direct transfer of the fixed `n=3, beta=s` elimination
are correct in the literal q=1 same-source carrier. The packet establishes
no uniform tail obstruction and gives no verdict on existence or emptiness of
the exact-J system.

## Frozen inputs

Reviewed the candidate `result.md` and `freeze.json`, the general-n reduction
and its independent review, and the Moskowicz filter's independent review.
Their hashes are recorded in `freeze-provenance.json`. The general-n review
passes the leading-form/shear reduction for `n>=2` and arbitrary `beta` in
`s*C[s]`, with terminal form
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, leading coefficients
`alpha*rho^h`, `gamma*rho^k`, and `R=deg_s(rho)<=nd`. The Moskowicz review
supports retaining `G=gcd(d,R)>=3`, after a literal q=1 source pair and frame
have been established. Neither review selects a chart or transfers the
filter to q>1.

## Full Jacobian rows

For `P=sum_(i=0)^p a_i(s)t^i` and
`Q=sum_(j=0)^q b_j(s)t^j`, differentiate termwise:

```text
P_s Q_t - P_t Q_s
= sum_(i,j) (j*a_i'*b_j - i*a_i*b_j') t^(i+j-1).
```

Thus for each `0<=m<=p+q-1`,

```text
J_m = sum_(i+j=m+1) (j*a_i'(s)*b_j(s) - i*a_i(s)*b_j'(s)).
```

The exact source-J system is `J_0=kappa` and `J_m=0` for every
`1<=m<=p+q-1`. The formula itself contains no `n`; `n` constrains which
coefficient arrays are permitted through `I`-membership. The leading row
recovers the common-power condition and `R<=nd`, not a tail obstruction.

## Full membership rows

From `c=s^n*t+beta(s)`, substitute
`t=s^(-n)(c-beta(s))`. For `F=sum_(i=0)^D a_i(s)t^i`, the coefficient of
`c^j` in its unique expansion over `C(s)` is

```text
g_j(s) = sum_(i=j)^D binom(i,j)*a_i(s)*s^(-n*i)*(-beta(s))^(i-j),
             0<=j<=D.
```

Since the fixed q=1 chart ring is `T=C[s^(-1),c]`, and `F` is already a
source polynomial, `F` belongs to `I=S intersect T` exactly when every
`g_j` belongs to `C[s^(-1)]`. This gives all rows for P and Q. It is the
arbitrary-beta coefficient test, rather than the special generator list
valid for `beta=s`.

The terms `s^(-n*i)*beta(s)^(i-j)` retain both the n-dependent exponents and
the actual beta coefficients. Their positive-power cancellations determine
the allowed lower source coefficients. Therefore a coefficient elimination
proved for `n=3,beta=s` cannot be transferred unchanged by relabeling degrees:
the membership row supports and cancellation relations depend on n and beta.
The candidate correctly treats this as an obstruction to that direct
transfer, not as a theorem that no other uniform argument can exist.

## Witness and scope

For `F=c^D`, expansion in source coordinates gives

```text
c^D = sum_(i=0)^D binom(D,i)*s^(n*i)*t^i*beta(s)^(D-i).
```

Substitution into the membership operator returns `g_D=1` and `g_j=0` for
`j<D`, as required. At fixed chart degree D, the source coefficient powers
already grow with n. This is a membership witness only: it is not an exact-J
pair and proves no source-side obstruction by itself.

**First invalid mathematical bridge: none found within the stated scope.**
The packet accurately stops before controlling the simultaneous full J rows
and all membership rows uniformly in n and beta. No exact pair is shown to
exist or be impossible; no W16 conclusion follows. Its n=3, beta=s discussion
supports only the claim that the fixed coefficient elimination has no
justified direct transfer as-is.

# q=1, e>=3 singleton: next exact-J row on the same arrays

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`.

**Disposition: precise block.** I derived the exact row immediately below the
recorded top-J row and imposed the literal adjacent endpoint membership rows
on that same unchanged pair. The row gives a genuine coupled differential
constraint on the next coefficients, but I obtain no uniform new restriction
on `n`, `beta`, or the leading factor. The first unforced data are the
endpoint-admissible next coefficients subject to this coupled equation and
the remaining full system.

## Fixed source and leading row

Keep one actual polynomial pair `P,Q in C[x,y]` with `J(P,Q)=kappa!=0`, its
literal ring `R=C[P,Q]`, source field `C(x,y)`, actual normalization, and its
actual singleton missing prime. In its admitted `q_chart=1,e>=3` chart set
`n=e+1>=4` and retain exactly the full arrays

```text
c=s^n*t+beta(s), u=s^(-1), beta=sum_(1<=k<=n-2) beta_k*s^k,
P=sum_(i=0)^p A_i(s)t^i, Q=sum_(j=0)^q B_j(s)t^j.
```

All literal membership rows and endpoints remain in force, and
`J_m=0` for `1<=m<=p+q-1`, with

```text
J_m=sum_(i+j=m+1)(j*A_i'*B_j-i*A_i*B_j').
```

The top row (`m=p+q-1`) is
`q*A_p'*B_q-p*A_p*B_q'=0`. As in the existing continuation, write
`p=d*h`, `q=d*k`, `gcd(h,k)=1`, so
`A_p=alpha*rho^h`, `B_q=gamma*rho^k` and
`lambda=A_p'/A_p`, `B_q'/B_q=(q/p)*lambda`.

## The next row and its endpoint data

For `p+q>=3`, the next row, `m=p+q-2`, has exactly the two index pairs
`(i,j)=(p,q-1),(p-1,q)`. It is

```text
(q-1) A_p' B_(q-1) - p A_p B_(q-1)'
+ q A_(p-1)' B_q - (p-1) A_(p-1) B_q' = 0.             (J-next)
```

Set `a=A_(p-1)/A_p` and `b=B_(q-1)/B_q` in `C(s)`. Dividing by
`A_p B_q` and using the top row gives the equivalent exact constraint

```text
q*a' - p*b' + lambda*(-b + (q/p)*a) = 0.                 (J-next-normalized)
```
This is the first coupling of the next coefficients. In particular, the
`b` weight simplifies to `-1` after the top-row relation is used; dropping
the derivatives of the leading factors would give a different equation.

The literal membership rows at `ell=p-1` and `ell=q-1` are, with no omitted
terms,

```text
A_(p-1)*s^(-n*(p-1)) - p*A_p*beta*s^(-np) in C[s^(-1)],
B_(q-1)*s^(-n*(q-1)) - q*B_q*beta*s^(-nq) in C[s^(-1)].
```
Equivalently, after substituting `a,b`, their positive-power parts vanish:

```text
s^(-np)*A_p*(s^n*a-p*beta) has no positive powers of s,
s^(-nq)*B_q*(s^n*b-q*beta) has no positive powers of s.
```
These are actual endpoint restrictions on `a,b`; they cannot be replaced by
separate degree bounds on the next coefficients because cancellation with
`beta` is present. The opposite endpoint data and all lower membership rows
remain part of the same source system.

## Result and exact block

Combining the adjacent endpoint rows with `J-next-normalized` has not yielded
a restriction uniform in unbounded `n`, admitted `beta`, and `rho`. The ODE
is one coupled condition, not a contradiction: it leaves the question whether
its rational solutions compatible with the two displayed positive-power
truncations can extend to the remaining endpoint, membership, and exact-J
rows on an actual Keller pair. I have neither proved such extension nor
constructed one. If `p=q=1`, the index `m=p+q-2=0` is `J_0=kappa`, so this
next-vanishing-row calculation applies only when `p+q>=3`; the full problem
still retains that possible degree profile and its actual source constraints.

**First unforced coefficient block:** determine whether the endpoint-admissible
pair `(A_(p-1),B_(q-1))`, equivalently `(a,b)` satisfying both truncations and
`J-next-normalized`, has any compatible continuation through all lower rows
for an actually admitted `n,beta` on this same source pair. This is not settled
by the row alone. The result makes no claim about `r>=2`, chart admission,
source-to-cover transfer, or W16 closure.

Inputs: `continuation-q1-ege3-discriminator-block-codex-20260926/result.md`,
`continuation-single-prime-codex-luna-20260926/result.md`, and the cited
Astra result plus its independent review under `astra-xhigh-20260926T013522Z/`.
The leading-factor identities, actual-source scope, and all unchanged arrays
are inherited with their original hypotheses; this continuation adds only the
exact next-row derivation above.

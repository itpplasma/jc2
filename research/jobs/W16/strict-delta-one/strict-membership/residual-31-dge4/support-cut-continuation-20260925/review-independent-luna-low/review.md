# Independent review: first support cut control

**Disposition: scope accepted; exact finite control verified.** This packet
establishes compatibility through the first zero-support row for one
`d=4` control. It does not establish a full pair, a general obstruction, or
any W16/JC2 conclusion.

## Freeze and inputs

The candidate result, checker, and patch SHA-256 digests match `freeze.json`.
The recorded base (`bb3bd1a3ab9a2deb78917c37715110999ae7828f`) and frozen
head (`117ed60745402fe6964669866bd2287c9da192d9`) exist; the checkout is at
the frozen head. All four inherited-packet digests and both cited endpoint
input digests also match. The candidate patch adds only `result.md` and
`check_control.py`. The inherited packet is unchanged.

## General recurrence

For the same lower arrays, let `R_n=g_n-ell_n` and
`tau_n=kappa*[n=1]-j_n`. The `t^n` power row is

```text
R_n = h*b_0^(h-1)*b_n-k*a_0^(k-1)*a_n,
```

and the `t^(n-1)` Jacobian row is
`n*(a_0'*b_n-a_n*b_0')=tau_n`. With
`r'=h*b_0^(h-1)*b_0'-k*a_0^(k-1)*a_0'`, multiply the first row by
`a_0'` and subtract `(h/n)*b_0^(h-1)` times the second to obtain the stated
formula for `r'*a_n`. Multiplying by `b_0'` and subtracting
`(k/n)*a_0^(k-1)` times the second gives the stated `r'*b_n` formula.
Thus the general `n=w+1` specialization with `g_n=0` is exact, subject to
the stated zero convention past either array's degree. These are necessary
same-array equations; they do not by themselves imply incompatibility.

## Exact `d=4` control

The checker completes successfully. Independently, exact rational polynomial
arithmetic confirms `c | -2*A+(2/7)*(s+1)*A'`, `deg(U)=11`, `deg(V)=12`,
`c*U=-2*A+(2/7)*(s+1)*A'`, and
`c*V=-2*A+(3/7)*s^2*A'`. It also confirms the `B_7` power and Jacobian
rows, equivalently `c*U=-2*A+(2/7)*(s+1)*A'` and
`7*(V-U)+A'=0` (with the second divisibility identity as displayed).
The exact checker verifies all literal `H` rows for `P,Q` and `W` at its
actual degree, all `B_n` rows for `1<=n<=7`, `g_7=0`, and
`J[t^0..t^6]=1,0,...,0`.

The later failures are real: `[t^8](Q^2-P^3)=2*V-3*s^2*rho^2` is nonzero,
since the second summand has degree 18 in `s` while `V` has degree 12;
`J[t^7]` is nonzero. Therefore this is not a constant-Jacobian pair and does
not meet the full target power support. The d=4 control shows that the first
support cut can be passed together with all earlier rows and membership
constraints; it supplies no full compatible pair or general result.

## Review limits

No graph, queue, PLAN, or promotion state should be inferred from this review.
The pre-existing unrelated worktree changes were left untouched.

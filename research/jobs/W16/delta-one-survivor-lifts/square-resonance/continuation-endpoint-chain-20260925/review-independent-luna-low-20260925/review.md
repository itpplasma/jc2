# Independent review: square-resonance endpoint chain

25 September 2026. **PASS WITH SCOPE.** The high endpoint identity and its
claimed dependence on the low ordinary-`t` Jacobian row are correct under the
frozen full relation `W=Q^h-lambda*P^k`, with `h>=2`. This review establishes no
compatibility of the low row with the remaining `R/J/H` system.

## Freeze and hash audit

The reviewed result SHA256 is
`3bb4bfcedfd16521252fcf88c2cf0d0a7da0889e76a8c2938ea8b2e0479b6b5b`; its
frozen `candidate.patch` SHA256 is
`d1f76e2e0372c5b4e7e8c6c00f0fe510743a2496482f46040f7909617de5e01b`. Both
match `freeze.json`. All nine listed frozen input hashes match the current
files. The base commit `974d848a2fde971e46de76d8751b771d2bc20409` exists. The
scoped tracked source diff from that base through the current worktree hashes
to `0e48c89d48ec71eb73de3b9d5271b861930879b14030c0a4c13958c86292bdae`, as
recorded in the freeze. The freeze itself hashes to
`2e09a913c47cceb43d93dac32840d7bb94b6f0862faa591d77075892e88d7880`.

## Independent endpoint derivation

From `P=t^p A(s,t^{-1})`, `Q=t^q B(s,t^{-1})`, and
`W=t^w G(s,t^{-1})`, the ordinary coefficients at `t=0` are

```text
A_p=a_0, A_(p-1)=a_1,
B_q=b_0,
G_w=g_0, G_(w-1)=g_1.
```

Expanding the exact same-pair relation gives

```text
g_0=b_0^h-lambda*a_0^k,
g_1=h*b_0^(h-1)*b_1-lambda*k*a_0^(k-1)*a_1.
```

Differentiating in `s` and substituting,

```text
a_0'*g_1-a_1*g_0'
 = h*b_0^(h-1)*(a_0'*b_1-a_1*b_0')
   -lambda*k*a_0^(k-1)*(a_0'*a_1-a_1*a_0')
 = h*b_0^(h-1)*(a_0'*b_1-a_1*b_0').
```

Thus the two `lambda` terms cancel exactly. The left side is precisely the
frozen high endpoint after the coefficient identification; the parenthesized
factor is the low endpoint defect. If the low row equals `kappa`, the high
row follows. This also agrees with the full chain rule
`J(P,W)=h*Q^(h-1)*J(P,Q)`, since `J(P,P^k)=0`.

Because `h>=2`, if `b_0=0` in `C[s]`, the high endpoint is `0=0` and imposes
no low-row condition. If `b_0` is nonzero, then `h*b_0^(h-1)` is nonzero in
the integral domain `C[s]`; cancellation shows the high row is equivalent to
the low row. This handles both endpoint cases without assuming a nonzero
constant term or pointwise cancellation.

## Scope boundary

The endpoint calculation is profile- and degree-independent once the exact
full relation and coefficient identifications hold, so it applies to the
packet's retained square profiles and admissible parameters. It proves only
that the high endpoint supplies no condition independent of the low endpoint.
It neither solves nor excludes the low row on a same-pair full array, and it
leaves the remaining common-power, Jacobian and literal membership rows open.
No full nonzero-`kappa` pair, all-row obstruction, source-admission, W16, or
JC2 conclusion follows.

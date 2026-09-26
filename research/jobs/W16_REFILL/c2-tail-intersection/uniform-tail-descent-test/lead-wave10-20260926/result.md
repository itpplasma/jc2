# The fixed d=4 control cannot be continued through the next shared rows

26 September 2026. **Scoped narrowing.** The finite control from
`support-cut-continuation-20260925` passes the first zero-support power row
`n=7`, but its fixed coefficients cannot be extended to satisfy both the next
power row `W_8=0` and the next Jacobian row `[t^7]J=0`. This strengthens the
reported `W_8` failure, which had set the still-free coefficient `b_8` to zero.
It remains a failure of this fixed control, not a uniform obstruction for
admitted arrays.

Use exactly the continuation's data `d=4,h=2,k=3`,
`a_0=s`, `b_0=s+1`, `a_1=0`, `b_1=1`, `a_6=b_6=A`, `a_7=U`, `b_7=V`,
`a_8=rho^2`, with `rho=s^3(s-1)`,

```text
A = -s^13 + u*s + v,
u = -10571456/531441,  v = -45371264/3720087,
c = -3*s^2+2*s+2,
U = (-2*A+(2/7)*(s+1)*A')/c,
V = U-A'/7.
```

The displayed `u,v` make the division defining `U` exact; the previously
verified degrees are `deg(U)=11`, `deg(V)=12`. Let `b_8=B(s)` be the one
coefficient left free by that control. All omitted coefficients below index
8 are zero, except the listed ones; `b_12=rho^3` does not enter either row
under consideration.

The coefficient of `t^8` in `W=Q^2-P^3` is obtained from index pairs
`(0,8),(1,7)` in `Q^2` and the sole nonzero triple `(0,0,8)` in `P^3`:

```text
[t^8]W = 2(s+1)B + 2V - 3s^2*rho^2.
```

Since the prescribed degree of `W` is `w=6`, the required row is zero and
therefore uniquely requires

```text
B_W = (3*s^2*rho^2-2V)/(2*(s+1)).
```

The Jacobian coefficient at the same arrays is the sum over `i+j=8` of
`j*a_i'*b_j - i*a_i*b_j'`. Only `(0,8),(7,1),(8,0)` contribute, giving

```text
[t^7]J = 8B + U' - 8*rho^2.
```

The constant-Jacobian requirement uniquely requires

```text
B_J = rho^2-U'/8.
```

These choices cannot agree by degree. Since `rho` has degree 8,
`deg(rho^2)=16`; since `deg(U)=11`, `deg(U')=10`. Thus `B_J` has degree
16, with leading term `s^16`. In contrast, the numerator defining `B_W`
has leading term `3*s^18` (the `V` term has degree 12), and its denominator
has leading term `2*s`. Hence `B_W` has degree 17 and leading term
`(3/2)*s^17`. The two uniquely required coefficients differ. Equivalently,
equality would imply

```text
4*(3*s^2*rho^2-2V) = 8*(s+1)*rho^2 - (s+1)*U'.
```

This also visibly fails in degree 18: the left side has leading term
`12*s^18`, while the right side has degree at most 17. All degree statements
are exact over the rational coefficient field.
Thus no choice of `b_8` makes this particular same-array control pass both
rows. The result only rejects the frozen continuation with its lower
coefficients held fixed; it supplies neither an invariant for arbitrary
arrays nor a universal exclusion of the selected branch, W16, or JC2.

## Provenance

This is a continuation of the exact control at
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925/result.md`
and its frozen `d=4` data. The job interface was read via
`python3 scripts/proof_context.py job W16_REFILL/c2-tail-intersection/uniform-tail-descent-test`.
The worktree base was `ed9230009c89fd517192009ba057ac9b87f4ecdd`; the worktree
was clean before this evidence was added. No shared state was edited.

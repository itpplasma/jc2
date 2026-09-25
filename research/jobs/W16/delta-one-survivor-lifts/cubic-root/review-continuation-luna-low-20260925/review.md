# Independent review: cubic-root z^3 continuation

**VERDICT: PASS WITH SCOPE.** The displayed R3 and J3 rows are the exact
coefficients of the frozen same-array identities. The zero assignment
`A2=B2=G2=A3=B3=G3=0`, together with the inherited `A1=B1=0`, satisfies
R2, J2, R3, and J3 and leaves the already fixed nonzero `G1` in J1 intact.
The top four literal membership rows for each of P and Q follow in the
unchanged marked coordinate `s`. The first power row that can involve the
forced nonzero `G0` is `D=d(h+k)-2>=28`. This is a finite prefix only.

## Frozen scope and provenance

I reviewed the continuation against the parent coefficient system, its exact
freeze, and the prior independent review. The review-start base was
`6e35546e9a7f8ddf790db44a454f2db52398d515`. Exact input digests are in the
adjacent `provenance.json`; the continuation's untracked worktree patch is
preserved as `worktree.patch` with its digest there. The checkout contained
unrelated edits and untracked files; this review did not modify or stage them.

Scope is the selected `q_chart=1,n=3,beta=s` cubic-root carrier, even
`p,q`, inherited `A1=B1=0`, and the parent notation and hypotheses. Nothing
here establishes a full coefficient array, source admission, chart entrance,
or a W16 conclusion.

## R3 and J3 reconstruction

For `D>3`, `[z^3](B^h-lambda*A^k)=0`. Expanding with `A1=B1=0` leaves
exactly

```text
h B0^(h-1) B3 - lambda k A0^(k-1) A3 = 0.
```

In the Jacobian coefficient `E_3`, the pairs of indices are `(0,3),(1,2),
(2,1),(3,0)`. The middle two vanish under the specified zero assignment;
the surviving terms are precisely

```text
(w-3) A0' G3 - p A0 G3'
+ w A3' G0 - (p-3) A3 G0'.
```
The right side is `h*kappa*[z^2]B^(h-1)`. Since `B1=B2=0`, that coefficient
vanishes if `h=2` (it is `B2`) and if `h>2` (every degree-two contribution
contains a positive-index coefficient among `B1,B2`). Thus the stated J3
is exact. Setting all six second/third coefficients to zero satisfies R3
and J3. R2 vanishes because its terms involve `A1,A2,B1,B2`; J2 vanishes
because its left side uses `A1,A2,G2` and its right side uses `B1`.
These assignments do not change `G1=G0 Z`; hence the parent J1 equation
still has its nonzero `kappa` forcing.

## Literal endpoint rows and first forced power row

In `P=sum a_l(s)t^l`, the expansion `P=t^p A(s,z)` gives
`A_i=a_(p-i)`; likewise `B_i=b_(q-i)`. With `A1=A2=A3=0`, the only
coefficient among `a_j,...,a_p` for `p-3<=j<=p` is `a_p=A0`. The exact
membership formula therefore reduces to

```text
H^P_j(u)=(-1)^(p-j) binom(p,j) u^(2p+j) A0(1/u)
        =(-1)^(p-j) binom(p,j) alpha
          u^(p/2+j)(1-a*u)^(3p/2).
```

This is in `C[u]` since `p` is even. The same substitution with `B0` gives
for `q-3<=j<=q`

```text
H^Q_j(u)=(-1)^(q-j) binom(q,j) beta
          u^(q/2+j)(1-a*u)^(3q/2) in C[u].
```
This uses the unchanged marked coordinate; it does not change or recenter
`s`. It verifies only these four rows per polynomial, not lower membership
rows.

The first nonzero right-hand side of the common-power identity can occur
at index `D`, where it is `G0`. Here `D=d(h+k)-2`; the even source-degree
scope has `d>=6`, while coprime `h,k>=2` forces `h+k>=5`. Therefore
`D>=28`, with equality possible at `(d,h,k)=(6,2,3)` or `(6,3,2)`.
All power rows before `D` are zero, so no earlier row involves forced
nonzero `G0`.

## First unresolved row and boundary

There is no defect in the stated finite prefix. The first power row outside
the zero prefix is the row at index `D` (at least 28); the first unresolved
work is extending the common-power, Jacobian, and lower literal membership
rows on one unchanged pair. The packet's finite assignment is not a full
array or polynomial pair and gives no existence or impossibility result.

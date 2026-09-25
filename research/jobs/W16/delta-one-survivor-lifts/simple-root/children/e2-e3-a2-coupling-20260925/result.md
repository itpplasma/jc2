# Simple-root next-row valuation cut

25 September 2026.

**Disposition: scoped narrowing.** For the resonant `(h,k)=(2,3)` simple-root
profile and every even source-surviving `d=2m >= 6`, the same-array rows
`R_2,E_2,E_3` sharpen the reviewed bound to
\[
\operatorname{ord}_{s=a}A_1\ge m+1\quad\text{or}\quad A_1=0,
\qquad A_2(a)=0.
\]
This holds for every marked `a` in `C`, with the original marked
coordinate `s` retained in all membership rows and under the stipulated
\(\kappa\ne0\) full-system hypothesis. It is a necessary condition, not a
full-array obstruction.

## Exact row calculation

Put `x=s-a` only for local orders. Use the reviewed leading coefficients
\[
A_0=\alpha x^{2m},\quad B_0=\beta x^{3m},\quad G_0=\gamma x^{m+1},
\quad p=4m,\quad w=2m+2,
\]
where `alpha,beta,gamma` are nonzero, and write `v=ord_a(A_1)`,
with `v=+infinity` if `A_1=0`. Here `D=10m-2 >= 28`, so `R_1,R_2`
are exact zero rows. The reviewed (R_1,E_1) identities give
\[
B_1=\tfrac32 B_0A_1/A_0,\qquad
G_1=G_0\left(\tfrac{m+1}{2m}A_1/A_0+\eta/\sigma\right).
\]
The independently reviewed E2 result already gives `v >= m` or `A_1=0`.

For the E2 coefficient calculation, `R_2=0` also yields the exact same-array
identity
\[
B_2=\tfrac32(B_0/A_0)A_2+\tfrac38(B_0/A_0^2)A_1^2.
\]
This formula follows directly by dividing `R_2` by `2*B_0` and using
`lambda*A_0^3=B_0^2`; the lambda factors cancel.

The E3 constant coefficient can be evaluated across the whole reviewed
survivor set. For `v >= m` or `A_1=0`, at `x=0` we have
`A_0=A_0'=A_1=A_1'=G_0=G_0'=0`; the R2 formula gives `B_2=O(x^m)`.
Thus the exact E3 row at the marked root is
\[
0=[x^0]E_3=(w-1)A_2'(a)G_1(a)-(p-2)A_2(a)G_1'(a).
\]
For `v >= m+1` or `A_1=0`, `G_1` has order at least two, so this
constant coefficient vanishes identically. For `v=m`, `G_1(a)=0` and
`G_1'(a)=g_1`; the remaining term is the one tested below.

Suppose first `v=m`, and set `c_1=[x^m]A_1 != 0`. Then
\[
G_1=g_1x+O(x^2),\qquad g_1=\frac{\gamma(m+1)c_1}{2m\alpha}\ne0,
\qquad \operatorname{ord}_a(B_1)=2m,\quad \operatorname{ord}_a(B_2)\ge m.
\]
In E2, the terms involving `A_0,G_2` have order at least `2m-1 > m`;
the right side `2*kappa*B_1` has order `2m`; and `w*A_2'*G_0` has
order at least `m+1`. Thus its `x^m` coefficient is
\[
0=(w-1)m c_1g_1-(p-1)c_1g_1-(p-2)(m+1)\gamma A_2(a),
\]
so
\[
A_2(a)=\frac{m-1}{4m\alpha}c_1^2\ne0.
\]
But in E3 every term except `-(p-2)*A_2*G_1'` has positive `x`-order:
the `A_0,G_3` terms start at `2m-1`, the `A_1,G_2` terms at
least `m-1 >= 2`, and the `A_3,G_0` terms at least `m`. The right
side is `2*kappa*B_2=O(x^m)`. Therefore
\[
[x^0]E_3=-(p-2)A_2(a)g_1\ne0,
\]
contradicting the exact row E3. Hence `v=m` is impossible.

It remains that `v >= m+1` or `A_1=0`. In either case the E2
terms involving `A_1,G_1` have order greater than `m`, as do its
right side and its `A_0,G_2` terms. The `x^m` coefficient of E2 is
then just `-(p-2)(m+1)*gamma*A_2(a)`, forcing `A_2(a)=0`.

All coefficient arrays used here are the original polynomial arrays of the
same `P,Q`; polynomiality supplies the nonnegative orders of `A_i,G_i`
and their derivatives. No finite-prefix control or zero-J pair is used. The
argument neither constructs a complete array nor changes the even-`d >= 6`
or marked-coordinate scope. The remaining `v >= m+1` and `A_1=0` cases
remain open against the full `R_n,E_n,H_j^P,H_j^Q` system.

## Provenance

Exact symbolic valuation calculation from the frozen parent, E2 continuation,
and their reviews; no computer search was used. Input and output digests and
the frozen base commit are recorded in `freeze.json`.

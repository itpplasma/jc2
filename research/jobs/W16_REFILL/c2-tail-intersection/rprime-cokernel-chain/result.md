# Consecutive bottom rows as cokernel classes

26 September 2026. This capsule gives an exact module description of the
consecutive bottom-row divisibilities in the selected nonzero-`c2` branch. It
keeps every factor of `r'`, including factors shared with `r`. It does not
produce a nonzero-`kappa` obstruction or a full compatible array.

## Scope and inputs

Use the same pair, parameters, and coefficient notation as the two cited
continuations: the endpoint and full-array packet
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/c2-nonzero-full-array-20260925/result.md`
and its first-support-row continuation
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925/result.md`.
In particular, `R=C[s]`, `r=b_0^h-a_0^k` is nonconstant, `r'!=0`,
`c2!=0`, `J_(s,t)(P,Q)=kappa` with `kappa!=0`, and the same arrays obey
all power, Jacobian, and literal membership equations. The `n=1` Jacobian row
implies `gcd(a_0',b_0')=1` in `R`.

For `n>=1`, retain the cited definitions

```text
ell_n = [t^n](sum_(i<n)b_i*t^i)^h - [t^n](sum_(i<n)a_i*t^i)^k,
R_n   = g_n-ell_n,
j_n   = sum_(i=1)^(n-1)((n-i)*a_i'*b_(n-i)-i*a_i*b_(n-i)'),
tau_n = kappa*[n=1]-j_n.
```
The two ordinary coefficient equations are

```text
-k*a_0^(k-1)*a_n + h*b_0^(h-1)*b_n = R_n,
-n*b_0'*a_n + n*a_0'*b_n = tau_n.
```
They form one linear system over `R`, not separate choices at the roots of
`r'`. Set

```text
M_n = [ -k*a_0^(k-1)     h*b_0^(h-1) ]
      [ -n*b_0'           n*a_0'      ],
v_n = (R_n,tau_n)^T.
```
Then `det(M_n)=n*r'`. Since `n` is a nonzero complex scalar and the entries
of `M_n` include `n*a_0'` and `n*b_0'`, their gcd is 1. Thus the first
Smith invariant is 1 and the second is `n*r'` up to a unit. Consequently

```text
coker(M_n : R^2 -> R^2) ~= R/(r')
```
for every row `n`. The row is solvable by polynomial coefficients `a_n,b_n`
if and only if its single presentation class `[v_n]` is zero in this
cokernel. This is the exact remaining class freedom: before imposing the row,
there is one cyclic obstruction class; a same-array solution requires its
vanishing. Once it vanishes, the coefficient solution is unique over the
fraction field and is the polynomial pair supplied by the inverse matrix.

A direct equivalent divisibility test uses the adjugate. Writing
`adj(M_n)*v_n=(u_n,vtilde_n)^T`, one obtains

```text
u_n      = n*a_0'*R_n - h*b_0^(h-1)*tau_n,
vtilde_n = n*b_0'*R_n - k*a_0^(k-1)*tau_n.
```
The class vanishes exactly when both entries are zero modulo `(r')`,
equivalently when

```text
r'*a_n = a_0'*R_n - (h/n)*b_0^(h-1)*tau_n,
r'*b_n = b_0'*R_n - (k/n)*a_0^(k-1)*tau_n
```
have polynomial right-hand quotients. This two-entry test is just an
adjugate presentation of one cokernel class; it must not be replaced by
choosing unrelated residues at individual roots or rows.

## Roots, multiplicities, and the common factor with `r`

Factor the full derivative over `C`:

```text
r'(s) = c * product_x (s-x)^(e_x),   c in C^*, e_x >= 1.
```
The Chinese remainder theorem identifies the obstruction module as

```text
R/(r') ~= product_x C[s]/((s-x)^(e_x)).
```
Therefore a row class vanishes precisely when its local class vanishes to
order `e_x` at every root `x` of `r'`. Testing only values at the distinct
roots checks only the radical and loses the required higher-order conditions.

No factor of `r'` is canceled against `r`. In particular let
`g=gcd(r,r')`, with its full multiplicities. Every root shared with `r`
remains one of the local factors above, with its exponent as it occurs in
`r'` (if `x` has multiplicity `m` in `r`, its exponent in `r'` is `m-1`).
Roots of `r'` that are not roots of `r` also remain. This covers both the
multiple-root part and the other critical points without assuming either is
absent. If `r'` is a nonzero constant, the cokernel is zero and these rows
supply no divisibility obstruction; no claim here relies on dividing by a
nonconstant factor without retaining its local components.

## What this does and does not force

For the first row, `R_1=g_1`, `tau_1=kappa`, so its class is represented by
`(g_1,kappa)`. Vanishing yields exactly the two `n=1` divisibilities in the
cited packet. The fact `kappa!=0` is part of this class’s input, but does not
make the class nonzero: an actual coefficient pair `a_1,b_1` makes it vanish.
For each later row, `v_n` depends on the already shared lower coefficients,
`g_n`, and the same `kappa`; its class must vanish in the same full
multiplicity module. At `n>w`, set `g_n=0`, and beyond `p` or `q` set the
corresponding coefficient to zero before forming the same class.

The module presentation alone gives no transport law forcing a nonzero
multiple of `kappa` to persist from one row to the next. Each row has a
class determined by its actual lower array, rather than a free residue that
can be reset root by root. Establishing a propagated obstruction would
require an additional identity relating these nonlinear classes while also
respecting reversed-power support, all Jacobian rows, and all `H` membership
rows.

## Same-array transport through the first support cut

The reviewed `d=4,h=2,k=3,w=6` control in
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925`
provides a precise limitation on such a transport claim. On its single
coefficient array, the exact check verifies all `B_n` rows for `1<=n<=7`,
the reversed `R` support condition through `g_7=0`, `J[t^0..t^6]=1,0,...,0`,
and every literal `H` row for `P,Q` and actual-degree `W`. At `n=7=w+1`,
the class `[v_7]` therefore vanishes in the same full cokernel
`R/(r')`; explicitly, with `c=r'=-3s^2+2s+2`,

```text
ell_7=2A, tau_7=-A',
c*U=-2A+(2/7)*(s+1)*A',
c*V=-2A+(3/7)*s^2*A',
a_7=U, b_7=V.
```

This is genuine same-array compatibility at the first target-zero row, not
independent choices of residues at roots. The full multiplicity module is
retained: here `r'` has two simple roots and `gcd(r,r')=1`, and the verified
polynomial divisibilities hold at both. (The general module description
above still retains any shared roots with their full `r'` multiplicity.) The
control then fails at the next support row
`[t^8](Q^2-P^3)=2V-3s^2*rho^2 != 0` and at `J[t^7]`; it is not a full pair.
Thus any claimed universal cokernel propagation forcing a nonzero class by
`n=w+1` is false in this scoped carrier. The example gives no transition
identity valid for other parameters or later rows, and no full-array
compatibility result.

**Disposition:** scoped exact module description and a reviewed `d=4`
narrowing through `n=w+1`; no uniform contradiction, full-array
construction, chart-admission result, or W16/JC2 conclusion. No project state
outside this capsule is changed.

**Verifier/review status:** the presentation, determinant, Smith invariants,
adjugate equations, and local CRT description are derived directly above.
No separate executable verifier or independent review was run for this
capsule. The two cited controls and their reviews are inputs, not reviews of
this result.

**Next falsifier:** derive a same-array identity that transports `[v_n]` to a
later target-zero row and forces a nonzero local class at some root of `r'`,
including roots shared with `r` and every multiplicity. It must pass the
cited `d=4` control through `n=w+1` and incorporate the next support,
Jacobian, reversed-power, and membership rows. Its reviewed exact check
verifies the finite compatibility statement above; this capsule does not
rerun that checker or claim an independent review of the new module synthesis.

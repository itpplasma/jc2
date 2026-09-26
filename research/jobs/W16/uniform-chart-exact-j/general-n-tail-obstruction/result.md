# General-n tail interface: exact rows and a transfer no-go

25 September 2026. Scoped algebraic analysis in the literal q=1 same-source
carrier

```text
S=C[s,t], T=C[u,c], u=s^(-1), c=s^n*t+beta(s), I=S intersect T,
n>=2, beta(s) in s*C[s].
```

This packet applies only to a literal source pair after the reviewed exact-J
reduction and the reviewed Moskowicz filter. It does not prove a uniform tail
obstruction or exclude a terminal pair. Its result is a precise no-go for
transferring a fixed-cell coefficient elimination unchanged: the full
source Jacobian rows are uniform in n, but the full membership rows are not.

## Hypotheses and filter

Let `P,Q in I` have `J_(s,t)(P,Q)=kappa in C*`. Apply the reviewed legal
target shears and write their terminal t-degrees and leading coefficients as

```text
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
[t^p]P=alpha*rho(s)^h, [t^q]Q=gamma*rho(s)^k,
R=deg_s(rho)<=n*d.
```

The leading-form theorem is reviewed for arbitrary n and beta in this fixed
q=1 common field. For an actual source application, `G=gcd(d,R)` is the
Moskowicz source-degree parameter. The reviewed filter retains only `G>=3`;
`G=1,2` is covered by the cited source theorems (with the separately audited
constant-rho case handled there). This filter is conditional on a literal
source pair in this frame. It neither selects a chart nor transfers to q>1.
The formulas below are valid before filtering; filtering changes no row.

## Exact full source-J rows

Expand both members in source powers:

```text
P=sum_(i=0)^p a_i(s)*t^i,    Q=sum_(j=0)^q b_j(s)*t^j.
```

Then the coefficient of `t^m` in the source Jacobian is exactly

```text
J_m = sum_(i+j=m+1) (j*a_i'(s)*b_j(s) - i*a_i(s)*b_j'(s)),
                         0 <= m <= p+q-1.
```

The complete equations are `J_0=kappa` and `J_m=0` for every
`1<=m<=p+q-1`. These rows have no explicit n: n enters through the
membership restrictions on the arrays `a_i,b_j`. The top row is the reviewed
common-power equation. Retaining only that row recovers the bound `R<=nd`
and does not give a tail constraint.

## Exact all-row membership operator

For any source polynomial `F=sum_(i=0)^D a_i(s)t^i`, its unique expression
as a polynomial in `c` over `C(s)` is obtained by substituting
`t=s^(-n)(c-beta(s))`:

```text
g_j(s) = sum_(i=j)^D binom(i,j)*a_i(s)*s^(-n*i)*(-beta(s))^(i-j),
F = sum_(j=0)^D g_j(s)*c^j.
```

Consequently `F in I` if and only if every `g_j(s)` lies in
`C[s^(-1)]`. This is the full membership system for arbitrary beta, not the
special generator list for beta=s. Applied separately to P and Q, it supplies
all their membership rows. The top row gives `deg_s(a_D)<=nD`, but the lower
rows mix every `a_i`, `i>=j`, with the powers of beta and the exponents `ni`.

The n-dependent term is exact and cannot be suppressed: row `(F,j)` contains
`a_i(s)*s^(-n*i)*beta(s)^(i-j)` for every `i>=j`. Admissibility requires an
interior coefficient of beta below degree n. Its order and coefficients
therefore affect which positive powers cancel in each `g_j`; the marked-beta
orbit result also prevents normalizing arbitrary admitted beta to s while
preserving the fixed chart/source data. Thus the n=3, beta=s row matrix is
not a specialization by simply relabeling degrees. Its supports, cancellation
terms, and available lower coefficient variables all change with n and beta.

A direct witness to unbounded support at fixed chart degree is `F=c^D`:
its source expansion is
`sum_(i=0)^D binom(D,i)*s^(ni)*t^i*beta(s)^(D-i)`, and the membership
operator cancels these n- and beta-dependent terms to `g_D=1`, `g_j=0`
for `j<D`. For fixed D, source coefficient degrees already grow linearly
with n. This witness is only a membership witness, not an exact-J pair; it
shows why a bounded source-support template cannot represent the full rows
uniformly in n.

## Transfer verdict

This does not establish a source-side tail theorem. It identifies the missing
interface data exactly: a proposed uniform elimination must control the
simultaneous equations `J_0=kappa`, all `J_m=0`, and all Laurent-support
conditions `g_j in C[s^(-1)]`, with the `n*i` exponents and the actual beta
coefficients retained. A proof using only the top row, `R<=nd`, fixed
source-degree cutoffs, associated-graded cancellation, or a fixed n=3,beta=s
row block has no justified transfer to arbitrary n,beta. The reviewed
unbounded cancellation controls and eliminant no-go are consistent with this
verdict but do not prove emptiness or existence for the exact full system.

The source-side degree filter can discard profiles with G=1,2 only after the
literal source frame and pair are established. It supplies no bound on n and
no bound on `R` independent of n: the reviewed reduction gives only
`R<=nd`. In the retained `G>=3` region, this packet derives no additional
relation among n,d,R,h,k, no contradiction from the lower J rows, and no
uniform tail obstruction. A genuine next theorem would have to eliminate the
n- and beta-dependent lower membership rows against the same-pair full J
rows (or give a different invariant controlling them).

## Scope and nonclaims

- q=1, same source field and fixed embedding only; no q>1 degree transfer.
- No universal chart admission, beta normalization, or source-frame change.
- No finite-prefix or arbitrary-jet conclusion is promoted to a source
  theorem.
- No claim that an exact-J pair exists or is impossible, and no W16 parent
  status change.

## Frozen inputs

Task-start HEAD: `b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`. The shared worktree
had unrelated edits; only this capsule's output subtree was written. Exact
input hashes are in `freeze.json`.

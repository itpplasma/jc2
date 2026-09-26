# Full lower-row diagonal recurrence for distinct actual q charts

26 September 2026. Conditional exact bridge for the same unchanged source
output on every actual chart. It extends the prior first-row diagonal-image
condition to every H row. It does not prove that admitted profiles violate the
recurrence, and does not solve the exact-J tower.

## Hypotheses and exact row

Let actual charts `i` have `q_i>1`, `n_i=q_i+e_i`, source coordinates
`x=t_i^q_i`, `y=t_i^n_i(c_i-beta_i(t_i))`, with each full actual
`beta_i` retained. For one source polynomial

```text
F(x,y)=sum_(j=0)^D f_j(x)y^j
```

the exact membership row is

```text
H_(i,ell,F)(t_i) = sum_(j=ell)^D binom(j,ell)
    f_j(t_i^q_i) (-beta_i(t_i))^(j-ell) t_i^(n_i*(D-j)),
deg H_(i,ell,F) <= n_i*D.                                      (1)
```

No chartwise choice of `f_j` is allowed. Let `f_(j,a)=[x^a]f_j` and
`T_(i,ell)=n_i*ell/q_i`. At the coefficient of
`t_i^(n_i*(D-ell)+q_i*a)`, the `j=ell` term in (1) is exactly `f_(ell,a)`.
For `r>=1`, its `j=ell+r` contribution is

```text
(-1)^r binom(ell+r,ell) *
  sum_(b,k: q_i*b+k=n_i*r+q_i*a)
    f_(ell+r,b) [t_i^k] beta_i(t_i)^r .                       (2)
```

For any residue `s` with `0<=s<q_i`, define the complete, aggregated
convolution

```text
C_(i,ell)(a,s) = sum_(r=1)^(D-ell) (-1)^r binom(ell+r,ell)
  sum_(b,k: q_i*b+k=n_i*r+q_i*a+s)
    f_(ell+r,b) [t_i^k] beta_i(t_i)^r .                       (3)
```

Every term in each inner sum is combined, including coincident target
exponents/support contributions. Every high-degree coefficient of (1) is
indexed uniquely by exponent `n_i*(D-ell)+q_i*a+s` and must vanish when it
exceeds `n_i*D`. For `s=0`, this gives

```text
f_(ell,a) + C_(i,ell)(a,0) = 0
                 whenever a > T_(i,ell).                     (4)
```

For `s>0`, the base `f_ell` term is absent, so the additional chart-local
condition is `C_(i,ell)(a,s)=0` whenever
`n_i*(D-ell)+q_i*a+s>n_i*D`. For every integer
`a > max_i T_(i,ell)`, the same source coefficient in (4) forces the
cross-chart diagonal image condition

```text
C_(i,ell)(a,0) = C_(j,ell)(a,0) for every actual i,j.       (5)
```
For `a` above only some thresholds, (4) equates `-C_(i,ell)(a,0)` across
exactly the charts with `a>T_(i,ell)`; inactive charts give no condition on
that coefficient. This includes the prior row `ell=D-1`, where (3) reduces
to the beta times leading-coefficient convolution. At `ell=D-2`, it couples
both `f_(D-1)` and `f_D` through beta and beta-squared, giving the first
nontrivial next diagonal condition beyond the leading known row. The
chart-local off-residue equations are part of the full row and cannot be
dropped.

## Exact bridge and boundary

Equations (3)--(5), together with the stated `s>0` equations, are necessary
and sufficient for the *high-degree tail* of each individual H row to
vanish, for the already fixed upper source coefficients and an unknown common
`f_ell`; they do not impose the low-degree part of membership. They can be applied successively for `ell=D-1,...,0`
on each of the same P and Q coefficient arrays. The remaining source
Jacobian is the literal identity `J_(x,y)(P,Q)=kappa!=0`, equivalently its
complete pulled-back coefficient tower on each actual chart. No variables
`t_i` are equated, no cover field is identified with the source field, and
actual primes remain distinct even if target images coincide.

This is a full recurrence representation of the requested diagonal-image
condition, but not an incompatibility result: no source hypothesis presently
forces (5) to fail for all actual unequal-q beta profiles. Nor does (5) ensure
that the lower rows and exact Jacobian have a common polynomial solution.
The first absent implication is: derive from actual chart admission plus the
common top profile and exact-J tower that some active-index difference
`C_(i,ell)(a)-C_(j,ell)(a)` is nonzero (or otherwise exclude all polynomial
solutions), while retaining every row and polynomial termination. A control
with freely chosen beta tuples or independently solved chart arrays does not
supply that implication.

**Disposition:** narrowed to the exact shared triangular recurrence; no
incompatibility or full compatible pair. The source-side full system remains
open.

**Falsifier:** direct coefficient extraction from any single H row that
fails (2)--(4) or its off-residue equation falsifies this recurrence. For the
proposed incompatibility mechanism, a full source pair on actually admitted
unequal-q charts that satisfies every recurrence row and the exact Jacobian
is a hostile counterexample; a successful exclusion must instead establish
the missing universal nonzero-difference implication under the stated
actual-admission hypotheses.

**Independent behavioral oracle:** direct expansion of (1) in each separate
`t_i` indeterminate, with independent coefficient extraction at exponents
`n_i(D-ell)+q_i*a+s` for every residue `s`, must reproduce (2)--(4) and the
off-residue equations; the cross-chart check compares
only the shared source coefficient `f_(ell,a)`. This expansion is an
independent algebraic oracle for the recurrence, not evidence of
incompatibility or chart realizability.

## Bounded independent behavioral check

Ran `python3 check_recurrence.py` (Python standard library only; elapsed
0.002856 seconds, far below the 120-second bound). Inputs were two formal
charts `(q,e,n,beta)=(2,1,3,t+2t^2)` and
`(3,2,5,t^2+t^4)`, with the same finite source output of y-degree `D=3`:

```text
f_0=1+3x, f_1=2+x, f_2=1+x^2, f_3=1+2x.
```

For both charts and every `ell=0,...,3`, the script independently forms each
sparse H row by direct substitution, then computes each coefficient from the
convolution formula, checking every represented exponent and residue. It also
checks all active shared diagonal indices against direct extraction, including
that the difference of direct chart coefficients is exactly `C_1-C_2`.
Output:

```text
coefficient assertions: 374 passed
shared active diagonal indices: 35
first diagonal entries (ell,a,C1,C2):
  (0,1,4,0), (0,2,0,0), (0,3,0,0), ...
elapsed_seconds: 0.002856
```

The first entry has unequal chart contributions, so this chosen `F` fails the
simultaneous membership condition at that index. This is a formula check on
finite formal data only: neither chart is asserted to be admitted for a Keller
pair, and no obstruction follows. **Behavioral falsifier:** any direct sparse
coefficient of one of these H rows differing from the separately computed
convolution coefficient falsifies the recurrence implementation/formula;
the shared-index difference check is also asserted at all 35 active indices.

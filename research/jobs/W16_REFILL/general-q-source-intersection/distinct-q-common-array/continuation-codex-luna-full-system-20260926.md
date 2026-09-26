# Same-source H and exact-J system on distinct q charts

26 September 2026. **Disposition: narrowed; no universal mismatch or exclusion.**
This keeps one source pair, all actual charts, polynomial termination, and the
source/cover field distinction. It combines the complete H recurrence already
derived in `continuation-codex-luna-20260926/lower-row-recurrence.md` with both
outputs and every chart Jacobian row. The beta-profile check below shows that
the necessary admission conditions do not force a mismatch even in the first
lower row. It does not exhibit actual admitted charts or solve the full system.

## Full coupled system

Write the one unchanged source pair as

```text
P(x,y) = sum_(j=0)^p f_j(x)y^j,
Q(x,y) = sum_(j=0)^s g_j(x)y^j,
J_(x,y)(P,Q) = kappa != 0.
```

For every actual chart `i`, retain its own `q_i>1`, `e_i`, `n_i=q_i+e_i`,
variable `t_i`, and complete `beta_i(t_i)`. Its pullbacks use
`x=t_i^q_i`, `y=t_i^n_i(c_i-beta_i(t_i))`; no `t_i` variables are identified.
For either `F=P` or `F=Q`, let `D_F` be its y-degree and let `a_(F,j)` denote
its *same source coefficient* (`f_j` or `g_j`). Every membership row is

```text
H_(i,ell,F)(t_i) = sum_(j=ell)^D_F binom(j,ell)
    a_(F,j)(t_i^q_i) (-beta_i(t_i))^(j-ell)
                         t_i^(n_i*(D_F-j)),
deg H_(i,ell,F) <= n_i*D_F,       0 <= ell <= D_F.
```

Thus the complete same-array system contains all rows including `ell=0` and
`ell=D_F`, and all their high-degree coefficient equations, for both outputs
and every chart. At every shared active source index the coefficient
`[x^a]a_(F,ell)` must take the same value in every chart active there. The
convolutions in each chart are the aggregated `C_(i,ell)(a,r)` of the cited
recurrence file, including its off-residue equations; coincident target
exponents are summed before imposing vanishing. The coefficient arrays end at
their actual finite degrees; no infinite compatible sequence is accepted.

Expand the actual pullbacks as

```text
P_hat_i(u_i,c_i) = sum_l A_(i,l)(u_i)c_i^l,
Q_hat_i(u_i,c_i) = sum_m B_(i,m)(u_i)c_i^m.
```

The full exact Jacobian tower on each chart is

```text
sum_(l+m=r+1) (m A_(i,l)' B_(i,m) - l A_(i,l) B_(i,m)')
    = -q_i*kappa*u_i^(e_i-1)   if r=0,
    = 0                        if every r>=1.
```

All nonempty `c_i`-degree rows are retained. This is the pullback of the one
source identity `J_(x,y)(P,Q)=kappa`; it does not permit independent chart
arrays. When `q_i>1`, the source field remains
`C(x,y)=C(t_i^q_i,y)`, properly contained in the cover field
`C(t_i,y)=C(u_i,c_i)`. In particular, chart regularity does not turn a cover
coordinate into a source coefficient.

## Admission-profile check of the first lower row

The reviewed necessary q>1 beta conditions allow, profile-wise, both unequal
charts

```text
(q_1,e_1,n_1,beta_1) = (2,1,3,t_1^2),
(q_2,e_2,n_2,beta_2) = (3,1,4,t_2^2).
```

For each, `b_e=0`, the interior support is nonempty, and the stabilizer gcd is
one (`gcd(2,3-2)=1`, `gcd(3,4-2)=1`). These are only profile-level witnesses,
not charts of a Keller source. They also fit the necessary common terminal
data `d=3`, `G=gcd(d,R)=3`, `R=3`, coprime `h=2,k=5`, with `p=dh=6`,
`s=dk=15`, and `rho=x^3`: the degree bounds are `q_i R <= n_i d` on both
charts.

For this data the fixed top coefficients are `f_6=alpha*x^6` and
`g_15=gamma*x^15`. The beta-bearing terms in the first lower rows have degrees

```text
deg_t1(beta_1*rho(t_1^2)^h)=14 <= n_1*p=18,
deg_t2(beta_2*rho(t_2^3)^h)=20 <= n_2*p=24,
deg_t1(beta_1*rho(t_1^2)^k)=32 <= n_1*s=45,
deg_t2(beta_2*rho(t_2^3)^k)=47 <= n_2*s=60.
```

Consequently their projections above the respective allowed H degrees vanish.
The shared first-lower-row coefficients can be set to zero on the active tail
and meet both rows; there is no forced active-index mismatch in either output.
This refutes only the proposed inference from the named necessary beta and
terminal-profile restrictions to a first-row mismatch. The complete lower
rows and exact-J towers may still reject these data, and no actual source pair
has been constructed.

## Remaining obstruction

Stacking every H row and D_m row is now an exact finite system on the unchanged
source coefficients. No argument here proves that actual admission plus the
full system forces a nonzero difference at some shared active index, nor that
the system is inconsistent by another route. Conversely, profile-level
compatibility and first-row solvability do not prove a polynomial Keller pair
or source-ring membership. The next decisive step is to eliminate the common
finite `f_j,g_j` arrays from the full H/D_m system under actual admission, or
give a uniform mechanism forcing an active cross-chart equation to fail while
preserving exact nonzero Jacobian and termination.

**Boundary:** conditional on at least two actually admitted unequal-q charts
for one source. No singleton conclusion, chart-admission theorem, W16 result,
or JC2 result follows. Fresh independent review is required before any
promotion.

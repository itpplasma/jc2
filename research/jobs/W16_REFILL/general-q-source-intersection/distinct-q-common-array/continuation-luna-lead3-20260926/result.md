# Second lower-row cross-chart test on the same source pair

26 September 2026. **Disposition: narrowed discriminator; source-global
incompatibility remains open.** This tests the first row below the existing
diagonal first-row image condition. It keeps one unchanged source pair and is
conditional on two or more actual admitted charts with unequal q values, allowing q_i=1.

## Exact second-row comparison

Fix the unchanged source polynomial

```text
P(x,y)=sum_(j=0)^p f_j(x)y^j,   f_p=alpha*rho^h,
```
and every actual chart `i` with its own `q_i>=1`, `n_i=q_i+e_i`, and complete
`beta_i`. The source coefficients `f_j` are common; chart variables are never
identified. Define the aggregated coefficient convolution

```text
M_i(g;r,a) = sum_(b,k: q_i*b+k=n_i*r+q_i*a)
                 [x^b]g(x) * [t_i^k] beta_i(t_i)^r.
T_(i,ell) = n_i*ell/q_i.
```

All coincident exponents are summed in `M_i`. From the exact membership row
`H_(i,ell,P)` the coefficient at exponent
`n_i*(p-ell)+q_i*a` is the common source coefficient `[x^a]f_ell`
plus the contributions with `j>ell`. For `ell=p-2`, vanishing of every
coefficient above the allowed degree therefore forces, whenever
`a>T_(i,p-2)`,

```text
f_(p-2,a) -(p-1) M_i(f_(p-1);1,a)
               + binom(p,2) M_i(f_p;2,a) = 0.       (R_i,a)
```
Here `f_(p-1,a)=[x^a]f_(p-1)` and similarly for `f_(p-2,a)`. If both
actual charts are active at `a`, the one shared coefficient `f_(p-2,a)` must
satisfy the second-order diagonal condition

```text
(p-1) (M_i(f_(p-1);1,a)-M_j(f_(p-1);1,a))
 = binom(p,2) (M_i(f_p;2,a)-M_j(f_p;2,a)).        (R_ij,a)
```
This is beyond the first lower-row condition: it couples the already shared
`f_(p-1)` array to the *square* of each actual beta profile and to the fixed
top coefficient `alpha*rho^h`. The same construction for `Q`, of y-degree
`s`, gives its own `R_ij,a` with its unchanged Q coefficients and top
coefficient `gamma*rho^k`; it cannot use P's lower coefficients.

The source Jacobian independently forces the next source row

```text
(s-1) a'(x) B(x) + s A'(x) b(x)
 - p a(x) B'(x) - (p-1) A(x) b'(x) = 0,
```
where `a=alpha*rho^h`, `A=f_(p-1)`, `b=gamma*rho^k`, and `B` is Q's
`y^(s-1)` coefficient. This identity links the two shared source arrays; it
must be imposed together with every `R_ij,a`, the complete `H_(i,ell,P)` and
`H_(i,ell,Q)` degree bounds for all `ell`, and each actual chart's full
Jacobian coefficient tower. In particular, in the actual chart pullbacks
`P_hat_i=sum A_(i,l)(u_i)c_i^l`, `Q_hat_i=sum B_(i,l)(u_i)c_i^l`, all
rows are retained:

```text
sum_(l+m=r+1) (m A_(i,l)' B_(i,m) - l A_(i,l) B_(i,m)')
 = -q_i*kappa*u_i^(e_i-1)  for r=0,
 = 0                              for every r>=1.
```
Both endpoint membership rows `ell=0,p` (and `ell=0,s` for Q) remain in
the complete H systems. The chart identity is the pullback of the same source
`J_(x,y)(P,Q)=kappa!=0`; it does not license replacing source coefficients
with independent cover coefficients. Whenever q_i>1, retain
`C(w_i^q_i,y) subset C(w_i,y)`; q_i=1 charts have no such strict field extension.

## Exact limitation and falsifier

`R_ij,a` is a necessary same-source second-row test only when both charts are
active at that source index. It may be vacuous, and the exact source admission
conditions presently give restrictions such as `b_(i,e_i)=0`, a nonzero
interior beta coefficient, and the stabilizer gcd condition, but they do not
prove that `R_ij,a` fails for an active index. Nor does the source lower
Jacobian row imply that failure: it relates P and Q coefficients but has not
been eliminated against the beta convolutions and all higher rows. I have not
proved that the actual admitted beta profiles force any nonzero discrepancy,
that the complete same-array system has no solution, or that it has a
compatible source pair. Profile-level beta examples are not actual source
witnesses.

The precise missing implication is: from *actual* admission of the two
unequal-q charts for the same P,Q, their complete beta profiles, the common
top data, all `H` rows, the source lower-Jacobian row, and both full chart
Jacobian towers, prove inconsistency (for example, force failure of some
active `R_ij,a` after solving the shared coefficients), or produce one full
finite source pair satisfying them. A hostile falsifier to any proposed
universal mismatch is an actual source pair with both admitted charts and
common P,Q arrays satisfying every endpoint, H row, and determinant row;
independently chosen chart arrays or formal beta tuples do not falsify or
prove source admission.

This advances only the `r>=2` branch of `W16_SCOPE_ASSEMBLY`: a reviewed
incompatibility theorem here could exclude a hypothetical source with at least
two actual missing primes and thereby contribute that branch to the
`W16_INTEGRALITY AND W16_SCOPE_ASSEMBLY` obligation. It says nothing about the
singleton branch and supplies no literal-`R` integral reciprocal. It therefore
closes neither W16 consumer. The next falsifier is to solve (or exclude) the
active second-row system `R_ij,a` after substituting the first-row shared
coefficients and the source lower-Jacobian identity, while retaining the
complete H and determinant towers on the unchanged pair.

**Independent coefficient oracle.** For a fixed chart and finite source
coefficients, direct sparse expansion of the defining `H_(i,p-2,P)` must give
`f_(p-2,a) -(p-1)M_i(f_(p-1);1,a)+binom(p,2)M_i(f_p;2,a)` at exponent
`n_i*2+q_i*a`. This separate expansion is the falsifier for the coefficient
identity; it checks algebra only, not actual chart admission or a source theorem.

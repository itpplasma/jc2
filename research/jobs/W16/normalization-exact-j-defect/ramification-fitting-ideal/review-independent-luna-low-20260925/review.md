# Independent Luna review

Disposition: **PASS WITH SCOPE**.

On the actual source open `X`, `Omega_{S/R}=0` by the Keller etale map, so
the Fitting ideal restricts to `O_X`. At each actual height-one prime
`M_i`, the tame characteristic-zero DVR different gives order `e_i-1`;
thus the divisorial reflexive hull is
`O_Y(-sum_i (e_i-1) M_i)`. Pullback to an admitted `T_i` has the same
height-one order because the chart-to-normalizer map is generically
unramified in the normal direction; the chart Jacobian computes the Fitting
ideal on the smooth chart. On the common Kummer chart `u_i=t^{r_i}` adds
the `r_i-1` Kummer different, giving `r_i(e_i-1)+(r_i-1)=r_i e_i-1`.
The result correctly does not infer point-local Fitting minors at `g_i>1`
from the chart Jacobian; these depend on the actual invariant germs. The
retained divisor `x=0` contributes no Fitting divisor; its apparent
`z^(L-1)` term comes only from the Kummer cover.

The effective-boundary claim is valid. If a nonzero effective combination
`D=sum_i a_i M_i` were principal, choose `f` with `div_A(f)=D`. Normality
and the intersection of height-one DVRs give `f in A subset S`. On `X`,
`div(f)|_X=0`; hence `f` is a unit of `C[x,y]`, a nonzero constant, which
contradicts `D != 0`. Thus `sum_i(e_i-1)[M_i]` is nonzero and the Fitting
divisorial hull is nonprincipal. This is only a class-group restriction,
not a numeric relation or W16 contradiction. The argument that
`D_ram != 0` when the generic degree exceeds one uses the reviewed
nonprincipal boundary ideal and finite-normalization no-unramified-cover
result; etaleness on `X` puts ramification among the actual missing primes.

Closest controls checked include the source-open ideal, derivation-boundary
lattice, all-chart normalization, common-frame/Kummer, and quotient-point
Jacobian results. No invalid mathematical bridge was found under the stated
conditional hypotheses.

Freeze audit: the base equals `HEAD` at `a49fa8585de6c2513b23cbd4e6d954533e34fe73`.
The result, patch, dispatch, and 25 of 26 listed input digests match. The
remaining current-worktree mismatch is `docs/proof-graph.yaml`; its frozen
digest matches the base blob, and the file changed later during integration.
This provenance drift does not affect the result's premises.

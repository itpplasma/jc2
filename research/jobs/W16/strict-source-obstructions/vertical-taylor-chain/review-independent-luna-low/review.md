# Independent review: full vertical Taylor chain

Status: **PASS WITH SCOPE**

Audited `research/jobs/W16/strict-source-obstructions/vertical-taylor-chain/result.md` (SHA-256 `c9047ae20403bf754dac2b235a28157256b4be25943365094e59e2bea6534293`) against its stated frozen assumptions. The all-order Jacobian elimination, first free formal datum, leading multiplicity check, finite termination range, and translated literal membership equations are correct. No full polynomial pair is constructed or excluded.

## Coefficient recurrence and both orientations

For `P=sum_i U_i(t)x^i`, `Q=sum_j V_j(t)x^j`, the coefficient of `x^n` in `P_x Q_t-P_t Q_x` is exactly

```text
sum_(i+j=n+1) (i U_i V_j' - j U_i' V_j).
```

With `U_0=0`, `V_0=ct+e`, the only term involving `U_(n+1)` is `(n+1)c U_(n+1)`; the `j=0` second summand is zero. Solving gives (R_n), including the `n=0` value `U_1=kappa/c`. Since division is only by the nonzero scalar `(n+1)c`, induction gives polynomial `U_i(t)` for every polynomial sequence `V_1,V_2,...`; conversely each formal solution is recovered uniquely. The displayed `U_2,U_3` agree on direct expansion. In particular `V_1=Q_s(a,t)` is the first unconstrained datum of the formal chain; the transverse equation fixes `P_s(a,t)` and does not set `V_1` to zero.

When `Q(a,t)=0`, order the pair as `(Q,P)`. Its Jacobian is `-kappa`, so applying the same argument gives first coefficient `-kappa/c`; the free first datum is now `P_s(a,t)`. This is the correct sign and requires no assumption on the sign of `kappa`. The inverse-series description is also consistent: `Q_t(0,t)=c` permits formal inversion in `C[v][[x]]`, and `F_x=J(Q,P)T_v` (or `J(P,Q)T_v` in the first orientation) yields the stated integral formula with the corresponding signed constant.

## Leading forms and first compatibility

Expanding the prescribed leading coefficient in powers of `x=s-a` gives precisely the coefficient conditions (L). Since the leading coefficient of `Q` has `x`-order `km>=2`, `[t^q]V_1=0`. Taking `[t^p]` in `U_2=-kappa V_1'/(2c^2)` gives the factor `p+1` and the stated value of `[t^(p+1)]V_1` when `hm=2`, and zero when `hm>2`. Under the packet hypotheses, `hm=2` forces `h=2,m=1`; coprimality then gives `k>=3`, so for `d>=3`, `q=dk>=p+2`. Thus this datum is not forbidden by the degree bound on `V_1`. The symmetric orientation follows by the same ordered-pair swap. The packet correctly leaves later leading rows unresolved.

## Polynomial cutoff and membership equations

The cited top-to-bottom argument from the literal rows is valid. At row `j=p`, `H^P_p=u^(3p)a_p(1/u)` gives `deg_s a_p<=3p`. Descending in `j`, contributions from already bounded `a_ell`, `ell>j`, have no powers below `u^(j-p)`. The `ell=j` summand therefore must also have no power below that threshold, giving `3j-deg_s(a_j)>=j-p`, or `deg_s(a_j)<=p+2j`. Hence `deg_s P<=3p`; similarly `deg_s Q<=3q`.

Set `M=3p`, `L=3q`. Every polynomial pair in the stated bounds has `V_j=0` for `j>L`, `deg_t V_j<=q`, and `U_i=0` for `i>M`, `deg_t U_i<=p`. The recurrence plus (END) is sufficient as well as necessary: once `U_i=0` for `i>M` through `i=M+L`, each subsequent recurrence row pairs only such zero `U_i` with a potentially nonzero `V_j` (`j<=L`), so all later `U_i` vanish. The required rows through `M+L` therefore give the exact finite termination test for this fixed `(p,q)`; they are not a uniform cutoff as degrees vary.

For membership, substitute `s=1/u` and `x=s-a` into the original fixed-chart expression. In a coefficient `U_(n,ell)(s-a)^n`, the coefficient of `u^(-r)` after multiplication by `u^(2ell+j)` uses the binomial index `2ell+j+r`; this gives exactly (H_U), including its sign, binomial coefficient, and lower summation limit. The same derivation gives (H_V). Thus the equations retain the marked chart coordinate `s`; replacing it by `x` in the chart formula would not be valid. They are equivalent to all negative-power coefficients vanishing in every membership row, not merely a finite prefix.

## Scope

The packet correctly treats the recurrence as a formal parametrization and (END), (L), the two membership systems, and the power cancellation as coupled constraints on one finite array. It does not claim that formal local data extend to a same-source polynomial pair. It also does not claim that the finite system has a solution or is inconsistent. No W16 exclusion, chart transfer, or JC2 conclusion follows. The exact remaining gap is solving or contradicting those same-array conditions for the residual `G>=3` family.

No first invalid bridge was found within this scope. The optional `proof_context.py job` lookup could not complete because a concurrent edit has left `docs/queue/w16.yaml` unparsable; the initial status query succeeded, and no shared state was modified for this review.

# q=2 pure-beta: full-array recurrence block

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Scope: one unchanged
source pair `P=sum_{r=0}^p p_{p-r}(X)Y^(p-r)`,
`Q=sum_{t=0}^s q_{s-t}(X)Y^(s-t)` in the admitted pure-beta q=2, e=1
chart. Assume `J(P,Q)=kappa in C*`, the actual chart/source fields remain
distinct, all actual primes/endpoints are retained, and every chart membership
row `W_nu` from `result.md` is imposed on these same coefficient arrays.
No source-wide chart claim is made.

For every `m=0,...,p+s-1`, the coefficient of `Y^(p+s-1-m)` in the
source Jacobian is exactly

```text
J_m := sum_{r+t=m} ((s-t) p'_(p-r) q_(s-t)
                    - (p-r) p_(p-r) q'_(s-t)) .
```

The sum uses `0<=r<=p`, `0<=t<=s`; terms outside the coefficient ranges are
absent. Since the Jacobian is the constant `kappa`, `J_m=0` for
`0<=m<=p+s-2`, while `J_(p+s-1)=kappa`. In particular `J_1` and `J_2`
recover the top and second-subleading zero rows already recorded in
`next-test.md`. This formula supplies every later same-array Jacobian row
without a leading-form substitution. The membership side remains the full
family `W_nu: (z+1)^ceil(nu/2) | C_(nu,F)(z)` for each positive `nu`, applied
to its actual full coefficient combination; these are simultaneous constraints
on the same `p_j,q_j`, not independent choices of a new polynomial at each
`m` or `nu`.

Named discriminator: eliminate the successive lower coefficient pairs from
`J_2,J_3,...` modulo all `W_nu`, and show either that a nonzero `kappa` is
impossible or that the arrays reduce to the Fermat/stable-curve coefficient
family. This would close the full-array interface. I cannot certify that
elimination: the available derivation states the `W_nu` divisibility orders
but gives no explicit `C_(nu,F)` coefficient maps in this capsule, and the
prior one-weight control only satisfies membership plus the first three
Jacobian rows. Setting `A=B=C=D=0` is therefore a hostile falsifier of any
claim based only on `J_0,J_1,J_2` and membership, but is not a falsifier of the
full system: later rows and the Keller constant can still fail.

Outcome: precise block. The exact all-row recurrence is now explicit, but no
coefficient-array solution or obstruction follows from it without expanding
the actual `W_nu` maps and solving their joint system. Exceptions: no field
classification, no stable curve, no Keller-pair realization, and no
source-wide coverage. Remaining suffix: expand the actual membership maps,
then eliminate or construct arrays satisfying every `J_m` and `W_nu` on the
same source pair; preserve `K_source` versus `K_cover`, all primes/endpoints,
and the source/cover coefficient distinction.

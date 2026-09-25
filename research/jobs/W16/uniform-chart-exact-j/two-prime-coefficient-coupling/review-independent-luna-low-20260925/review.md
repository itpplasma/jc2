# Independent audit: W16 two-prime coefficient coupling

25 September 2026. Independent algebraic audit of the frozen coefficient
narrowing only. No candidate or authoritative-state edits.

## VERDICT

**VERDICT: PASS WITH SCOPE.** The stated membership formulas, common leading
factor, top-row and off-residue bounds, and common-field Jacobian consistency
identity are correct. The theorem is conditional on the reviewed actual-prime
admissions and common source frame, and it proves no exclusion of the Keller
pair.

## REVIEWED SCOPE

One unchanged source pair `P,Q` in the common linear source frame, with all
actual chart membership conditions imposed in the common Kummer field. The
audit covers the all-ell coefficient formula, the leading coefficient
identity and factorization, the top and next-row degree deductions for every
`q_i`, zero beta residue components, constant `rho`, and the interpretation
of the displayed common-field Jacobian product.

## FIRST BAD BRIDGE

None within the stated conditional scope. The candidate correctly identifies
its first remaining mathematical gap: it does not eliminate the full stacked
membership rows together with the remaining exact-J coefficient equations.

## EVIDENCE

For each `i`, use the embedding `x=w_i^q_i`,
`y=w_i^(-n_i)(c_i-beta_i(w_i))`. If
`F(X,Y)=sum_j f_j(X)Y^j`, binomial expansion gives

```text
F(w_i^q_i,w_i^(-n_i)(c_i-beta_i))
 = sum_ell c_i^ell * w_i^(-n_i D) * H_(i,ell,F)(w_i).
```

The coefficients of powers of `c_i` are unique. Since each `H` is a
polynomial in `w_i`, its product with `w_i^(-n_i D)` lies in
`C[w_i^(-1)]` exactly when `deg_w H<=n_i D` (with zero degree `-infinity`).
This proves both directions of the all-ell membership criterion, including
`q_i=1`. In the common field, `w_i=z^(L/q_i)` and
`w_i^q_i=z^L=x`; hence every row uses the same original coefficients
`f_j(z^L)`. No coefficient array is independently chosen for another
prime, and this is a substitution into the full field, not an identification
of a `q_i>1` chart field with the source field.

A degree-zero output has pullback `f_0(w_i^q_i)`. If it belongs to both
`C[w_i]` and `C[w_i^(-1)]`, it is constant; that output makes the source
Jacobian zero. Thus `p,q>0`. Writing the leading `Y`-coefficients as
`a_p(X),b_q(X)`, the `Y^(p+q-1)` coefficient of the source Jacobian is
`q*a_p'*b_q-p*a_p*b_q'`; lower `Y` terms cannot contribute at that degree.
It vanishes because the Jacobian is constant and `p+q-1>0`. Therefore
`a_p^q/b_q^p` is a nonzero constant. With `p=d*h`, `q=d*k` and
`gcd(h,k)=1`, factor valuations in the UFD `C[X]` show that each linear
factor has multiplicity divisible by `h` in `a_p` and by `k` in `b_q`,
with a common polynomial `rho`; scalar factors are absorbed into `alpha` and
`gamma`. Thus `a_p=alpha*rho^h`, `b_q=gamma*rho^k` as claimed.

For the top row, `H_(i,D,F)=f_D(w_i^q_i)`. When `f_D` is nonzero its degree
is exactly `q_i*deg_X(f_D)`, so the membership ceiling gives
`q_i*deg_X(f_D)<=n_i*D`. For the next row, the two terms are
`w_i^(n_i) f_(D-1)(w_i^q_i)` and
`-D beta_i(w_i) f_D(w_i^q_i)`. The first is supported in residue
`n_i mod q_i`. Each residue component of the second is supported in its own
residue class, so a component with `r != n_i mod q_i` cannot cancel with
any other term. If that beta component and `f_D` are nonzero, their product
has degree exactly `deg(beta_(i,r))+q_i*deg_X(f_D)`; the full row ceiling
therefore bounds it by `n_i D`. Applying this to `a_p` and `b_q` gives the
two displayed off-residue inequalities.

For `q_i=1`, all exponents have the sole residue class `0=n_i mod 1`, so
there are no off-residue components and no such inequality is asserted.
A zero beta component is omitted and yields no inequality; if `f_D` is
nonzero, a nonzero component has the exact product degree used above. If
`rho` is constant, the bounds reduce to the allowed degree ceiling on each
nonzero beta component; they do not force a contradiction. The top-row
bounds also hold with degree zero for constant `rho`.

Finally, the chain rule gives
`Jac_(z,y)(u_i,c_i)=-lambda_i*z^(lambda_i(n_i-1)-1)` and
`Jac_(u_i,c_i)(P_i,Q_i)=-q_i*kappa*z^(-lambda_i(e_i-1))`.
Their product is `L*kappa*z^(L-1)` because `n_i-e_i=q_i` and
`lambda_i q_i=L`. This is forced by the same source pair and is a
consistency identity; it introduces no new constraint on chart parameters.
The result correctly makes its claim conditional on the previously reviewed
actual-prime chart admissions and common frame.

## REPLACEMENT ARGUMENT

None needed.

## CONDITIONAL SUFFIX THAT SURVIVES

All displayed coefficient and degree consequences survive under the stated
admission/common-frame hypotheses. The simultaneous rows genuinely constrain
one common `rho`; they can remain consistent when `rho` is constant and hence
do not alone exclude the pair.

## UNNECESSARY DEPENDENCIES

No resultant, presentation-syzygy, Kummer-character, or transformed
Jacobian machinery is needed to prove these degree deductions beyond the
source exact-J identity and the exact membership rows. The cited controls are
relevant only to the stated non-claims and route context.

## NON-CLAIMS

No solution or nonexistence result for the complete stacked row system; no
actual pair constructed or excluded; no literal-ring integrality; no
promotion of W16 or JC2. The common-field Jacobian identity is not an
additional chart-parameter equation.

## REOPENING CONDITION

Reopen if a counterexample satisfies the admitted source hypotheses and all
membership rows but violates one of the derived degree bounds, or if a new
argument eliminates the complete same-pair coefficient system. Any changed
admission or common-frame hypothesis also requires a fresh scope check.

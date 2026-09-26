# All-lower-row criterion boundary

26 September 2026. **Precise block; no new criterion.** The dispatched task
requires a concrete all-lower-row criterion on one unchanged pair, with exact
constant nonzero source Jacobian and literal membership in both charts, tested
against the complete arbitrary-jet control. No such invariant is derived
here, so there is no new mathematical claim to test under the exact-J
hypothesis. This packet records the exact missing bridge and the first
failure of the strongest prefix-only substitutes, without promoting W16.

## Missing all-degree invariant

In the selected carrier, set `I=C[s,t] intersect C[u,c]`,
`u=s^(-1)`, `c=s^3*t+s`, and let `R=C[P,Q]`. The needed statement must
couple, on this one fixed pair:

```text
P,Q in I;
J_(s,t)(P,Q)=kappa in C*, exactly;
Phi(s,P,Q)=sum_i d_i(P,Q)*s^i=0, with the complete coefficient tail;
the complete source and chart power, Jacobian, and endpoint rows.
```

It must yield a global consequence that distinguishes actual exact-J pairs
from controls while retaining both chart memberships. The available
coefficient recurrences are identities, but provide no nontrivial bound or
syzygy on the complete `d_i` tail from the full equation `J=kappa`. The
missing invariant is therefore an all-degree relation among that tail, the
exact determinant, and the two-chart intersection on the same pair. A finite
order truncation, independent choice of jets at successive orders, or
finite-generation assumption over `R` does not supply it.

## First falsifier for weakened criteria

The independently reviewed arbitrary-jet family in
`research/jobs/W16/all-row-algebra/resultant-integrality/result.md`,
section “Exact arbitrary-jet control of every bounded prefix,” is

```text
k=1+s^2*t, v(k)=k^2*(k-1), a=-4/27,
S_m(k)=(3k+1)/4 * sum_(r=0)^(m-1)(v(k)/a)^r,
P_m=(s^3*t+s)(3s^2*t+1), Q_m=t*S_m(k), m>=2.
```

It lies in literal `I`, has retained boundary map `(P_m,Q_m)|_(s=0)=(0,t)`,
and its exact determinant is

```text
J_(s,t)(P_m,Q_m)=1-(m+1)*(v(1+s^2*t)/a)^m.
```

The determinant is nonconstant, with its first deviation from `1` at
`s`-order `2m`. For `D=3m-1`, the primitive eliminant coefficients satisfy
`d_i(0,Y)=0` for `i<D`, while `d_D(0,Y)` is a nonzero constant. Thus the
control falsifies every fixed finite prefix of determinant rows together
with retained-curve tests through `d_i`, and first escapes those two simplified
tests at rows `2m` and `D`, respectively. These are falsifiers of truncated
proposals only: because `J` is not exactly constant, the family does not
falsify a proposed criterion that genuinely uses the full exact-J equation.

The one-step common-filtration proposal has a separate reviewed falsifier:
`P_N=x2^N+x0`, `Q_N=x2^N+x1` in the 25 September capsule have coincident
principal symbols but nonconstant exact Jacobian, with unbounded cancellation
gap. It does not test an all-lower-row invariant either.

## Disposition

Precise block: the first missing bridge is a global implication from the
complete same-pair system, especially `J_(s,t)(P,Q)=kappa != 0`, to a
restriction on the entire eliminant/coefficient tail or a contradiction.
The arbitrary-jet control proves that no bounded prefix can replace that
bridge; its first exact determinant discrepancy is row `2m`, and its first
retained-curve coefficient discrepancy is `D=3m-1`. No further finite prefix
is proposed. Chart admission, other carriers, and W16 status are untouched.

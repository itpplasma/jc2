# Selected delta-one profile exhaustion

26 September 2026. Conditional assembly for `W16_INTEGRALITY`, frozen at
base `da0d187541b33bd1bb76cbef7d55369e29ca22f3`. This consumes the exact
selected carrier `q_chart=1,n=3,beta=s,delta=1`, with one unchanged finite
pair `P,Q in I=C[s,t] intersect C[u,chi]`, `J(P,Q)=kappa!=0`, coprime
`h,k>=2`, and its complete `R`, `E`, and chart-membership (`H`) rows.
It does not assert chart admission for an arbitrary source pair.

## Row audit

The reviewed ODE classification gives, subject to `d*nu_i=2*m_i` at every
root, exactly the ten table rows below. Degree two and forbidden
multiplicity-two residues are absent by that classification; the `[4,1,1]`
root symmetry is part of its hypotheses. Source gcd and odd-`d` restrictions
can narrow these rows but cannot add one. Every exclusion below applies to
the same `P,Q` that produced its ODE data and exact arrays; no row is inferred
from queue state or assembled from unrelated witnesses.

| ODE row | Consumed input and audit disposition |
|---|---|
| Constant `S` | Independent review of the all-degree constant-slope square-profile proof passes. Its polynomial coordinate change is made from the same source field, and it retains the original high `t`-degree hypotheses. |
| Degree one | Local-unit review passes: apply its simple-root theorem at the unique root. The exact orders force `d=2m`, and the local leading coefficient ratio cancels to the same `lambda`. |
| `[3]` | Cubic source-compression review and separate equilibrium/termination review both pass with scope. The field is derived from the same full identity; its chart restrictions come from the same actual `P,Q`; the complete eigenfunction equation has a nonterminating coefficient chain. |
| `[4]` | Independent square-quartic review passes. It treats both `b0!=0` and `b0=0` equilibrium strata and the full polynomial eigenfunction obstruction; the known corrected-`J2` finite-prefix defect is outside this proof. |
| `[3,1]` | Local-unit review passes at the simple root, not the triple root. It retains the same finite arrays, `kappa`, endpoints, and canceled `lambda`. |
| `[5]` | Independent quintic-root review and lead synthesis pass uniformly for even `d>=6` and coprime `h,k>=2`; endpoint membership, invariant-line case, and all root-count cases are retained. Translation about the marked root does not translate the chart carrier. |
| `[6]` | Constant-field review reduces this same source pair to the normalized sextic field with weights `{2,3}`; the separate reviewed eigenpair result excludes two polynomial eigenfunctions with nonzero Jacobian there. The conditional chain is same-pair, not a splice of different pairs. |
| `[5,1]` | Local-unit review passes at the simple root; no pure-power coefficient transfer is used. |
| `[3,3]` | All-weight review passes conditional on actual chart admission, after the explicit coordinate repair below. It handles all four field-degree strata, including exceptional eliminant factors, and uses rationality of `hk/(h+k)^2` only as a characteristic-zero parameter fact. |
| `[4,1,1]` | Local-unit review passes at either simple root. ODE symmetry is retained; the theorem needs only the exact simple-root local orders. |

For `[3,3]`, use the repaired coordinate relation
`(s_old,t_old)=(m+ell*x,T/ell^2)` and new coordinates `(x,T)`. This is
the scaling for which the normalized cubic coefficient is `A6*ell^3`.
The review's endpoint argument concerns an actual source line and the same
Keller map; it does not re-admit a chart after normalization.

## Conditional theorem and boundary

Assume one selected-profile pair satisfies the reviewed strict source
hypotheses and full same-pair identities. Its ODE polynomial has degree at
most six and therefore occupies one of the ten rows. The row audit excludes
each case under its stated source and divisibility conditions, a contradiction.
Thus, if the listed reviewed inputs are accepted at their exact scopes, no
pair exists in the selected `q_chart=1,n=3,beta=s,delta=1` profile.

The receipts were checked for scope and input continuity. The four new
capsule reviews are frozen to base `4d967f008699ed1548b17e5db8da5bc41682c136`;
the all-weight result explicitly records the repaired scaling and its
35 symbolic checks as corroboration, not as proof. The constant/quartic
review records `PASS WITH SCOPE`; the sextic continuation is conditional on
the separate same-pair source-field reduction; the quintic review is
uniform at its stated range. A recorded verifier PASS is not treated as
independent mathematical acceptance.

This excludes no other `q=1` chart parameters, higher delay, or `q>1`, and
supplies no universal chart-admission theorem, literal-`C[P,Q]`
integrality producer, W16 closure, or JC2 result. Those remain separate open
claims.

## Freeze

No shared state, parent status, or promotion was changed. No commit or push.

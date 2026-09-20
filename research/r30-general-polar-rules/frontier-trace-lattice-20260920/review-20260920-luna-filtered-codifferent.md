# Independent Luna Max review — filtered trace lattice

## Verdict

`FAIL WITH SCOPE`.

Frozen against `main@fa57104e89ad58c21442a4ee508a5bc07aa7eed5`.

Input:

- `01-filtered-codifferent-author.md` (`sha256=15126352cb1b3c5c0a7d5dd9aef428b105d113959b105b8c13d678223ceb9330`)

The finite-DVR identities are correct:

```text
M_d^+ = pi^d S^vee
M_d^- = pi^(-d) S^vee
length_R(S^vee/S) = sum_i f_i d_i
rank_R(S) = sum_i e_i f_i
```

The proposed source-to-normalization contraction is not established and is
false under the stated general hypotheses. For `R=C[[u]]`, `S=C[[t]]`,
`u=t^2`, the lifted `D=partial_u` has `D(t)=1/(2t)` and
`D(t^-1)=-1/(2t^3)`, so the claimed strict filtered contraction fails.

The first unsupported bridges are the reversed integrality inference from
normality of `C[x,y]` to inclusion of the finite normalization, and the
unproved implication
`J(P,Q)=1 => D_U(M_d),D_V(M_d) subseteq M_(d+1)`. The trace differentiation
identity contains the uncontrolled term `Tr(z D s)`. The localized
Jacobian-one control also has a genuine trace pole. No trace regularity,
missing-branch exclusion or JC2 conclusion follows; retain only the corrected
finite-DVR adapter.

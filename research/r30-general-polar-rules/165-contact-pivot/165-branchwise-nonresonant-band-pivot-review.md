# Independent review: branchwise nonresonant Euler-band pivot

20 September 2026. **PASS WITH SCOPE.** This is a fresh audit of the
branchwise first-variation note and its exact checker. It does not edit
`PLAN.md`, the proof graph, the route ledger, or any frozen registry.

## Frozen inputs

The author packet is frozen at

    main@d0dd6f81c03929b2c981ab91b2f143246f9a3eb0

| input | SHA-256 |
|---|---|
| `165-branchwise-nonresonant-band-pivot.md` | `4b3160b99e2aa2fe1f7f3c27945c4b4a51d2382251937c43202ef194fdfbb682` |
| `check_branchwise_nonresonant_band_pivot.py` | `7b511529e0854ebc1ec42036cae66d233ccdc456f77cde8e956c237242359e06` |

The checkout also contained unrelated concurrent untracked review
directories `165-ramified-cycle-review/` and `165-nonmonic-heavy-review/`;
they were not used as inputs and were preserved.

## Replay

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/165-contact-pivot/check_branchwise_nonresonant_band_pivot.py

Output:

    PASS branchwise nonresonant Euler-band pivot
    cases=450 resonant=15 root_jet=15

The checker uses exact SymPy arithmetic. It verifies the coefficient at
`tau^(n*k)`, the next coefficient, the zero coefficient at `k=M`, and the
first-root-jet shift when `R(alpha)=0`. This is a behavioral identity check,
not a proof of branch existence or global contact capacity.

## Mathematical audit

Write

    Psi_epsilon = Psi + epsilon*s^k R(v),
    F_epsilon = partial_v Psi_epsilon,
    G_epsilon = M Psi_epsilon - s partial_s Psi_epsilon,

and assume the displayed normalized branch lift
`s=tau^n`, `v=v_epsilon(tau)` actually exists to first order. Along the
unperturbed branch, `Psi_v=0`, so differentiating the branch value gives

    dot(phi)(tau)
      = tau^(n*k) R(v(tau)).

The branch-motion term is exactly `Psi_v dot(v)` and vanishes. Along the
lifted critical branch, `F_epsilon=0`, so the chain rule gives

    s partial_s Psi_epsilon = (tau/n) partial_tau phi_epsilon,

and hence the Euler restriction

    g_epsilon = M phi_epsilon - (tau/n) phi_epsilon'.

If `R(v(tau))=R(alpha)+O(tau)` with `R(alpha) != 0`, the coefficient of
`tau^(n*k)` in the first variation is exactly

    (M-k) R(alpha).

Thus division by `M-k` is legal on this stated generic stratum. At `k=M`
the coefficient vanishes identically; the packet correctly marks this as a
resonant stratum rather than dividing by zero.

If `R(alpha)=0`, the first nonzero jet of `R(v(tau))` must be retained. For
example, if its first order is `tau^ell`, the coefficient is proportional to
`M-k-ell/n`, so a further branch-jet resonance can occur. The note does not
call that a generic scalar pivot; its failure-boundary instruction is the
correct treatment.

No hidden derivative of the branch lift was omitted: all such terms are
multiplied by the base equation `Psi_v=0`. Nonuniqueness of the lift is
irrelevant once a lift exists. The assumption is nevertheless essential;
branch splitting, a change of ramification index, or an omitted normalized
branch is outside this lemma and cannot be repaired by the coefficient
identity alone.

## Scope and first unsupported bridge

**VERDICT: PASS WITH SCOPE.** The first-variation identity, Euler restriction,
generic pivot coefficient, resonance case, and root-jet caveat are correct
under the formal branch-lift hypotheses. The exact checker agrees with the
written identities on its declared grid.

**FIRST UNSUPPORTED BRIDGE:**

    branchwise nonresonant pivots
      -> full-rank contact/Hermite system
      -> exclusion of every global polar-budget survivor.

The note explicitly does not prove that bridge. It also does not prove that
all branches admit the chosen first-order lift, that branch splittings are
covered by one normalization, or that later native bands do not feed back
into the pivot. Those are genuine separate strata, not algebraic details to
be removed by the generic divisor `M-k`.

## Nonclaims and reopening condition

This packet does not establish a contact-capacity theorem, a source adapter,
an all-branch rank theorem, a global polar-budget contradiction, or JC2. It
is safe to use as a local diagonal entry in a Hermite/contact-staircase
calculation only after separately enumerating `k=M`, `R(alpha)=0`, first-jet
resonances, branch splitting, and omitted branches.

To promote a downstream use, provide a source-faithful branch-lift theorem
and an independent proof that the remaining confluent Hermite rows have the
claimed rank on every legal branch/root stratum.

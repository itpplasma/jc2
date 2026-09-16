# R9-03 controller integration proposal

This file proposes integration only. It does not edit shared dashboards, gates, proof graphs or existing proofs.

## Proposed node

```yaml
- id: r9-h9-boundary-all-normal-termination-author-proof
  status: AUTHOR-PROOF-review-required
  files:
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-boundary-theorem-consolidated-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-root-defect-switch-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-slope-boundary-gate-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-common-power-lift-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-all-normal-next-choice-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-downward-face-monotonicity-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-adapter-valuation-transport-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-adversarial-audit-20260915.md
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/check_r9_03_h9_boundaries.py
    - research/general-pq-carry-20260911/r9/03-h9-boundaries/r9-03-checker-results-20260915.md
  depends_on:
    - direct-h6-marked-laurent-atlas
    - direct-u1-marked-laurent-normal-form
    - direct-h9-source-face-theorem-and-cone-bound
  result: >-
    For every actual complete marked H6 Laurent pair, every selected-root
    sector Z<=0 switches inside the same top polynomial to a nonzero
    positive-defect root. For Z>0 every positive first-face normal,
    including slope <=1 and slope=1, has T>0. Every strict face has an
    unreduced polynomial common root Q and the complete source ODE gives
    either a positive lower-vertex successor or a positive nonzero-root
    successor. After the one-time root switch every strict transition
    decreases EW, while exact ramified adapters retain the complete Laurent
    tail, original polynomial marks, all deck/root multiplicities and source
    character. The finite process terminates at an actual complete entered
    source contact D>0,T>0,(m+n)D=T.
  boundary: >-
    This closes the R9-03 boundary-entry problem only. It does not exclude
    or collapse the terminal entered contact. The parallel R9-02 contact
    packet is currently OPEN. No universal H10 or JC2 conclusion follows
    from this node alone.
```

## Review targets

An independent reviewer should attack, in order:

1. `r9-03-root-defect-switch-20260915.md`: verify the P1 rational-function argument against the reviewed source theorem and H6's nonzero-root hypothesis.
2. `r9-03-common-power-lift-20260915.md`: independently derive the `mu_a` character and polynomial lift `q(v) -> Q(delta,t)`, including nonprimitive factors.
3. `r9-03-all-normal-next-choice-20260915.md`: rederive every local order of `Psi=V^D/h^T` at zero, nonzero roots and infinity.
4. `r9-03-boundary-theorem-consolidated-20260915.md`: verify contact slope, first-event existence with infinite lower Laurent tails, and both strict-decrease identities.
5. `r9-03-adapter-valuation-transport-20260915.md`: check the exact chain rule, ramified deck orbit and that no local regularity is substituted for original polynomial descent.
6. Replay `check_r9_03_h9_boundaries.py`; predictions were committed before the recorded run.

## Two failures already exposed by self-audit

Do not review an earlier draft as if these had not occurred:

- `r9-03-failed-finite-support-and-repair-20260915.md` retracts the false claim that a nonzero-root lift keeps literal finite support. The corrected theorem uses local finiteness above the positive contact threshold.
- `r9-03-slide-higher-row-repair-20260915.md` records the omitted higher-row discussion after a slide; `r9-03-downward-face-monotonicity-20260915.md` proves those rows cannot re-enter a downward sweep.

The consolidated theorem includes both repairs.

## Suggested R9-02 interface

R9-03 supplies to R9-02:

- the exact composite valuation/adapter chain `Phi` back to the original H6 pair;
- complete contact faces `H,K`;
- `D>0`, `T>0`, `(m+n)D=T`;
- exact nonzero source face `J(H,K)=C t^p`;
- all original inverse-polynomial/rectangle/face marks;
- zero strata, negative Laurent modes, repeated-root multiplicities;
- all H6/new ramification deck orbits without quotient;
- the original opposite-end record.

R9-02 must still prove its own contact exclusion or adapted-collapse exit; R9-03 does not assume that result.

## Persistence decision

**MISSION COMPLETE FOR R9-03; SEND TO INDEPENDENT REVIEW.** If review finds a defect, resume from the first failing lemma rather than weakening the terminal claim or silently restoring the old `theta>1`/`Z>0` hypotheses.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb

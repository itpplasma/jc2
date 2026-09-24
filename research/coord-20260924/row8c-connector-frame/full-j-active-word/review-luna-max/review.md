# Independent audit: full-J active-word consumer no-go

**VERDICT: PASS WITH SCOPE (`INDEPENDENT-PASS-WITH-SCOPE`).** I found no
unsupported bridge in the stated consumer no-go.

## Frozen inputs

- Candidate base: `1bf19dc05989d338dc28c557f72a7259b8966e86` (present).
- Candidate result SHA-256: `9ae9d651f3dc14095f90848ef4592e7574d7cab3720a830b76b69a1edceab9c4`.
- Candidate patch SHA-256: `575432376d079be115fdb7d247ac65e522d19e1a1e8725dd849dcdca6df6345c`.
- Candidate freeze SHA-256: `c1cfd80e8011f580c603e37c49137d007af9518289338fe22c72ef21fd43cb65`.
- `review-inputs.json` records the exact bytes of the result, patch, freeze,
  and all 17 dependencies named by the candidate freeze; every recorded
  dependency digest matched.
- I checked the patch in a disposable detached worktree at the pinned base,
  applied it, and obtained a reconstructed `result.md` with the recorded
  result digest. The disposable worktree was removed. The review-input
  manifest SHA-256 is
  `5e28322e8f09587f1b2361b0ea4814e8e33d91b0c835ce3a0f7b6a603599b44f`.

## Reviewed scope

The no-go concerns only whether a generic relative permutation module or
path-groupoid, without a selected connector class and its source action, can
replace the missing source-derived active-word relation in the frozen G18
frame. It does not say that arbitrary active connectors are trivial, that
the split carrier is impossible, or that row 8c, Q54, or JC2 is excluded.

**FIRST BAD BRIDGE: none within this scope.**

## Evidence

### What G18 specifies

G18 chooses a generic `X=P` fibre, basepoint, positive local meridians and
fibre access arcs `alpha_j`, and defines `gamma_j=alpha_j m_j alpha_j^{-1}`
for every nonvertical puncture. It separately retains based lassos for every
vertical component; the full family generates the full complement. Under
the complete active-projection gate, the source action kills the inactive
meridians and vertical lassos only after applying `rho`, leaving the active
fibre meridians transitive. This is supported by the frozen G18 result,
sections 1–2, and its independent review.

The only G18 mention of `tau_j` is conditional: if `alpha_j` is compared
with a separate component-tube connector to the same local meridian, the
displayed conjugation formula follows. The source does not select `j` or
give a common endpoint, tube, path, relative homotopy class, or lift. Thus
the formula is correct once `tau_j` is supplied; it does not specify a
source-marked `c_j`. For fixed endpoint, path classes form a
`pi_1(U,b)`-torsor, so endpoint data alone cannot determine the comparison.
The result properly caveats that precomposing by a loop illustrates the
missing relative class without asserting the new path remains an embedded
tube.

The projection-lasso review establishes only `rho(J_X)=1`; its normal
closure is therefore in `ker(rho)`. This permits action reduction of a
connector already shown to lie in that closure. It neither kills active
fibre meridians nor supplies membership for any `c_j`. The frozen braid
audit independently identifies the missing datum as the marked
full-divisor `P`-braid/van Kampen trace, including all active and inactive
punctures and their arcs. These source records support the candidate's
first-gap claim.

### Module and path-groupoid checks

For a specified word `g`, `D_A(g)=(rho(g)-I)|_E` is well-defined as a map
`E -> V` even when `E` is not invariant. It vanishes exactly when every
basis label in `A_*` is fixed. The telescoping identity in the result is
valid for the stated left-action convention. For a conjugated factor
`a gamma^epsilon a^{-1}`, its displacement summand is zero exactly when
`rho(gamma)^epsilon` fixes `rho(a)^{-1}(A_*)` pointwise. Those factorwise
conditions suffice for whole-word fixing but are not necessary, because
different summands can cancel. This is a diagnostic for a specified word;
it cannot select `[tau_j]`, identify a word for `c_j`, or supply the missing
source relation. A path-groupoid likewise transports sheets along an actual
path class; it does not choose the missing relative class.

### Six-sheet hostile control

The cited control has `S={1,2,3}`, `T={4,5,6}`, `n=(4 5 6)` fixing `S`,
and `c=(1 4)(2 5)(3 6)` with `c n c^{-1}=(1 2 3)` moving `S`. Its
peripheral relation and transitive action coexist with the linking vectors
`(6,5)` and `(6,6)` for compared loops `h` and `eta`, both preserving `S`
but acting differently on it. The independent control review verifies the
permutation and linking calculations. This refutes the abstract inference
from normal generation/linking to pointwise transported-set preservation;
it is correctly described as an abstract control, not an actual Keller or
C/126 realization.

### Conditional consumer suffix

The stated fixed-core consequences survive under their inherited hypotheses:
if the selected smooth generic-fibre meridians themselves generate
transitively, the reviewed subset inequality contradicts affordability; if
added loops all fix `A_*`, the augmented action remains intransitive; if
they make it transitive, the displayed movement and index lower bounds are
necessary but are not charged by the current affordability budget. These
claims distinguish connector paths from loops added as generators and do
not turn the abstract control into a source result. A connector actually in
`J_X` has identity source action; no active connector is shown to lie there.

## Source relevance and novelty

This is directly relevant to the live G18 connector gap: it pins down why
the current source frame has no reducible active correction word and why a
module/groupoid restatement alone cannot fill that gap. The contribution is
diagnostic and consumer-level. The displacement identity and path-torsor
argument are standard algebra/topology, while the hostile finite action was
already independently reviewed. No new source geometry, braid relation,
Keller obstruction, or Q54 identification is proved. Novelty is therefore
limited, and the recorded `L2 / L2` sharpness is appropriate.

## Conditional suffix, non-claims, and reopening condition

The fixed-core inequalities and projection-lasso identity remain available
under the exact reviewed source hypotheses. The result computes no
`D_A(c_j)` for an actual active connector, does not assert every modified
path remains a tube, and makes no claim that arbitrary connector words are
trivial or charged by the existing budget.

Reopen the active-word question after freezing one component-tube path to
the same meridian endpoint up to homotopy in the complete complement, with
the full marked `P`-braid of every active and inactive puncture. Then derive
the ordered word in the retained presentation, reduce only the `J_X`
letters under `rho`, and check the actual whole-word and factorwise actions
on the same transported `A_*` before proposing any cost comparison.

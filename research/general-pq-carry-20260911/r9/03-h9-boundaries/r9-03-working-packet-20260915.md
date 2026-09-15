# R9-03 H9 boundaries — working packet

Base: `main` at `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-03-h9-boundaries-20260915`.
Status: OPEN research checkpoint. Nothing in this packet is promoted to `PROVED HERE`.

## TERMINAL CLAIM

For every complete marked U1 solution lying outside the positive-defect H9 sector, exhaust the sectors `Z <= 0`, relevant first-edge slope `<= 1`, equality boundaries, zero leading-coefficient strata, and nonprimitive effective-root indices. In each sector prove either:

1. a genuine collapse/exclusion preserving the original nonzero source and polynomial inverse marking; or
2. a finite, explicitly marked transition into a theorem already established elsewhere, with every hypothesis verified.

The final result must compose with the positive-contact H9 lane so that no complete marked U1 solution remains in an unentered sector.

## ESTABLISHED

1. The worker branch was created from current `main` SHA `2eee20e8262c66033c8242ba76061f175d71436d`.
2. `docs/jc2-assembly.md` records H9 as an OPEN A7 arrow: input a complete marked U1 solution; output either an adapted master collapse or a Puiseux branch yielding a forbidden pole of an inverse polynomial coordinate. H10 is downstream and is not a substitute proof of H9.
3. `docs/registration-queue-20260915.md` records `r3-h9-universal-pole-lemma.md` only as a partial framework, not as the missing H9 theorem; in particular the actual U1 edge-to-place pipeline/sign bridge/termination still require proof.
4. The repository preamble requires worker-local evidence, explicit scope labels, frequent commits, and the provenance footer used below.
5. Neighboring R9 branches `worker/r9-01-foundations-20260915`, `worker/r9-02-h9-contact-20260915`, and `worker/r9-04-h5-repair-20260915` were inspected before this checkpoint and were still at the same base SHA, so no substantive neighboring R9 result has yet been imported.

## FIRST GAP

Reconstruct, from the exact H9/R7/R8/H6/U1 sources, the definitions and hypotheses of the defect `Z`, the relevant first-edge slope, the effective-root/deck index, source character, inverse-polynomial marking, and the admissible opposite-end coordinate change. Until those definitions are frozen, no claim that `Z <= 0` or slope `<= 1` is closed is admissible.

The first mathematical gap is then to prove an exhaustive boundary-sector partition of actual noncollapsed marked solutions, including `Z=0`, slope `=1`, zero leading coefficients, and every deck factor, without silently invoking the positive-defect assumptions.

## FALSIFIER

Any one of the following falsifies a proposed closure theorem or transition:

- a complete marked U1 solution in one of the claimed sectors for which the proposed transition is undefined or loses the original polynomial inverse marking;
- a transition that changes or annihilates the nonzero source, or a deck quotient for which the source character does not descend;
- a purportedly decreasing complexity that admits an exact cycle or a nonterminal transition with unchanged/increased complexity;
- a `Z<0` argument whose alleged forbidden pole is only a pole in a local chart while the corresponding object remains polynomial/regular in the original ring;
- a `Z=0` derivation that requires division by `Z` or deletes a resonant source term;
- a slope-`1` derivation that drops tied leading terms from the complete weighted bracket;
- a finite computation whose conclusion is asserted beyond the finite labels actually checked.

## FORBIDDEN INFERENCES

- F-only source-solubility is not exclusion.
- Endpoint reversal does not automatically send the slope to its reciprocal.
- A negative local exponent is not automatically a global pole certificate.
- Never divide by `Z` at `Z=0`.
- Never discard tied leading terms at slope `1`.
- Never descend a nonprimitive root index without a proved deck subgroup quotient, source-character bookkeeping, and fibre-multiplicity bookkeeping.
- Never treat an unregistered research note as repository-established fact; reconstruct the needed claim or keep it as an explicit assumption.
- Never extrapolate a finite label table.
- Never use H10 as if it supplied H9; any exceptional-class handoff must verify the exact H10 hypotheses and the downstream unrestricted-JC2 consumer.

## NEXT ACTION

Read, at the recorded base SHA and on relevant current worker branches, the exact current H9 packet and reviews; the R7 general-corner termination/cut/catalogue notes; every `r8-h9-general-corner*` note and review; the exact H6 dictionary; the translated U1 dictionary; and the A7 assembly node. Build a source ledger that quotes the precise definitions and provenance for `Z`, slope, root/deck indices, source character, inverse marking, and opposite-end coordinates. Then commit the ledger before attempting the sector partition.

## PERSISTENCE DECISION

**FOLLOW THROUGH.** Reason: the user-specified boundary proof depends critically on variable definitions that are explicitly warned not to be confused with similarly named GGV variables. The next executable step is exact-source reconstruction, not heuristic boundary algebra.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb

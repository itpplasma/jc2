# R12-16 independent review: working packet

Date: 2026-09-16. Reviewer: GPT-6 Astra Pro, not the Fable packet author.
Repository: itpplasma/jc2.
Requested branch: worker/r12-16-review-fable-terminal-20260916.
Pinned source: 4e547206fa4cb54efb3dbe521851959da1bd8575.

## Predictions recorded before executing this lane's checker

1. The Keller frame and its linearization at a nonempty zero fibre satisfy the
   stated identities. Polynomial negative weights are absent, but rational
   negative-weight functions exist even for the identity map.
2. The sign-correct obstruction for (V+c)f=0 is -c outside the weight semigroup.
3. A positive canonical order at infinity does not characterize nonproperness:
   the identity map in x=u^-1, y=z*u^3 has canonical order +1.
4. Numerical zero contact displacement does not imply the universal polynomial
   DZ passport: x=z/u^2, y=z/u^3 is a birational identity-map chart with residues
   h=k=z and nonconstant bracket z.
5. One constant nonzero source row is insufficient without its prescribed index:
   (x,y^2), x=z/u, y=u^3 has only W_5=6, rather than the Keller index 2.
6. The complete leading-order fibre ramification follows from dQ/du=J/P_z;
   the packet's formula for all higher coefficients fails on
   P=(z+u^4/4)^2+u^2/2, Q=-(z+u^4/4), despite J=u exactly.
7. Raw cover ramification can manufacture apparent depth. The intrinsic order
   must be normalized before sheet-loss and degree bounds are used.
8. The Newton coefficient claim at the y-free row fails when larger-weight
   rows contribute lower terms: x=t^2+zt, y=t^-2,
   F=x(xy-1)^2, f=F+yF^3 provides a regular-polynomial control.
9. The exact DZ identity and its (2,3,1) family pass, including the degeneracy
   W=0 at the excluded parameter a=0.
10. Euler characteristic must be summed over disjoint strata, not overlapping
    irreducible components. The two-axes control detects double counting.
11. A hyperbola has two places at infinity and can avoid an affine line. The
    packet's claimed equivalence with a one-place-at-infinity condition fails.
12. The checker must exit nonzero on a failed assertion; a deliberate mutant
    of the row-index assertion must be detected.

## Evidence discipline

All 36 files in the pinned Fable tree, the integration note, and the proof graph
were read, as were AGENTS.md and PLAN.md. The 13 original checkers were inspected,
not rerun. Four further checker filenames mentioned in notes 17--21 are absent
from that tree. This lane executes its own exact checker only. Arithmetic tests
are controls for identities/counterexamples, not proofs of the universal
geometric theorems. Their proofs and external foundations are in review-ledger.md.

No global repository gate or Lean build is claimed. No source-class, H9, H10,
B16, unrestricted JC2, or formalization status is promoted. Main and the original
Fable files are preserved unchanged. This packet supplies additive replacements
and a proposed integration crosswalk, not a second project dashboard.

## Publication constraint

The connected GitHub actions exposed in this session are read-only. Plugin
write-capability discovery did not find a usable write action. The container's
git network attempt could not resolve github.com. Local commit/patch generation
and the final push attempt are recorded outside the committed packet in the
delivery record; do not confuse a local branch with a published remote branch.

## Execution record

The first checker invocation stopped at a sign mismatch in the reviewer's
expected 2-form for the canonical-order counterexample. In the ordered basis
`dz wedge du`, the coefficient is `+u`, not `-u`; the original prediction of
valuation +1 is unchanged. The orientation expectation was corrected and the
complete checker then passed 161 exact assertions. The mutant test is recorded
in validation-results.json. The original Fable scripts were not rerun.

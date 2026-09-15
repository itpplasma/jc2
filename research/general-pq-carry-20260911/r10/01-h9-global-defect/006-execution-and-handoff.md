# Resumed execution, provenance, and exact handoff

Status: OPEN for universal H9; AUTHOR PROOF for auxiliary theorems in 001-005.
Independent mathematical review and controller integration remain pending.
Decision: FOLLOW THROUGH on the complete globally marked one-defect scheme.

## Remote publication

Repository: itpplasma/jc2.
This run's branch: worker/r10-01-h9-global-defect-20260915-resume-sourceclass.
Base main: 2eee20e8262c66033c8242ba76061f175d71436d, re-read unchanged during
resumption. The originally requested R10-01 name was occupied by the separate
run at b3cb17332b2afc149b41d2ab7ad94670fbe1da2f; that branch was not modified.
All repository reads, branch creation and commits used the GitHub connector.
No shell GitHub networking, main/max write, force update or sibling write.

The previous session's missing-write-action limitation is resolved. Actual
write actions were discovered and invoked successfully in this run. The
branch and the files below exist remotely, rather than only in a local zip.

Publication commits before this handoff:
- 62a84c6fe4cf1c9ebe503496bc819df997590765: initial resumed working packet.
- 1890379652b4bcdca39da7122da477bdf2d510dd: recovered full-row proofs 001.
- 31d4d7b528667d9cc19a8366506f36661dbb5e1e: fixed-defect rigidity 002.
- f63f302baf01f7412d5f66d64fbbb1947442f976: canonical reconstruction 003.
- 92597b534fb68b7b0b2b5664e9a6fcc1e842cf28: finite marked consumer 004.
- 7cb374936c0f14f840edce63bef739506b4aee06: recovered predictions, before replay.
- c3057ac9458c9dc86bd45873605b4febe0b3435c: recovered checker, before replay.
- ddceed91ade3507928bd3db8fa556eb626ed9e22: coefficient-ring and nonreduced-fibre
  theorem 005, including P13-P16 before the new execution.
- 824e4092dd17afe54cc8216a2b0215cb9ab74310: new checker, before execution.

## Exact executed results

Python 3.13.5; SymPy 1.14.0. Arithmetic is exact. No Groebner campaign,
numerical root selection or specialization of a free parameter was used.

    python3 check_source_defect_obstruction.py
    TOTAL 346 PASS, 0 FAIL; 1.665 seconds

    python3 check_005_base_change.py
    TOTAL 193 NEW PASS, 0 FAIL; baseline 346 PASS; 2.273 seconds

The second command also replays the first checker (1.824 seconds in that
replay). There are 539 distinct reported assertions, NOT 885 distinct tests.
All frozen predictions held. The deliberately rejected finite-prefix and
naive-degree-cutoff controls behaved as predicted; no mathematical assertion
was removed or weakened after seeing a failure.

Exact executed checker identities, verified against remote blob readback:

| File | Git blob SHA1 | SHA256 |
|---|---|---|
| check_source_defect_obstruction.py | e41f563b539ade7a19277b874d40b98c9fd859d3 | f5ba3a571bf23d4d15fdba37c3abd92dc2336ab6baddb7ef9e09dc3a156e396c |
| check_005_base_change.py | 6fed7e43f39aae5bfe3f456211d84576bb4b5fb6 | 6096d7a1582ca232023646d43ae7fe27caf08b1ad66768d29914a21452842b49 |

Captured stdout SHA256:
- initial resumed baseline: 6ce5770a3f500f2bfd0f8fe5d21a8f51188bb49883c12c0a01a12df33c6400f4;
- new-checker output: cf8d421ecbbd1bc342785e526364885daac3da9885250e939939432f6a82a77f.
The final timing line varies on replay. Both commands print individual
assertions and write their complete JSON result records beside the checker.
The repository-wide gate and Lean verification were NOT run. These checker
passes are not independent reviews, registration, or PROVED HERE status.

## Recovered archive verification

001, 003, 004, predictions.md and the recovered checker were uploaded
byte-for-byte, verified by their Git blob identifiers. In 002 two printed
multiplications were made explicit with '*', and 'previously excluded by
R9-02' was transcribed as 'previously tested'. These are the ONLY recovered
proof-text changes; no formula or proof step changed. Its remote blob is
b0b64303db14abbaff3f1ae8aae386662e7273c8. The working packet and this handoff
replace the archive's obsolete claim that no branch had been created.

## Sibling provenance and overlap

The occupied R10-01 branch already has parallel fixed-defect rigidity,
resonant/global-moment, and finite one-defect-scheme results. Its
008-finite-one-defect-elimination.md and 011-zero-flux-execution-and-resume.md
were read at b3cb17332b2afc149b41d2ab7ad94670fbe1da2f. Overlapping recovered
results here are not represented as newly discovered after that read.

R10-07's 003-twelve-row-source-family.md was read at
6a604caeff421a2d8fdf9a711551a09c8702d839. It supplies an exact three-parameter
prefix and explicitly retains 71 nonzero residual rows. It does not prove
full contact exclusion, and its prefix is not imported as a full solution.

R10-08's 003-review-metadata.json was read at
52e9ea9875c6a9648180d2c5403f646516bbd07c. It records an independent PASS of the
R10-03 radial replacement at its supplied H6-input scope, with no project
promotion. This is an observed review verdict, not this run's independent
re-review of the entire boundary proof. Neither it nor 004 supplies the
positive-contact exclusion. The old angular/radial identification is not
reinstated. Main's unregistered-note restrictions remain in force.

The mathematical assertions of 001-005 are proved from their explicit
contact identities. H6 coverage and the radial continuation are hypotheses
only in the conditional downstream composition; no unregistered sibling
claim is silently used to manufacture those hypotheses.

## New result from this resumption

005 gives the explicit literal-ring certificate B'*I+B*J=1 and a
base-change-compatible canonical reconstruction retaining nilpotents.
Its exact calibration is

    h=z^2+1, k=z^3+3z/2,
    Delta_lambda=t^6*(k^2-h^3)+lambda*t^4,
    ideal(all canonical lower source coefficients)=(lambda^2).

The all-order ideal equality is proved in writing by the forced coefficient
rho_4=-lambda^2/3 and an exact finite solution modulo lambda^2. It is NOT
inferred from four checked rows. This is a genuine nonreduced coefficient
fibre and an obstruction to treating tangent solvability or a reduced zero
set as exact full-system equivalence. It is not asserted to satisfy H6 marks.

## Exact unresolved terminal implication

Still needed: for every actually entered, fully marked contact and every
original polynomial delta, prove that the finite conditions (a)-(d) of
004 Theorem 12 cannot all hold when kappa!=0. Equivalently, every candidate
must have a nonzero canonical source coefficient, fail the proved finite
support caps, or fail an original inverse-image/endpoint/source mark.

The fixed R9-02 defect fibre is excluded; arbitrary defects are not. The
new nilpotent calibration is likewise not the universal theorem. Consequently
no UniversalCollapse or unrestricted JC2 proof is claimed by this delivery.

## Next mathematical action

Work in the COMPLETE coefficient algebra of Theorem 12, using (41) instead
of a fraction-field inverse, and retain the actual original source coefficient
variables and both endpoint equations. Prove a uniform nonzero source/mark
remainder or a saturated unit-ideal certificate there. The exact doubled
point in 005 is a required hostile control for any proposed elimination or
linearization: its first-order direction must not be either discarded or
mistaken for a field-valued solution. Inspect live R10-02/R10-07 work before
duplicating their full-incidence calculation. Publication is complete at the
stated auxiliary scope; the universal implication is still a research gap.

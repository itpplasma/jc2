# Zero-flux hostile replay and precise resume boundary

Status: OPEN / AUTHOR PROOF. No independent review or project promotion.
Decision: FOLLOW THROUGH on the complete marked one-defect scheme, not its
false unmarked relaxation.
Main re-read: 2eee20e8262c66033c8242ba76061f175d71436d (unchanged).
Current sibling refs observed: R10-02 7180fcf56d16a612dee6823caa6b935e52dfc342;
R10-03 e7fce1c6f4705cfe87b23a0ee20028362b301204;
R10-07 1a0763b4c2e32a2c09f2a9fc3100970cdbc8117d;
R10-08 52e9ea9875c6a9648180d2c5403f646516bbd07c.
These latest observations are ref checks, not claims that every new sibling
proof or review has been audited. Use the exact content pins recorded in
001, 008 and 009 for assertions about what was read.

## Exact replay

The checker was committed at cca7f9dd1f87cf53f5f9d898414e6d2ba14c0d00,
AFTER predictions were committed in 010 and BEFORE execution.

    python3 check_010_zero_flux_control.py
    status=PASS, checks=16, both_quadratic_roots=true,
    universal_H9=OPEN, elapsed_seconds=0.109.

Local checker hashes:

    git blob SHA1: be10fae1df4f73ea7be2fed7a459133f3cf0a1f8
    SHA256: 2b552cfc3c1bbb79b1f5b740b16d6fe607eb37213805b9b5fa1f1bc12e61526b

Every prediction held. The complete rational source has constant nonzero
Jacobian on both quadratic roots; its exact chart pullback has homogeneous
contact faces and zero Laurent flux. Nevertheless its original source
components have uncancelled poles of exact orders 12 and 16 at y=0.
This tests the exact boundary between the local source/defect equations
and original polynomial descent, without falsely reporting a JC2 counterexample.

The three named suites now report 402+170+16=588 assertions, plus four
constructor checks counted separately by the global-moment suite. The
universal statements rest on their written proofs, not these finite counts.
The first suite's recorded coefficient-domain failure and exact repair
remain in 003 and Git history; no formula or mathematical test was removed.

## What is now available

002 supplies an all-strata exact row obstruction and a true filtered
strictness theorem on fixed-complete-source contact fibres. 004 uses it
to exclude ALL coupled fixed-defect repairs of the R9-02 descended
near-Keller control, not merely one-variable corrections. 005 identifies
the exact resonant constant. 006 fixes that constant using the actual
polynomial primitive and excludes the nonzero-flux shear completions.
008 eliminates the bounded complete pair into a finite scheme in ONE
global defect, with explicit reconstruction and all original inverse
marks. 009 reconstructs the scalar passport for the actual adapter types,
retains both opposite-face beta strata, and identifies the global moment
as the zero-index U1 moment. 010 supplies a falsifier of the relaxed
zero-flux/local-source interpretation.

These are author proofs and scoped exclusions. No universal positive-contact
exclusion, independently accepted H9 composition, Lean verification, or
all-parameter unit-ideal certificate is claimed.

## Exact first gap

GD-EMPTY in 008 remains unproved: for EVERY actually entered positive
contact, show that the finite reconstructed one-defect scheme, with ALL
original H6/translated-U1 marks and kappa inverted, is empty. Equivalently
produce a universal nonzero remainder/mark obstruction or a valid unit-ideal
certificate. The complete source and zero-index moment by themselves
cannot do this, as 010 explicitly demonstrates.

The conditional implication from GD-EMPTY plus a valid boundary theorem to
no complete marked U_tr solution (hence the required UniversalCollapse
consequence, and unrestricted JC2 through the retained front end) is written
in 008 section 6. It must not be mistaken for a proof of GD-EMPTY or for an
independent acceptance of the radial boundary repair.

## Next executable mathematical action

Keep the exact original source inverse in the one-defect coefficient ring.
Use the recursive quotient/remainder of 002, with the additional resonant
zero-value equation of 006, to eliminate lower pair rows in the full marked
incidence equations. Prove a symbolic obstruction in the original pole/
endpoint rows for every allowed defect, not just for the homogeneous one
of 010 or the fixed defect of 004. In a finite calibration, retain every
remaining source equation after each constant-unit pivot; R10-02/R10-07 are
already working on that full incidence system, so inspect their latest
sources rather than duplicate their computation.

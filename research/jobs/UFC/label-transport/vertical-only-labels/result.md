# Vertical-only and target-infinity labels

26 September 2026. **PRECISE BLOCK on cross-critical-value transport; safe incidence bookkeeping only.** No UFC_SIGN conclusion.

## Safe label extension on one fixed model

For a fixed actual Keller source and fixed common resolved completion of both pencils, use a fibre-local incidence record, not a reused component name. At each finite critical value (p), record the full fibre
\[
F_p=\sum_A A+\sum_V m_VV
\]
with separate node types for affine components (A) and vertical components (V). Retain each incidence (I_z(V,A)), every horizontal branch contact, and every coefficient (c_V) of the relative differential. A branch meeting (V) but not carried by an affine component remains a vertical-only branch in this record. A target-infinity incidence is recorded as boundary data on the chosen model, including its contact and pole terms; it is not an affine point or affine ramification label. These are bookkeeping types, not a theorem identifying nodes on different fibres.

This convention agrees with the reviewed special-fibre equations: vertical-only contact remains in the vertical component equations, while at (A\cap V) the correction is ((c_V-m_V)I_z(V,A)). The full divisor identity retains all horizontal and vertical terms. Multiplicity-weighted summation recovers generic RH-P and cancels vertical coefficients, so it does not supply a marked sign or a cross-fibre matching.

## Exact obstruction to transport

The component-selection result supplies a source-valid fixed selector on one fibre only. It explicitly leaves unresolved labels through exceptional finite values, splits, vertical-only branches, target-infinity incidences, and target shears. The two-fibre comparison shows that the singular component Picard groups and normalizations need not match, and the canonical whole-fibre comparison is just the existing weighted RH-P identity. Hence the four package inputs do not define a canonical transport of affine-component or normalized-branch labels between critical fibres.

The affine-fibre results constrain actual affine points: (Q|_A) is unramified and any nonempty affine ((Q=q)|_A) is reduced. They cannot be applied to a vertical-only or target-infinity branch without a source-valid transfer identifying it with such an affine point. The finite-source-unit and nonlinear-certificate inputs explicitly leave that bridge open. In particular, assigning such a branch an affine contact would violate the capsule falsifier; no such assignment is made here.

**Disposition:** the fibre-local typed incidence record is the safe narrowing. A source-valid transport theorem carrying these records across critical values, with all incidences and the target-shear law, remains missing. T1 universal divisorwise sign and T2 sign-to-degree-one remain separate and unresolved; a (y)-chart ρ=1 control, if used, refutes only unconditional ρ\(\ge2\), not positive-gap/G10b/T1.

## Provenance

Base commit: `8f80d6be36f361b5f86190bea776a5c936a6eca6`. The four package inputs and UFC_SIGN architecture sections A–B were read from the working tree at that base; the worktree was clean before this result was written. No candidate mathematical proof, fresh review, test, or promotion is claimed.

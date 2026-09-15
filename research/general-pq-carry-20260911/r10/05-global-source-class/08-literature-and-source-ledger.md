# Literature, source provenance, and limits of inspection

Date: 2026-09-15. All GitHub reads and writes used the connector.
Pinned main: 2eee20e8262c66033c8242ba76061f175d71436d.
No edits to main, max, other worker branches, or the proof graph.

## 1. Primary references actually checked

### Residues and principal-parts duality

John Tate, *Residues of differentials on curves*, Annales scientifiques de
l'Ecole Normale Superieure, serie 4, volume 1 (1968), 149--159.
Primary full text:
https://www.numdam.org/article/ASENS_1968_4_1_1_149_0.pdf

Verified Theorem 2 (coefficient residue), Theorem 3 and its complete-curve
corollary on printed page 155, the adelic/cohomology argument on page 156,
and the duality discussion on pages 157--159. The PDF pages containing
the residue statements and the lattice diagram were inspected as images,
not inferred from faulty OCR. The source supports summing over ALL places
and the holomorphic duality pairing, not deleting a compensating pole or
using a marked meromorphic test differential as if it were holomorphic.

Stacks Project, primary maintained text:
- https://stacks.math.columbia.edu/tag/0BS3 : curve duality module;
- https://stacks.math.columbia.edu/tag/0B5B : Riemann-Roch and canonical degree;
- https://stacks.math.columbia.edu/tag/0C1B : Riemann-Hurwitz, including
  characteristic-zero local different order e-1;
- https://stacks.math.columbia.edu/tag/0BXX : smooth projective models,
  extension of curve maps, and function fields;
- https://stacks.math.columbia.edu/tag/0C6L : genus-zero curves and the
  projective-line characterization.

These were read at their actual statements and hypotheses. Their uses are
separated from the new marked-image claims. The primitive exact sequence,
Rees saturation criterion, square-character calculation, coprime-pullback
argument, and slice Taylor formula are proved in the packet itself.

### Heitmann generic-curve formulation

Raymond C. Heitmann, *On the Jacobian conjecture*, Journal of Pure and
Applied Algebra 64 (1990), 35--72, DOI 10.1016/0022-4049(90)90005-3.
Primary publisher record/abstract:
https://www.sciencedirect.com/science/article/pii/0022404990900053

The publisher abstract was verified: it states a JC2 equivalence using the
generic polynomial curve and exactness of dx/f_y with a genus-zero
conclusion. Full proof text was NOT obtained in this lane; no precise
unseen theorem hypotheses or proof are imported. In particular we do not
replace that special generic-plane statement by the false assertion that
an arbitrary exact meromorphic differential forces genus zero. Any
corrigendum and exact full-text scope must be checked before a stronger
Heitmann-based consumer is registered. The independent bridges in 06--06b
do not depend on that uninspected proof.

### Newton-Puiseux / infinity charts

The repository literature audit and its provenance crosswalk were inspected.
No external theorem asserting that one Newton-Puiseux/H6 chart exhausts the
boundary of the generic fibre is used here. The packet's local-order
formula uses only the displayed normalized cyclic equation, and its actual
adapter formulas come from the explicitly read repository source below.
The missing contact-to-all-boundary-places theorem stays missing.

## 2. Repository contracts read

Pinned AGENTS.md, PLAN.md, docs/target.md, docs/jc2-assembly.md,
docs/registration-queue-20260915.md, packets/preamble.md, the literature
full-audit/crosswalk, and docs/keller-gauss-manin-poles.md were inspected.
The translated bridge and exact H6/U1 support/normal-form contracts were
read, in particular the full contract in assembly section 3. Ordinary
relative de Rham vanishing is already recognized in the repository's
Gauss-Manin discussion and is NOT claimed as a new discovery here.

At startup, compared R9-03 boundaries, R9-04 H5, R9-05 H10, R9-07 B16,
R10-01 global defect and R10-02 marked image with the pinned base. Relevant
calibration notes were read in full, and their equations were independently
reconstructed in files 02--04. R9-03's claimed boundary theorem was read as
an author proof, not imported as an independently established theorem.
No assumption that another worker finished its mission is made.

The standalone main global-defect-passport/H6 filenames returned by directory
discovery could not be resolved by subsequent file/blob fetches (404).
Therefore no assertion is made that every page of those standalone files
was inspected. Required scalar/transport clauses were instead read in the
independent reconstruction

`r9/02-h9-contact/002-adapter-transport.md`

on worker/r9-02-h9-contact-20260915, fresh-read blob
1194f5d98c5581967c30ea993ee5cf42c9203d1c. It explicitly retains the actual
common-power chain, proves the shared scalar quotient and whole-face
cancellation, gives the composite x=A(t)+z*t^R,y=t^-H, and retains every
source coefficient and nonlinear defect graph. This packet imports no
uninspected passport theorem about global emptiness or filtration strictness.

## 3. Late R10-04 overlap and complementary result

R10-04 was absent from the first branch listing but was inspected later at
five commits ahead of the same pinned main. Read:

- `r10/04-h10-universal-rees/02-saturated-rees-and-all-strata-incidence.md`,
  blob 0aaae0ec339c7b9556fe18396fac15b5c67eb562;
- `r10/04-h10-universal-rees/03-canonical-source-block-over-the-coefficient-ring.md`,
  blob f77db1a2af760406ec4801a7c09321ed7d577a1c.

The saturation theorem and (a,X) special-fibre control overlap with our
already committed file 05. They should be treated as duplicated supporting
work, not counted twice as separate advances. This is not an independent
hostile review of that entire lane.

Its canonical-source note supplies a finite polynomial diagnostic and the
face equation W R E'-a R'E=-hR. File 09 independently derives the resulting
cyclic-cover exactness, including the source character, and its connection
to the first defect coefficient. We do not import the entire formal
coordinate construction or its all-strata scope without further review.

## 4. Evidence levels and correction of earlier caveats

All new paper proofs in this packet are AUTHOR PROOF, not registered
PROVED HERE or kernel-checked results. The independent exact replay has
47 passing checks; its precise limits are recorded in 07.

File 06b discharges the generic-fibre component/constant-field caveat that
06 and 06a had initially retained. The remaining geometric target is
B_fin(Q)=0, not that constant-field lemma. This is an explicit strengthening,
not an unrecorded change in the earlier conditional hypotheses.

The ordinary/source-character face class is proved zero at its stated
scope. The fully marked global hypothesis has NOT been disproved. The
saturated marked source criterion, the boundary ramification criterion,
and the conditional local-nilpotence consumer are exact but do not by
themselves establish their universal nonvanishing/vanishing inputs.

# Source-applicability figure specification

The reader is the coordinator choosing whole theorem packages. The figures
show where the current source hypotheses intersect known necessary
conditions. They encode exact mathematics and explicitly curated scope
statements, not probabilities or counts of progress.

## Figure 1: common-frame degree gate

- Purpose and message: in the cusp frame, polynomial normalization degrees
  lie on `(r,s)=(2n,3n)`; the advertised `r=5` carrier has no integer second
  degree. Passing this gate does not admit a Keller source.
- Data: Chau 2004 Theorem 1 and the normalization argument in the frozen
  `chau-frame-gate.md`; the literal source degrees in `r4-r5-coverage`.
- Axes: first and second normalization degrees, integer polynomial degrees.
  Linear scale, no normalization, smoothing or statistical fit.
- Layout: exact degree lattice and ray at left; exact comparison table at
  right. The displayed finite window is an illustration, with no degree
  cutoff or search assertion. The `r=4` point is separately marked as an
  already reviewed source exclusion, rather than silently called possible.
- Encoding: Okabe–Ito blue/orange plus black/gray; shape and text duplicate
  the color distinctions. Ray continuation is explicit.
- Output: PNG and SVG, plus grayscale PNG for inspection.
- Acceptance: equations and integer impossibility readable; every marker
  explained; no overlap; all claims are derived from source text; no false
  source existence or finite-exhaustion interpretation.

## Figure 2: result-to-source interface table

- Purpose and message: a correct scoped result can be useful mathematics
  while its claimed source carrier is empty or its producer remains open.
- Data: `result-applicability.csv`, each row citing its exact scoped review
  or current author packet. This is a manually curated evidence index, not
  an independent theorem checker.
- Axes and scale: categorical rows and literal text columns; no metric
  distance, score or normalization. All rows are retained, in source file
  order; pending author work is labelled as such.
- Layout: full-width wrapped table with repeated textual scope in each row.
  Alternating grayscale rows aid reading and encode no mathematical value.
- Output: PNG and SVG, plus grayscale PNG for inspection.
- Acceptance: full statements fit without truncation, status and literal
  source compatibility are distinguishable, no color-dependent meaning.

No CAS parameter scan is added. The new source constraint has an exact
integer obstruction; a finite coefficient search would add no information.
Earlier first-round plots are inspected and retained at their own scopes.

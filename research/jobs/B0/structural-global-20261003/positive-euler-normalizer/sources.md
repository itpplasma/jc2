# Source and review boundary

Date: 2026-10-03. This is an author research packet, not a literature-priority
claim, independent review, or a replacement status registry.

## Primary mathematical input read

Anurag K. Singh and Sandra Spiroff, *Divisor class groups of graded
hypersurfaces*, Contemporary Mathematics 448 (2007), 237-243;
arXiv:0901.0686v1, submitted 6 January 2009.

- URL: https://arxiv.org/pdf/0901.0686v1
- Read depth: PDF pages 2 and 3, visually checked; Theorems 2.1 and 2.2
  and Remark 2.3. The arXiv abstract page confirms v1 and the journal year.
- Used input: Demazure's rational-divisor presentation and Watanabe's
  exact sequence for the class group of a normal positive graded ring.
- Exact adapter: effective grading; degree-zero field C; normal
  two-dimensional finite-type domain; Proj is P1 by an independently
  written rational-curve argument; the rational divisor is ample.
- No rational-singularity, hypersurface, or complete-intersection
  hypothesis is imposed on the actual normalization.

The cited original is Keiichi Watanabe, *Some remarks concerning
Demazure's construction of normal graded rings*, Nagoya Mathematical
Journal 83 (1981), 203-211, Theorem 1.6,
DOI 10.1017/S0027763000019498. Its publisher metadata/abstract were read;
the exact sequence was read in Singh-Spiroff's primary research paper,
not in the original Watanabe PDF. Do not conflate these read depths.

Stacks Project, tag 0BMB, Lemma 58.21.4, purity of branch locus:
https://stacks.math.columbia.edu/tag/0BMB
Statement and proof read. Applied only to a finite map with normal source,
regular target, equal local dimensions, and characteristic-zero generic
separability. It ensures the finite-normalizer branch locus has no
additional isolated component. It is not applied to the nonfinite source map.

The action-lifting argument is written in full rather than imported from
an unspecified lifting theorem. Its classical ingredients are the based
covering-space lifting criterion, agreement of algebraic and analytic
connected components for complex varieties, and uniqueness of integral
closure. An independent reviewer should reconstruct that argument before
consuming the main theorem.

Repository searches for Demazure/Watanabe and arXiv:0901.0686 located no
matching local paper (the Watanabe-name hit concerned Lefschetz theory).
The PDF was read through the web reader. Attempts to save the primary PDF
into the working literature directory failed because container DNS access
was unavailable; no downloaded PDF, archival checksum, or committed PDF
is claimed. The versioned arXiv identifier is the reproducible locator.

## Repository inputs and novelty boundary

All current reads use 6eb206ffe6dd3b16a70633bacc9f1957e334ffdc.
Git blob identifiers are recorded in freeze.json.

- docs/target.md: exact unrestricted target; unchanged.
- docs/finite-boundary-carrier.md, sections 2, 5, 6: codifferent lattice,
  logarithmic-normalizer criterion, and free boundary divisor classes.
  These are antecedents, not claimed as newly discovered in this packet.
- research/autonomous-20260922/a1-source-canonical/proof.md: even a nonzero
  functional S -> R forces finiteness. The present finite map A -> A^vee/A
  does not make that unsupported extension.
- research/jobs/B0/structural-global-20261003/ramification-dictionary/result.md:
  distinguishes missing length e from ramification length e-1; its author
  claims are not silently promoted. No isomorphism IT = A^vee/A is asserted.
- research/jobs/B0/structural-extraction-20261003/q1-symbolic-recurrence/centre-transport-20261003/result.md:
  centre changes do not supply a low-N/full-fibre selector. The new theorem
  assumes neither and does not consume the author centre theorem as a proof input.
- Archived quasi-homogeneous nonproper-set packet, read at
  c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:
  research/unblock-round-20260920/01-quasihomogeneous-nonproper-set-and-abelian-complement.md.
  It explicitly credits Chau and already handles the entire nonproper set.
  The current branch-only formulation and finite obstruction-map interface
  are compared with that antecedent, not advertised as a new historical
  discovery. A complete literature priority audit has not been performed.

The attached methodological guideline motivated testing a whole-plane
premise absent from Laurent controls. It is not mathematical evidence for
any theorem here. Its byte hash is retained in freeze.json without copying
its embedded, independently unverified citations into the proof.

## Required independent reconstruction

The decisive chain to audit is:

    eta_E=0 -> complete branch invariance -> finite-power action on A
      -> positive grading -> Proj(A)=P1 -> Cl(A) finite
      -> whole-plane boundary basis -> A=S -> R=S -> four identities.

In particular attack: the non-Galois lift; its algebraicity and extension;
absence of negative weights; the use of Watanabe at dim Proj(A)=1; all
unramified omitted components; codimension-two omissions; and the distinction
between regularity on S and on A. Finite checks do not establish these steps.

Fresh independent mathematical review: NOT RUN.
Repository-wide graph/queue validation and GitHub Actions: NOT RUN.
Only local script compilation, exact controls, deterministic replay and
packet hashes are intended as executed verification in this checkpoint.

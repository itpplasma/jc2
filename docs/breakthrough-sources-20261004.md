# Source and reading audit for the geometric refresh

2026-10-04. The web was searched afresh. The entries below distinguish primary
reading, published/author metadata, reused repository audits, and our proposed
transfers. No claim to a comprehensive history or independent review of every
referenced theorem. New conjectures are NOT attributed to these authors.

## Primary mathematical sources actually read

1. J. Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1 (1993).
   https://arxiv.org/html/alg-geom/9305008v1
   https://arxiv.org/pdf/alg-geom/9305008v1
   Read: complete two-page statement/proof, HTML and page images. The repository
   already has `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf` and an
   independently reviewed scoped consumer. Theorem 1.1 requires an algebraically
   closed characteristic-zero field, a polynomial map on the ENTIRE plane, a
   nonzero constant Jacobian, and injectivity on one actual source affine line.
   Composition-direction caveat: the proof writes gamma=H1(x,0); its subsequent
   normalization must be G=H1^{-1} o H. The displayed G=H1 o H conflicts with
   the following Jacobian and reconstruction formulas. We use the explicit
   inverse direction, not that inconsistent intermediate display.

2. M. Viazovska, *The sphere packing problem in dimension 8*, 1603.04246v2.
   https://arxiv.org/html/1603.04246v2
   Read: introduction, Section 2 (Theorems 2--3, equality/zero conditions), and
   construction outline, not every modular-form estimate. The key object is an
   explicitly constructed sharp admissible Fourier certificate; equality forces
   double zeros at the lattice shells. Transfer proposed here: specify and
   construct a certificate, rather than endlessly tightening a numerical bound.
   No sphere-packing theorem is imported into JC2.

3. J. Huh, E. Katz, *Log-concavity of characteristic polynomials and the Bergman
   fan of matroids*, 1104.2519v2.
   https://arxiv.org/html/1104.2519v2
   Read: introduction/Theorem 1.1 and Section 3's intersection framework. Their
   compactified Cremona graph identifies coefficients with multidegrees; the
   relevant nef intersections permit a Hodge-type inequality. This is an exact
   carrier-to-number bridge, not arbitrary signed boundary bookkeeping.

4. K. Adiprasito, J. Huh, E. Katz, *Hodge theory for combinatorial geometries*,
   1511.02888v1. https://arxiv.org/html/1511.02888v1
   Read: Sections 1.1--1.3, Theorem 1.4, and the Section 8 proof architecture.
   The Chow-ring Hodge--Riemann theorem supplies the missing positivity beyond
   realizable matroids. Classical projective Hodge theory cannot simply be
   applied to an assumed realization. Transfer: prove the structure that makes
   a sign legitimate. No matroid Chow-ring identification for JC2 is asserted.

5. G. Perelman, *The entropy formula for the Ricci flow and its geometric
   applications*, math/0211159v1.
   https://arxiv.org/html/math/0211159v1
   Read: introduction and Sections 1--4, including variation/monotonicity and
   noncollapsing statements, not a reconstruction of surgery or geometrization.
   Compactness control is a separate load-bearing step. This motivates checking
   actual escape in a complete parameter space; it supplies no JC2 compactness.

6. N. V. Chau, *Plane Jacobian conjecture for rational polynomials*, 0804.3172v3.
   https://arxiv.org/html/0804.3172v3
   Read: Theorems 1--4 and their surrounding proof. The v3 main theorem assumes
   BOTH P and Q are rational polynomials; the Razar statement also requires
   irreducible fibres. Earlier search results surfaced stronger wording from
   another version; that wording is NOT imported. Rational normalizations or
   selected rational fibres do not satisfy the main theorem automatically.

7. A. Borisov, *On Resolution of Compactifications of Unramified Planar
   Self-maps*, 1110.5118v1. https://arxiv.org/pdf/1110.5118v1
   Read: parsed statements and proofs around Sections 3--5, in particular
   Theorems 3.2, 3.6, 4.2 and 5.1; not an independent reconstruction of all source
   adapters. Page-image requests failed, so no diagram labels are imported from
   screenshots. The finite map, log-ramification and coexceptional intersections
   matter; necessary weighted graphs do not supply polynomial realization.

8. Stacks Project, tag 01WN (affine and proper iff finite).
   https://stacks.math.columbia.edu/tag/01WN
   Read: statement and proof. Used for Gamma_o -> Spec C only after proving
   Gamma_o affine and proper via the complete projective pencil. It is not
   applied to the quasi-finite joining-line map without properness.

## Related algebra: exact proof reading versus limited records

9. A. Logar, B. Sturmfels, *Algorithms for the Quillen--Suslin theorem*,
   J. Algebra 145 (1992), 231--239, DOI 10.1016/0021-8693(92)90189-S.
   https://www.sciencedirect.com/science/article/pii/002186939290189S
   Read: publisher abstract/metadata; full article retrieval was blocked.
   It constructs bases for specified projective polynomial modules. We do NOT
   claim to have reread the original Quillen or Suslin proof, or import a new
   local-global lemma into JC2. This suggests a design card for admissible
   corrections with a fixed finite module and explicit preservation conditions.

10. A. Leykin, *Algorithmic proofs of two theorems of Stafford*,
    math/0204303v2; J. Symbolic Comput. 38 (2004), 1535--1550,
    DOI 10.1016/j.jsc.2004.07.003.
    https://arxiv.org/pdf/math/0204303v2
    Read: introduction, Section 4/Lemma 4 and Section 5.1/Lemmas 7--9,
    including page images of printed pp. 4 and 7. The proof replaces a
    difficult irreducible-submodule selection by computable annihilator/syzygy
    steps and lexicographic finite-length induction. The module stays in its
    proved category while the chosen length decreases. Printed p. 4 says
    finite length for A but then uses length(A)=infinity; the notation table
    and Weyl-algebra application use infinite length. We do not import the
    misstated blanket ring hypothesis. No finite-length structure on a JC2
    defect follows. This is a proof-architecture reading, not certification of
    every statement in the paper or of our private Stafford repositories.

11. A. Quadrat, D. Robertz, *Computation of bases of free modules over the Weyl
    algebras*, J. Symbolic Comput. 42 (2007), 1113--1141,
    DOI 10.1016/j.jsc.2007.06.005.
    https://who.rocq.inria.fr/Alban.Quadrat/OreModules/bases.html
    Read: authors' abstract and algorithm-description page; PDF fetch failed.
    Rank, stable-freeness and the ring are hypotheses. Their explicit generator
    corrections are a methodological comparison, not proof that S is finite over R.

## Reused historical audit, not falsely described as a new full reading

`docs/structural-methods-literature.md` records Wiles/Taylor--Wiles, four-colour
unavoidability versus reducibility, labelled graph minors, Perelman and purity.
The Taylor--Wiles publisher/author metadata was revisited but a full PDF was not
retrieved in this pass. Retain the earlier limited read-depth claims. Historical
examples do not show that every major proof used one paradigm-shift template.

## Repository provenance and novelty boundary

Frozen repository inputs include the failure synthesis, three successive
comparison/gradient/extension packets, the September 22 unconventional audit,
the September 26 curve/pencil review and the existing injective-line consumer.
Hashes are in the executed packet's `freeze.json` at the current read base.
The line normalization and root-of-unity escape test were already present.
The complete-pencil compactness argument and cubic constructible-image test are
written as this controller's author derivations; no independent review or
historical novelty is claimed. We did not inspect all 942 queue items or prove
that every outside mechanism is exhausted.

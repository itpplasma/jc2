# Independent review: universal marked braid adapter

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed packet:
`research/unblock-round-20260920/boundary-torsion/08-universal-marked-braid-adapter.md`.
Base reviewed: `6bad5ba27b689d86fd9f3bd948a154bdbd317ec3`.

## Verdict

For a fixed reduced affine plane curve together with its full geometric braid
monodromy, strand paths, and labels, the packet correctly constructs:

    G=pi_1(A2\D),
    the component-meridian conjugacy classes,
    Gamma_i=im(pi_1(P_i)->G)

up to the expected marked isomorphisms.  Thus the C frontier does not require a
new existence theorem for peripheral presentations.  Classical affine
Zariski--van Kampen plus tracked-strand push-offs supplies the adapter.

The review does not assert that the coarse Chau passport determines this
marked object.  It does not, and the universal incompatibility theorem remains
open.

## Checks

A generic linear target coordinate makes the projection finite and produces
a monic equation in the fibre variable.  After removing the finite
discriminant set, the geometric braid representation acts on the genuine
puncture meridians of a regular vertical fibre.  The affine presentation

    F_d / << beta_j(a_k) a_k^(-1) >>

is the correct van Kampen quotient; no projective infinity relation is added.
The permutation orbits of the braid factors are the irreducible components,
so their meridian markings are retained.

For a component `h_i`, delete its singular/intersection values, projection
branch values, and the finite exceptional set required by the retained-orbit
theorem.  The normalization over the further punctured base is a covering.
A loop in it is represented by a base loop that returns a chosen labelled
strand, together with that strand's tracked path.  A small normal push-off is
then a word in the same fibre meridians and base braid paths.  Adding the
normal component meridian generates precisely the image of the punctured
tubular boundary.  A finite generating set of the punctured normalization
therefore computes `Gamma_i` algorithmically from the full marked factorization.

The large base loop is the product of the finite geometric braids (with the
chosen ordering conventions), so the affine infinity loop is retained rather
than filled.  Hurwitz moves, changes of geometric basis, and fibre
trivializations conjugate or Nielsen-transform the displayed data and preserve
the resulting marked isomorphism class.

## Scope boundary

The input is the **full** braid factorization, including paths and labels.  The
degrees `(m'_i r,m'_i s)`, singularity multiplicities, meridian cycle types,
or a resolution graph alone do not recover the words in `Gamma_i`.  Conversely,
the theorem is an algorithmic presentation statement, not a finite uniform
classification of all admissible factorizations.

With the independently reviewed retained-orbit theorem, the corrected live C
statement is:

> For every full marked braid factorization arising from an admissible
> Jelonek--Chau divisor, exclude every transitive `rho:G->S_mu`, `mu>1`, with
> retained labels satisfying C2, C3P, C4 and the plane-boundary condition.

The cyclic/common-power, link-group, quadratic, and displayed noncyclic
trigonal sectors are proper subfamilies of this statement.  Their exclusions
do not prove the universal quantifier.


# Chunk 10 — horizontal constant cover, torus monodromy, and global gluing

Date: 2026-09-16
Current main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Relevant sibling heads inspected at chunk start:

- R12-04 `86ca2cb2940ddd8d839c0fd479baa4ebed050c3c` (completion constants / local cyclic descent),
- R12-09 `d5c1bf8dbff5f7b4ed824cc74564d5e2f52e595a` (all-coordinate Brieskorn nontameness conditional),
- R12-06 `1836d326b03649e36a273ed45c794ed72d77f70f` (nonproperness-line frontier).

**INVENT NEW PATH**

## Next executable target

Work on the target torus

    T=Spec C[P0^+-1,Q0^+-1]

and its source preimage. In logarithmic target coordinates

    r=P0^a Q0^b,
    zeta=Q0^m/P0^n,

our commuting fields are exactly

    V=r partial_r,
    W=zeta partial_zeta.

R12-04's horizontal completion constant defines a finite constant cover whose
residue is the angular map

    psi:P1_z -> P1_zeta,

with the mixed finite target value `Lambda` carrying one ramified infinity
point and finitely many unramified points. Note 12 proves W is transverse to
the corresponding binomial divisor

    Delta=Q0^m-Lambda P0^n=0.

The target is to prove one of the following, in decreasing strength:

1. the complete polynomial-source gluing makes the horizontal finite cover
   finite ETale over the torus T;
2. it at least makes the normalization regular for W across Delta;
3. it supplies a finite coherent horizontal/Brieskorn lattice on one target
   coordinate, so R12-01/R12-09 can be applied.

Any of (1)-(2) immediately contradicts the explicit mixed ramification.

## Precise monodromy calculation to perform first

Remove the three angular branch values `0,infinity,Lambda`. The terminal
constant cover is etale there. Compute the inertia permutations from the
passport

    0:       m^(nE),
    infinity:n^(mE),
    Lambda:  rho,1^I,
    rho=(m+n)E-1, I=(mn-m-n)E+1.

Determine whether the source-side local cyclic quotient from R12-04/08 can be
compatible with an abelian logarithmic monodromy coming from a finite torus
cover. If the inertia permutations are forced noncommuting for every
`1<m<n`, then any theorem upgrading the horizontal line to an etale torus
cover gives an immediate contradiction; more importantly, check whether the
complete two commuting source derivations already imply that abelian upgrade
without assuming finiteness/properness.

## Controls / forbidden inference

- A quasi-finite etale map to a torus need not be finite: open immersions are
  controls. Do not replace the actual source by its finite normalization
  without tracking the missing divisor.
- A finite normalization may ramify exactly at missing source points over
  Delta; this is the R12-04 branch and is not forbidden by etaleness on A2.
- Commuting logarithmic derivations on the FUNCTION FIELD extend uniquely but
  need not preserve the normalization; note 12 gives the local failure.
- The R12-09 Brieskorn module is not automatically coherent for a nonproper
  polynomial submersion. Any use of its terminal theorem must first produce
  finite generation from new data.
- Fundamental-group abelianity applies to finite etale covers of `(C*)^2`,
  not to covers of the complement of Delta or to a branched normalization.

The first commit after the calculation must state whether the passport itself
forces nonabelian inertia and whether that observation adds a real theorem or
merely repackages the missing finite-etale producer.

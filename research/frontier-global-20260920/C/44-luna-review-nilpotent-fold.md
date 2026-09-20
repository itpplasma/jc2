# Luna proof audit: C/41 nilpotent fold image

VERDICT: REPAIR

REVIEWED SCOPE:

- Frozen candidate `research/frontier-global-20260920/C/41-nilpotent-fold-image.md`
  at research commit
  `9d31431809138eac0a7aee10e07fcb833bc45c7e` (parent/source pin
  `b9993e8e9bceef11071f0d084b50f81013f7205d`), including the abstract
  nilpotent quotient lemma, its C4 application, and the `t=-1` Burau
  application.
- The C/32 and C/29 results are consumed only as author-proof premises; I did
  not certify either dependency.  C/22's group-theoretic input was checked
  against its scoped independent review C/23, but the marked source adapter is
  not silently promoted.
- The displayed Burau matrices were independently reconstructed from C/35,
  with the row/right-versus-left/rightmost-first convention checked explicitly.
  Faithfulness of the normalized dual affine action was also checked.

FROZEN SOURCE HASHES (SHA-256):

    3eaff7f322f82b32ef7c03968ce052715dbe8a7626d8f230d9862b36825ff5ba  C/41-nilpotent-fold-image.md
    51de3da5d28a0a12b90900f010b1d6fe1be984b4e744995a121fe8f6b200d446  C/32-braid-abelian-quotient-reduction.md
    028e91ebdffd518793ec188c57d644cf73d7a642cf95791f6e7e967ed9eb2245  C/29-affine-family-universal-obstruction.md
    205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9  C/22-braid-strand-image-obstruction.md
    ded6efc1dba1a12a90824d0cbee0466b626390238f7157952f0c385ba4eb35ab  C/23-luna-review-braid-strand-obstruction.md
    d4de86ef0a5c4d8e1257583385e809ca9b08da962b0bcc4c45513fb3685c9429  C/35-full-vector-burau-euler-exclusion.md
    7a88efb9f15d51095ac5cad1a81907a65b7668733941a76a7b4635da14218785  torsion/sage/burau_c4.g
    9c229a0cb9c9dc63f97b4a5e8fa7607d061a1efa775d4af5f3d92ccbf610898c  torsion/sage/burau_covers.g

FIRST BAD BRIDGE:

The first load-bearing gap is C/41 lines 34--43: the affine formulas do not
state which dual-action convention and which normalized-plane coordinates are
being used.  There are two nearby conventions, and they differ by both an
inverse and a sign/order.  C35's frozen replay code acts on row vectors by
`v*M`.  At `t=-1`, with the C35 matrices, one has

    A = [[1,1,0], [0,1,0], [0,0,1]],
    B = [[1,0,0], [-1,1,1], [0,0,1]],
    C = [[1,0,0], [0,1,0], [0,-1,1]].

For `v=(1,0,1)^T`, the genuine left contragredient action is
`ell -> ell*M^(-1)`.  If the normalized-plane coordinate is declared to be
`ell=(x,-y,1-x)`, direct calculation gives exactly

    ell*A^(-1) = (x,       -y-x,   1-x),
    ell*B^(-1) = (x-y,     -y,      1-x+y),
    ell*C^(-1) = (x,       1-x-y,  1-x),

which become the three C/41 formulas in `(x,y)` coordinates.  With this
inverse-dual convention, ordinary rightmost-first composition is correct, and
the literal matrix words

    X = C A^(-1),       Z = B X B^(-1) X^(-1),

induce translations by `(0,-1)` and `(1,0)`, respectively.  Thus the
displayed `(1,0)` is correct under this natural contragredient convention.

For comparison, if one instead uses direct row multiplication on
`ell=(x,y,1-x)`, the same three generator formulas appear, but this is a
right action with `f_(gh) = f_h compose f_g`; the literal matrix word `Z`
then induces `(-1,0)`.  This alternative still gives the same fold subgroup,
but it is not the rightmost-first convention stated in C/41.

This is an exact repair, not a refutation.  C/41 should add the declaration
`ell=(x,-y,1-x)` and `g:ell |-> ell*M_g^(-1)` (or, alternatively, retain the
direct row/right-action convention and change the second translation to
`(-1,0)`).  Without one of these statements the claimed matrix-to-affine
identification is underspecified, although its fold-image conclusion is
unchanged.

A second, scope-level bridge must also be repaired: lines 26--28 and 47--48
make the all-action C4 application sound conditional only on C/32.  The
first condition is supplied by C/22 only under its retained-half-twist and
marked-source hypotheses (the group part is reviewed in C/23); C/32 is then
conditional on its unreviewed C/29 character.  The source adapter and both
author dependencies must remain visible.

EVIDENCE:

1. Abstract lemma.  Let `Q=rho(F)`, `K=rho(L)`, and choose the base point
   fixed by `H`.  If `rho(F)` is transitive, then

       Q_(base point) = Q intersect H = rho(H intersect F) = K.

   Thus `Omega = Q/K`, with no normality assumption on `H` or `L`.  The
   epimorphism `F -> Q` induces `F_ab -> Q_ab`; surjectivity of
   `L -> F_ab` therefore makes `K -> Q_ab` surjective.  If `K` were proper,
   choose a maximal subgroup `M` containing it.  A maximal subgroup of a
   finite nilpotent group is normal of prime index, hence contains `[Q,Q]`.
   Surjectivity to `Q_ab` gives `Q=K[Q,Q]`, forcing `Q<=M`, contradiction.
   Therefore `K=Q`; transitivity then forces `|Omega|=1`.  This part is PASS
   exactly at the written abstract scope.

2. C/32's use is logically the right one but remains conditional.  Once the
   C/22 fold-kernel transitivity gives `HF=G` (equivalently the fold image of
   `H` is all of `B3`), C/32 says that a C4 survivor must have
   `ab(H intersect F)=Z^2`; its stated proof is conditional on C/29.  This is
   precisely the second hypothesis of C/41, not an independently established
   theorem.

3. Field of definition.  At `t=-1` every entry of A, B, C lies in the prime
   field `F_p`.  Over any extension `F_q`, the generated matrix image is the
   same finite group of prime-field matrices.  The distinguished vector
   `(1,0,1)` is fixed by all three matrices.  The normalized plane has
   `q^2` points, but the fold subgroup generated by X and Z is exactly the
   prime-field translation subgroup `F_p^2`, not all of `F_q^2`.  Thus the
   wording “precisely `F_p^2`” is correct for extensions as well.  Under the
   inverse-dual convention above the translations have the signs displayed in
   C/41; under direct row multiplication both signs may flip, with no change
   to the subgroup.

4. Faithfulness.  If a linear map `T` fixes `v` and acts trivially on every
   covector `ell` with `ell(v)=1`, then differences of such covectors give
   every covector annihilating `v`; one normalized covector supplies the
   missing one-dimensional direction.  Hence every covector is fixed and
   `T=I`.  The normalized affine action is therefore faithful (as a right
   action, or as the corresponding opposite-group action).  This justifies
   transferring the computed fold subgroup from affine maps back to the
   matrix image.

5. Independent transient algebra replay (not a repository modification)
   enumerated the matrices generated by A,B,C and their fold subgroup for
   `p=3,5`: image sizes were 216 and 3000, while the fold subgroup sizes were
   9 and 25.  The inverse-dual coordinate convention gives `(0,-1)` and
   `(1,0)` for X and Z, exactly as C/41; direct row multiplication gives
   `(0,-1)` and `(-1,0)`.  Enumerating normalized affine permutations under
   either convention gave the same full image sizes (faithfulness).  The
   three displayed affine formulas satisfy all three B4 Artin relations under
   ordinary function composition.  The algebra is therefore sound once the
   omitted action/coordinate convention is written down.

REPLACEMENT ARGUMENT:

Declare the C35 matrices to act on columns and use the left contragredient
action on covectors, with coordinates `ell=(x,-y,1-x)`.  Then the fold matrix
image is visibly

    I_F = { translation by (r,s) : r,s in F_p } ~= (F_p)^2.

If the repository instead standardizes on direct row multiplication, use the
same argument with the second basis translation `(-1,0)` and leftmost-first
word composition.

Every permutation action factoring through the matrix image has fold image a
quotient of `I_F`, hence abelian and nilpotent.  Under the separate C/22
source conditions and the C/32--C/29 author premise, the abstract lemma
excludes every nontrivial such C4 action.  No stronger theorem is needed.

CONDITIONAL SUFFIX THAT SURVIVES:

After the convention repair and explicit dependency declaration, the complete
conditional conclusion survives: every nontrivial finite transitive action
factoring through the `t=-1` Burau matrix image is excluded by C4, provided
the actual marked source supplies C/22's fold transitivity and C/32's
abelianization conclusion.  The abstract nilpotent lemma itself needs neither
regularity nor normality of the stabilizer.

UNNECESSARY DEPENDENCIES:

- No classification of finite matrix groups is needed.
- The affine plane need not be transitive; only faithfulness and the fold
  subgroup calculation are used.
- Odd characteristic is sufficient as stated, but the displayed algebra also
  works in characteristic two (`-1=1`), if that specialization is desired.

NON-CLAIMS:

- C/32 and C/29 are not independently reviewed here; their author-proof
  status remains load-bearing.
- C/22's abstract group theorem does not by itself certify an arbitrary
  geometric Keller source; its marked-source hypotheses remain separate.
- This does not exclude primitive fourth-root parameters, proper
  nonnilpotent Burau images, arbitrary B4 representations, proper Burau
  orbits, or unrestricted JC2.
- Surjectivity to abelianization does not force equality for arbitrary finite
  solvable (non-nilpotent) groups.

REOPENING CONDITION:

Amend C/41 to state the row/right convention (or the explicit opposite-group
identification), correct the sign/order sentence, and retain C/22 plus the
C/32--C/29 author conditions in the application claim.  Because this is a
substantive source-convention repair, obtain a fresh independent review of
the amended packet before any promotion.


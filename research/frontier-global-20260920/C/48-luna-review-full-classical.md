# Fresh Luna review: C/40 all full-classical actions

VERDICT: REPAIR

REVIEWED SCOPE:

- Frozen research revision: `9d31431809138eac0a7aee10e07fcb833bc45c7e`.
  The C/40 author commit is `0ba3535e522beed03de14988b5b987a5e35e3f91`.
- Target:
  `research/frontier-global-20260920/C/40-full-classical-all-actions.md`,
  Git blob `b1230adfe378334583315058e57d7103e3ceb0cb`, SHA-256
  `098192625aed19e1af48cc2fe7b20010d6e3d2478996ed51b130d2a3c0b716b0`.
- Checker:
  `research/frontier-global-20260920/C/check_classical_exception_counts.g`,
  Git blob `8a7b0e42736f806a69183244cc14840f0d7f5807`, SHA-256
  `ad61ad0b6492bbacf4903db8f8c64049a0d6bdc9659b2405876fe4c4d294c94d`.
- Relevant frozen blobs: C/31 `37ce02085f094335ab722588d6bbdecd57178d13`,
  C/37 `1e3879a3d532326e09ded7661a9500f295034c0d`, and C/39
  `27dae8516f6e256fcc55862dda21729905de164c` (Git blob IDs).
- No C/40 review exists at the frozen pin (tree/name and content searches found
  no review packet). The research checkout was already dirty; no shared file,
  branch, or authoritative state was changed.
- Scope audited: primitive block reduction and scalar-kernel argument; exact
  applicability of Burness--Guralnick (BG) rank-three FPR input; subspace and
  two small-field non-subspace cases; lifting from primitive actions to every
  transitive action; and the conditional C/31 source-Euler consumer.

FIRST BAD BRIDGE:

The first unsupported sentence is C/40 lines 90--91: the proof applies the
BG subsidiary estimate `fpr <= 4/(3u)` for every `u >= 16`. In the cited
primary PDF, Lemma 4.11 (p. 23) states the rank-three conclusion for all
`L_3^epsilon(q)` non-subspace primitive actions, but its proof explicitly
handles `3 <= q <= 13` by computation and then starts the uniform estimate at
`q > 16`; it does not justify the displayed `u = 16` uniform-bound claim.
This is an off-by-one exposition/proof gap, not evidence that the theorem is
false.

REPAIR:

Replace the `u >= 16` sentence by `u > 16`, and handle field size 16 with the
preceding odd-prime argument. Independently, the relevant order arithmetic is:

- split `q=16`: `ord(-t)` divides 15, and `t^4 != 1` leaves orders 3, 5,
  or 15, all with an odd prime divisor;
- unitary `s=16`: `ord(-t)` divides 17, and the same hypothesis leaves order
  17.

For the resulting odd prime-order power `y`, the stated Lemma 4.11 gives
`fpr(y) <= 1/(r+1) <= 1/4`; hence `Fix(a) <= Fix(y)` and a faithful action of
the nonabelian simple socle has degree at least 5, so
`|Lambda|-3 Fix(a) >= |Lambda|/4 >= 5/4 > 1`, and integrality gives at least
2. This exact replacement closes the only identified field-size gap without
strengthening hypotheses.

EVIDENCE:

1. Dependency and source freeze. Running the pinned graph context with
   `--node C_20260921_FULL_CLASSICAL_ALL_ACTIONS --all-deps` reported no
   unknown dependencies. It also correctly reports C/31, C/37, C/39, and
   C/40 as author-proof/review-pending (the context helper is not treated as a
   proof certificate). C/31's frozen SHA-256 is
   `1c604866196e191fabf48e7a8360a365f4f876e95c100ad2f6e273a59a303ca4`;
   C/37's is `42ffd4f107075f4d18d8ab6e51479bdbbf698afd95074ab3623f56f913460b45`;
   C/39's is `a280f689bcccc3eb368bcbc66edfa9f74eee36b396c74b1e5db0c4f937e06012`.

2. Primitive reduction. For `Omega=G/H`, a maximal `K` containing `H` gives
   `Lambda=G/K` and `k=[K:H]`; the equivariant quotient has
   `f_Omega <= k f_Lambda`, hence the displayed inequality (2). The cyclic
   branch is valid: a faithful primitive cyclic action is regular of prime
   degree, and the meridian normally generates the matrix image because the
   standard B4 meridians are conjugate generators. In the noncyclic branch,
   the image of `S=SL3` or `SU3` is nontrivial. A nontrivial central subgroup
   in a faithful primitive action is regular; because it is abelian and
   central, its permutation centralizer is itself, forcing the whole image to
   be abelian, contrary to the perfect socle image. Thus scalar centers die.
   If `R` is the primitive-action kernel, `S intersect R=Z(S)`. For
   `r in R`, the induced central-valued conjugation character on perfect `S`
   is trivial, so `r` centralizes `S`; absolute irreducibility of the natural
   SL3/SU3 module makes `r` scalar. Therefore `R` is exactly the scalar
   center, and `PSL3(q) <= Gbar <= PGL3(q)` or
   `PSU3(s) <= Gbar <= PGU3(s)`. These are almost-simple primitive groups;
   no field/graph automorphism is introduced by this matrix realization.

3. BG applicability. The primary source is
   https://seis.bristol.ac.uk/~tb13602/docs/BG_fpr_final.pdf,
   Definition 4.1, Theorem 4.2, Theorem 4.5, and Lemma 4.11. Definition 4.1
   separates C1/subspace stabilizers from non-subspace actions; Theorem 4.2
   and Lemma 4.11 apply exactly to an almost-simple primitive group with
   socle `L3^epsilon(u)` and a non-subspace point stabilizer. The projective
   groups obtained in step 2 meet these hypotheses. For `u>16`, Theorem 4.5's
   no-exception rank-three estimate gives the stated `4/(3u)` bound. For all
   smaller non-hard fields, Lemma 4.11 itself supplies the prime-order bound;
   no unread Liebeck--Saxl exception list is needed.

4. Field arithmetic and subspaces. An independent enumeration of the relevant
   prime powers gives exactly the hard cases `(split q=9, unitary s=7)`;
   every other field below 16 leaves an odd prime divisor of `ord(-t)` after
   imposing `t^4 != 1`. The projective subspace differences are, respectively,
   `q^2-2q-5`, `(s-2)(s+1)^2`, and
   `(s^2-3)(s^2-s+1)`, all greater than 1 for the theorem's ranges. The
   unitary transitivity needed here follows directly from SU3: isotropic and
   anisotropic lines can be matched by unitary bases, then determinant-corrected
   inside the target-line stabilizer. Split projective transitivity is the
   elementary determinant-correction argument in SL3.

5. Small fields. For q=9 and s=7, `PGL3(9)=PSL3(9)` and
   `PGU3(7)=PSU3(7)`, and `t^4 != 1` forces the projective meridian order 8.
   Its fourth power is an involution. The pinned GAP checker replayed by
   `git show 9d314318:research/frontier-global-20260920/C/check_classical_exception_counts.g | gap -q`
   exited 0 and printed involution totals 2107, 7371, 63, 117 and both strict
   inequalities. A direct GAP character-table query independently finds one
   involution class of size 2107 in U3(7), 7371 in L3(9), 63 in U3(3), and
   117 in L3(3). A direct `MaximalSubgroups(AtlasGroup("U3(7)"))` replay has
   distinct maximal-subgroup orders
   `[129,336,384,2688,16464]`, matching the ATLAS record. The ATLAS-origin
   records are:

   - https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/U3(7).html
   - https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/L3(9).html

   The first two U3(7) orders (16464 and 2688) are the isotropic and
   anisotropic C1 point stabilizers; the remaining orders 384, 336, 129 are
   exactly the non-subspace list. In L3(9), the two order-466560 entries are
   the C1 line/plane stabilizers; the remaining non-subspace entries are
   U3(3), L3(3), and orders 720, 384, 273. The direct coset formula
   `fpr(y,G/K)=|y^G intersect K|/|y^G|` then gives 384/2107 and 720/7371,
   both strictly below 1/3. Since an involution moves an even number of
   points, `N-3 Fix(y)` is positive and even, hence at least 2; `Fix(a)` is
   contained in `Fix(y)`.

   Completeness of these finite maximal-subgroup lists remains an imported
   ATLAS classification premise; neither the pinned checker nor the direct
   GAP replay proves classification completeness. The cited records do display
   the complete lists at the stated group scope. For L3(9), no separate local
   maximal-subgroup enumeration was used.

6. Every transitive action. The primitive quotient argument is not restricted
   to the natural projective action or to a parabolic stabilizer. Every
   primitive quotient is either cyclic, subspace, non-subspace in BG's sense,
   or one of the two explicit hard-field lists. Inequality (2) lifts its
   degree-minus-three-fixed-point lower bound to the original transitive
   action. Thus, after the q=16 repair, the group-theoretic conclusion (1)
   genuinely covers all nontrivial finite transitive G-sets of the stated full
   matrix images.

CONDITIONAL SUFFIX THAT SURVIVES:

For a source satisfying the exact C/31 hypotheses (actual Keller source,
complete divisor D, finite complement cover, finite normalization/open-embedding
and the no-isolated-omission lemma), C/31 supplies
`1=|Omega|-3d+sum n_p`, with `d <= Fix(a)` and `n_p >= 0`. If the actual
marked B4 monodromy factors through the specified finite reduced-Burau image
G, the repaired group theorem yields
`1 >= |Omega|-3 Fix(a) >= 2`, a contradiction. This is a valid conditional
source-Euler consumer. C/31 itself and its source-local dependencies remain
review-pending; an arbitrary B4 permutation representation need not factor
through a chosen Burau matrix image. C39's Chen--Lubotzky--Tiep input only
supplies existential actual full-image parameter families and is not a proof
that every parameter or every B4 monodromy factors this way.

UNNECESSARY DEPENDENCIES:

- C/39 is not needed for the group inequality; it is needed only to assert
  nonempty/existential Burau specialization families.
- C/37's F4/C24 material is not needed here beyond its elementary refinement
  inequality and the displayed Hermitian subspace counts; the latter can be
  checked directly. The target does not need C/37's separate small-field
  vector-orbit claim.
- C/31 is needed only for the conditional canonical-quartic source consumer,
  not for (1).

NON-CLAIMS:

This review does not promote C/31, C/37, C/39, the ATLAS classification, or
the imported BG theorem beyond the exact scopes above. It does not exclude
proper finite matrix images, t^4=1/degenerate parameters, non-Burau B4
representations, arbitrary source geometries, or JC2. No checker PASS line is
treated as proof of list completeness or source applicability.

REOPENING CONDITION:

Apply the explicit q=16 textual repair (or provide a primary-source proof of
the 4/(3*16) estimate), then obtain a fresh review of any changed C/40 blob.
Promotion of the quartic consequence additionally requires an independent C/31
review and an explicit source-to-G action/factorization adapter with the frozen
meridian marking. The group-theoretic all-transitive-action result itself is
otherwise sound at the stated full-classical scope.


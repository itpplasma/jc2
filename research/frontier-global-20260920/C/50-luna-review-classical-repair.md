# Fresh bounded review: C/40 q=16 repair

VERDICT: PASS

REVIEWED SCOPE:

- Repaired worktree file
  `research/frontier-global-20260920/C/40-full-classical-all-actions.md`
  in `/tmp/jc2-sol-wave-20260920`.
- Frozen base commit:
  `916f4ff2ca0ff1f8d6599a99c4a94d17177d5345`.
- Repaired file SHA-256:
  `6b2e46d5a18e37eb343447f0a13eae4314160c79b190a14aef80a10ffd48b9f5`.
- Worktree patch SHA-256 relative to the base:
  `a735de9de64d01b11a5c44279283d34927dcca95001babe9f2f26653be1cbbd1`.
  The patch is 7 insertions and 2 deletions, confined to the prior endpoint
  gap.  No repository files were changed by this review.
- Scope is limited to the repaired `u=16` branch and the applicability of the
  cited Burness--Guralnick (BG) rank-three lemma; the prior full C/40 audit is
  not duplicated.

FIRST BAD BRIDGE: none in the repaired delta.

EVIDENCE:

1. The repair changes the subsidiary BG estimate from `u>=16` to `u>16`,
   matching the primary proof.  The uniform estimate then gives
   `N(1-4/u)>15/4>1` for `N>=5` and `u>16`.

2. At split field size `q=16`, the multiplicative group has order 15.  Since
   the projective meridian ratio is `-t`, `t^4!=1` excludes ratio order 1 and
   leaves orders 3, 5, or 15.  At unitary size `s=16`, the norm-one group has
   order `s+1=17`; the same hypothesis excludes order 1 and leaves order 17.
   Thus in either endpoint case the projective meridian has an odd
   prime-order power `y`.

3. BG Lemma 4.11 states, for every `G0=L_3^epsilon(u)` and every
   non-subspace primitive point stabilizer, that a prime-order element of
   order `r` has `fpr(y)<=1/(r+1)`.  The C/40 scalar-kernel argument places
   the primitive quotient between `PSL3(u)` and `PGL3(u)`, or between
   `PSU3(u)` and `PGU3(u)`, so these are exactly the lemma's almost-simple
   rank-three hypotheses.  The primary paper is:
   https://seis.bristol.ac.uk/~tb13602/docs/BG_fpr_final.pdf
   (Definition 4.1, Theorem 4.2, Theorem 4.5, Lemma 4.11).

   The paper's proof of Lemma 4.11 explicitly starts its subsidiary
   `4/(3u)` argument at `u>16`; it omits `u=16` from that proof subdivision.
   The repaired C/40 text does not reuse that subsidiary estimate at 16.  It
   invokes the stated prime-order conclusion of Lemma 4.11, which is the
   correct imported theorem at the written scope.  If the project later
   requires reconstructing BG rather than accepting the primary theorem as an
   input, the paper's q=16 proof omission would need a separate direct check;
   it is not a remaining logical gap in this scoped repair review.

4. Since `Fix(a) subset Fix(y)`,

       fpr(a) <= fpr(y) <= 1/(r+1) <= 1/4.

   A faithful action of the nonabelian simple socle has degree `N>=5`; hence

       N - 3 Fix(a) >= N/4 >= 5/4 > 1.

   The left side is integral, so it is at least 2.  This proves the missing
   endpoint bound on the primitive quotient, and the unchanged maximal-block
   inequality (2) lifts it to every nontrivial transitive action.

5. Coverage is complete at the repaired boundary.  The smaller split fields
   are `7,8,9,11,13`, and the smaller unitary sizes are `4,5,7,8,9,11,13`.
   The text handles all except the already isolated hard cases split `q=9`
   and unitary `s=7`; those retain the explicit involution/maximal-subgroup
   treatment.  No field-size 16 case is left in the old `u>=16` branch.

REPLACEMENT ARGUMENT: none.  The controller's endpoint replacement is exact:
use the BG prime-order bound at `u=16`, and reserve `4/(3u)` for `u>16`.

CONDITIONAL SUFFIX THAT SURVIVES:

The full-classical group inequality (1) survives for the stated split and
unitary image hypotheses, conditional on the imported BG lemma and the finite
maximal-subgroup data already recorded in the prior review.  The C/31 Euler
consumer remains conditional on its source adapter and review; this packet
does not promote it or prove anything for proper Burau images.

UNNECESSARY DEPENDENCIES:

- No new C/39 input is needed for the q=16 repair itself.
- No new enumeration or GAP replay is needed for the endpoint; only cyclic
  field-group orders and the cited BG prime-order bound are used.

NON-CLAIMS:

- This is not a fresh audit of the scalar-kernel reduction, ATLAS list
  completeness, C/31, C/37, or C/39; those remain under the prior review's
  stated qualifications.
- The review accepts BG Lemma 4.11 as a primary literature input.  It does
  not independently fill the source paper's omitted q=16 proof subdivision.
- Proper finite images, degenerate `t^4=1` parameters, arbitrary B4
  representations, and unrestricted JC2 remain outside scope.

REOPENING CONDITION:

Reopen this repair only if the exact repaired blob changes, if the BG lemma is
required to be reproved rather than imported, or if a source-to-full-classical
factorization hypothesis is broadened.  Any such change needs a fresh review
of the resulting blob.



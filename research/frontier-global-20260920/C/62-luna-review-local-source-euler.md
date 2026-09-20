# Fresh Luna review — C/31 local retention and source Euler

VERDICT: REPAIR

REVIEWED SCOPE: the general affine-open/local-retention adapter (1), the
absence of additional smooth exceptional strata, the Euler stratification
(2), and the canonical-quartic equation (3).  The quartic arithmetic was
checked conditional on the separately stated C/30 local subgroup transport.
This review does not certify C/21's marked peripheral transport, C/30's
analytic path computation, C/29's character proof, or any universal B4
conclusion.

FIRST BAD BRIDGE: the affine-family suffix infers `(n_-,n_+,n_0)=(1,1,0)`
without first handling the allowed case `R=emptyset`.

EVIDENCE: source-pinned reconstruction of the finite normalization and local
analytic one-sheet components; the reviewed C03/C04b affine-open result;
smooth-stratum local cyclic-cover analysis; exact Euler arithmetic; and an
independent finite-state check of the affine fixed-set intersections for
`n=2,...,10`.

REPLACEMENT ARGUMENT: split `R=emptyset` (then `1=mu=n^2`, impossible) from
`R!=emptyset` (then c-invariance gives `R=Fix(a)` and the displayed
intersections yield the existing contradiction).

## Frozen inputs and ownership

- Research repository: `/home/ert/proj/jc2`.
- Frozen source pin: `916f4ff2ca0ff1f8d6599a99c4a94d17177d5345` (`origin/main` at
  the check).  The requested C/31 file is blob
  `37ce02085f094335ab722588d6bbdecd57178d13`, SHA-256
  `1c604866196e191fabf48e7a8360a365f4f876e95c100ad2f6e273a59a303ca4`.
  C/31 is added at this pin; its recorded `f6628f...` base is the parent
  checkpoint, not a competing version of the file.
- Relevant pinned SHA-256 values: C/03
  `0ad3c6510bf154b5c16f73513047477d8f5ed40586f0f339eb814abce6cfe302`,
  C/04b `07a61ab6f3a40e764e4c847dcf7afe3bac6c00f3ce14d9930f11ec5e5beb5f03`,
  C/30 `ef634b830f326aeac56cb63643951dfbbe867dacb1223eb459b27f1621161b32`,
  and C/21 `74e0e005f1b2b93dbd0a99fa159dd6cc5eef4655d73bfe72e05d936e22eeb3de`.
- The research worktree has unrelated untracked files, so all review inputs
  above were read with `git show 916f4ff2:<path>`.  No C/31-specific review
  artifact, lease, or running C/31/local-retention process was found before
  starting this audit.

## General adapter: passed in scope

The affine-open premise is available at the required strength.  C/03's lemma
and the independent C/04b review apply to the actual situation: the finite
normalization (Y\to\mathbb A^2) is normal and separated, the Zariski--Main
image of the affine source (X) is a dense open, and

    X = Y \ M

with (M) exactly the union of missing prime divisors.  Thus there is no
unrecorded codimension-two omission.  Since (U\to V) is the complete finite
cover over (V=\mathbb A^2\setminus D), the restriction of (Y) over (V)
is that cover; every missing divisor has one-dimensional image and hence maps
onto a component of (D).

The potentially dangerous retained/missing crossing in the proof of (1) is
also controlled, but the analytic argument should be read explicitly as
follows.  For a small normal analytic ball (B) at (q), put

    Y_B = (Y\times_{\mathbb A^2}B)^{an},  B^o=B\setminus D.

The finite etale cover (Y_B|_{B^o}\to B^o) has one connected component for
each local monodromy orbit.  A label fixed by the whole local group gives a
degree-one component.  Its closure is an irreducible component of the normal
analytic space (Y_B); it is normal, finite and birational over the normal
ball (B), and therefore is (B) itself.  Distinct normal components are
disjoint.  Consequently a missing divisor cannot meet this one-sheet
component at (q) “silently”: either it is a divisor of that same section,
in which case the corresponding branch label is not in (R_b), or it lies on
another disjoint local component.  The affine-open lemma excludes a residual
isolated missing point.  This proves the claimed bijection

    f^{-1}(q)  <->  Fix(rho(G_q)) intersect intersection_b R_b.

This also resolves the same-analytic-branch cusp issue needed by a later pair
intersection formulation.  If two transverse-slice meridians lie on the one
irreducible cusp branch (b), then for a label in `Fix(rho(G_q))` the section
above extends over all of (B).  The pullback of (M) to that section is a
union of target divisors.  Its intersection with the irreducible branch (b)
is therefore either all of (b) or only the other-branch intersection at
`q`.  Retention at one smooth point of `b` is consequently equivalent to
retention at every smooth point of `b`, and transport between the two local
slice meridians preserves the test on `Fix(rho(G_q))`.  This does not assert
equality of arbitrary retained-label sets outside the local fixed set, nor
does it replace the separately reviewed marked transport.

At a smooth point of (D_i), the local model is a finite cover of

    (Delta^* x Delta) -> (Delta^* x Delta).

The cyclic meridian decomposes it into local cycles; the fixed cycles are
exactly degree-one sections.  The preceding normal-component argument shows
that a retained section cannot disappear at an isolated smooth value.  Thus
`f^{-1}(D_i^o) -> D_i^o` is a finite covering of constant degree (d_i),
including the possible degree-zero case.

Euler additivity and finite-cover multiplicativity therefore give, without an
extra smooth-exception list,

    chi(X) = mu*chi(A2\D) + sum_i d_i*chi(D_i^o) + sum_q n_q.

For component normalizations (A^1), the displayed formulas
`chi(D_i^o)=1-beta_i` and
`chi(A2\D)=1-sum_i(1-beta_i)-|Sing(D)|` follow by normalization-point
counting.  No ramification-index substitution is being made at singular
fibres.  This is a valid general source-to-counting adapter under C/31's
complete-cover, finite-normalization, and affine-source hypotheses.

## First bad bridge in the quartic suffix

The first unsupported implication is in lines 124--143 of the frozen C/31
text.  It assumes only

    R subset Fix(rho(a)),  R invariant under <a,c,ba^2b>,

but then asserts the affine-family counts

    n_- = 1,  n_+ = 1,  n_0 = 0.

The c-invariance argument proves that every **nonempty** `R` is all of
`Fix(a)={(0,y)}`.  It does not prove that `R` is nonempty.  For `R=emptyset`
all three local counts are zero, so the displayed computation is not the one
that applies.  This is a suffix gap, not a failure of the general formula.

## Exact repair

Split the affine-family argument:

1. If (R=\varnothing), then all (n_q=0), and (3) gives
   `1=mu=n^2`, impossible for `n>=2`.
2. If (R\ne\varnothing), c acts on `Fix(a)` by the transitive translation
   `y -> y-1`, so (R=Fix(a)).  Direct fixed-set calculation gives

       Fix(a) intersect Fix(b) = {(0,0)},
       Fix(a) intersect Fix(c^(-1)b c) = {(0,1)},
       Fix(a) intersect Fix(c) = emptyset.

   Hence `(n_-,n_+,n_0)=(1,1,0)` and (3) becomes
   `1=n^2-3n+2=(n-1)(n-2)`, which has no integer solution `n>=2`.

An independent direct finite-state check for `n=2,...,10` reproduced these
three intersections and the two-case conclusion; the identities themselves
are immediate for every modulus.  The trivial modulus-one consistency check
uses the actual identity-source retained set (the singleton), not the empty
case.

## Conditional suffix and non-claims

After this case split, the all-modulus affine-family exclusion is sound
conditional on the stated C/30 local subgroup words and on the actual
peripheral/branch-label transport.  C/31 itself does not review those marked
transport inputs.  The general adapter does not exclude arbitrary finite
transitive B4 actions, does not prove C4 or C5, and does not prove JC2.

UNNECESSARY DEPENDENCIES: C/03's plumbing and C/21's centralizer calculation
are not needed for the general local count; C/29's character argument is not
needed for the repaired affine arithmetic (only its explicit action and
peripheral-invariance input are used).

REOPENING CONDITION: reopen if an application uses a non-affine source,
omits completeness of the finite cover over (A^2\setminus D), labels only
cycle sizes rather than actual normalization components, allows isolated
omitted points, or supplies the quartic branch transport without an explicit
retained-label convention.  A promotion of the quartic consequence should
record the `R=emptyset` case split and a fresh review of C/30/C/21 transport.

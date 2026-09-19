# Independent Luna Max review — q=3 conditional leaf hard stop

19 September 2026. **REPAIR WITH SCOPE.** This is a fresh review of
65-q3-conditional-leaf-fixed-cell-hard-stop.md. I did not author note 65
(my earlier author lane was note 64). This review changes neither PLAN nor the
proof graph and makes no Keller, source-bridge, JC2, or unrestricted q=3
claim.

## Frozen review packet

The current main used for this review is

    8121cc2ad241ce2ecf2409ef2c43e033cf4e5cb8

Note 65 is currently an untracked worktree file. Its current digest and
null-to-file binary-patch digest are

    dda139cc2b848474552c9a0925bbc8990573cf2c05e66776e55be49117d4ed15
    a1f6d2acf3ce1d7aa887475450e168f59e38cf098ac77bbc30c7cb8b8bb3d6db

The six cited input bytes are unchanged and match the hashes recorded in note
65:

    1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4  research/r24-common-prefix/13-q3-smallest-source-polar-budget.md
    a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0  research/r24-common-prefix/check_q3_smallest_polar_budget.py
    457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9  research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md
    960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a  research/r30-general-polar-rules/42-q3-two-one-one-one-one-fiber-delta-closure.md
    df50b03c5723a3849a8bede9324798283537eba3892c6c936abb116da2782d75  research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
    e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079  research/r30-general-polar-rules/43-q3-two-one-one-one-one-fiber-delta-luna-review.md

The tracked cited-file patch digest relative to current main is the empty
diff, with SHA-256

    e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Note 65 records an older worktree revision
 b4a6029d63625b9309390851aba57ba5fcbbdbe3. That provenance is stale, but
there is no cited-byte drift: the six listed hashes reproduce exactly.

## Repair record

Following this review, note 65 was repaired without changing any mathematical
formula, hypothesis, checker, or replay receipt. Its `[2,1,1,1,1]` section
now distinguishes the globally first source-to-chart/passport and
normalization bridge from the packet-local fixed-budget,
submersion/reduced-fiber, finite-contact, and fiber-normalization premises.
The proposed next action now labels the latter as packet-local while retaining
the global bridge as the prerequisite. The repaired note hash and
null-to-file patch hash are the two values recorded above.

## Exact replay

Both commands requested by note 65 were rerun from the frozen bytes:

    python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
      PASS R27 smallest-q3 polar budget
    python3 research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
      PASS R30 q3 [2,1,1,1,1] position-honest fiber/delta filter

Both cited checkers also pass Python compilation. The replays are exact
computational corroboration, not a replacement for the hypotheses retained
by the candidate notes.

## Audit of the two dispositions

### Squarefree [1^6] row

The literal normalized packet-13 calculation is supported under its displayed
conditions: lambda=b1+d0 is nonzero, the opposite face A0 is squarefree,
the gradient polars have no common component, and the affine submersion
condition is available. The cited packet/review give the two local polar
orders 27 and 30 and the Bezout remainder 81-27-30=24. Note 65 correctly
does not promote this to an independent source theorem.

The first unsupported implication for an end-to-end use is the
source-to-chart/normalization bridge: an intended passport source is assumed
to reach alpha=1, A0(W)=W^2, the displayed native bands, and the
lambda=b1+d0 leakage normalization by legal operations. Review 19 identifies
that same bridge as open. No resultant replay can close it. The note 65
disposition, CONDITIONAL rather than INDEPENDENT-PASS, is therefore accurate.

### [2,1,1,1,1] row

The literal position-honest leaf also replays correctly. With
A0=(u-a)^2 product_j(u-cj) and separated roots, the checker verifies
gcd(A0,A0')=u-a, the exhaustive B0 contact split, the simple/double
B0(a)=0 pivots, exact fiber bidegree (4,6), the corner identities, and the
arithmetic

    delta_infinity=6,
    away capacity <= 15+2-1-6=10,
    fixed contact 24 gives delta_a=floor(24/2)=12.

Review 43 accepts this bounded fiber/delta contradiction while explicitly
retaining lambda nonzero, submersion/reduced-fiber, finite-contact, and
fixed-budget hypotheses. Thus note 65 is right that more coefficient
casework does not repair the leaf, and that no bridge-free promotion follows.

There is one dependency-order repair to note 65. Globally, for an arbitrary
q=3 source, the source-to-chart/passport and normalization bridge is earlier
than all fixed-cell hypotheses; it is the same open bridge identified for the
[1^6] row and in note 56/57. Only after that packet placement is granted is
the first *packet-local* unsupported premise the inherited fixed 24-unit
opposite-face budget together with affine submersion/reduced fibers, finite
contacts, and the legal fiber normalization used by the delta argument.
Note 65's local hard-stop diagnosis is correct, but its phrase “first
unsupported implication in the end-to-end exclusion” and its proposed next
action should explicitly retain this earlier global source bridge.

The reduced-bidegree normalization inequality used in note 42 is not an
additional algebraic mismatch in this audit: review 43 accepts it only at
the displayed fiber scope. Its applicability still depends on the retained
packet geometry.

## Verdict

    VERDICT: REPAIR WITH SCOPE
    REVIEWED SCOPE: exact hashes, both exact checker replays, the normalized
      squarefree 27/30/24 leaf, and the position-honest [2,1,1,1,1]
      24-versus-10 fiber/delta leaf.
    REPAIR: distinguish the globally first open source-to-chart/passport
      bridge from the [2,1,1,1,1] packet-local budget/submersion/reduced-fiber
      prerequisites. No algebraic repair is required.
    CONDITIONAL SUFFIX: after the normalized packet and all retained
      hypotheses are supplied, both dispositions in note 65 stand; the
      squarefree row is conditional and the [2,1,1,1,1] row is a bounded
      conditional fiber/delta exclusion.
    NON-CLAIMS: no source bridge, arbitrary-passport result, collision or
      lambda=0 closure, other q=3 cells, Keller/JC2 conclusion, or PLAN/graph
      promotion.

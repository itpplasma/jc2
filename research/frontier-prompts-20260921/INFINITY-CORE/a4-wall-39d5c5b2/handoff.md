# A4 wall: reviewer handoff

Reader: the independent mathematical reviewer and the coordinating agent.
The requested review is the actual cap/tube attachment, not a generic
specialization theorem. The author has no commit or promotion authority.

LIVE SHA:
`ea118a912e1cfb950374ce3def51fba4cc0391b9` (main and origin/main at freeze).
The changes since authoring base `f9e5badf` concern rational exceptions,
UNION-CORE and authoritative integration; the six consumed source blobs
below are unchanged. No other author's new result is imported as reviewed.

TARGET:
For the literal six-sheet curve
`P=s^4-s^6`,
`Q_d=s^9-3s^7/2+3s^5/8+(19/64+d)s^3+(-3/32-2d)s`,
at `d=45/64`, construct the three selected local groups using connectors
in one actual normal-circle tube and prove that they generate the affine
complement group. Apply only when this is the complete reduced nonproper
divisor of an actual polynomial Keller source.

STATUS:
AUTHOR-PROOF; independent reconstruction and applicability review pending.
The exact algebra/control checker succeeds. It does not certify topology.

NEW RESULT:
The actual six punctures over `0<x<4/27` have positions
`+/-A(x), +/-iB(x), +/-C(x)` with `0<A<C`, `B>0`. This strict inequality
continues to hold at the A4 wall; only its endpoint vanishing order changes
from three to five. An explicit rounded-rectangle hub contains four
punctures. Actual local endpoint balls attach as caps containing one inner
and one outer puncture each. Their fibre stems and normal-tube connectors
differ by loops inside the hub. The hub group image is exactly the smooth
central local image `H`, so each correction belongs to `H`, a stronger
certificate than `H N_G(K)`. Van Kampen then gives same-tube generation.

The same proof covers the infinite REAL ray `d>=45/64`. The wall has two
isolated A4 points, a smooth centre, eight other ordinary nodes, and its
actual `(3,17)` infinity branch with line contact nine. No branch or node
is removed. The real ray includes `d=1`, which can supply a direct seed
for a separately reviewed marked-continuation theorem. The older seed
and earlier marked-continuation packet are not logical dependencies here.

FIRST OPEN IMPLICATION:
Within this bounded target the author claims a proof; the first unreviewed
geometric step is the disk-bundle/cap/tube construction in sections 4--5.
In particular independently reconstruct that the same hub contains both
comparison loops, and that no adjustment of the endpoint disk's isotopy
class or arbitrary rewhiskering is hidden there. Outside the real ray,
actual connector-controlled generation remains unproved by this packet.

DOWNSTREAM CONSUMER:
Reviewed C/300, with C/201--202 and C/284--285. The three selected points
are unibranch on the one irreducible A1-normalized component, so their
component-point graph is a star. The constructed one-tube connectors are
admissible for C/300's retained-sheet intersection. Joint generation then
contradicts transitivity for source degree `mu>1`. Projection degree six
is not identified with `mu`.

EXACT CONTROLS:

- Positive polynomial certificates: both exact corridor factorizations,
  positivity decomposition, fifth-order endpoint gap, isolated selected
  fibres, primitive `(2,5)` endpoint jets, complete collision resultant and
  original projective infinity expansion.
- Boundary mutation: at `d=44/64`, `r=9/10`, the cleared inner/outer
  difference is `160971/1000000>0`, while at `r=0` it is `-39`.
  The actual straight corridor develops a collision. This does not refute
  another correctly based construction below the wall.
- Wrong-frame control: the pure braid `sigma^4` changes the image of
  `<H,K>` from S3 to order two under the specified representation, while
  preserving the relevant labels and meridian conjugacy types.
- Full local braid control: reflections `i -> -i`, `i -> 1-i` on Z/5
  satisfy the A4 five-half-twist relations and fail the A2 three-half-twist
  substitution. This is a local-group control, not a Keller realization.

RESIDUAL CLASS:
THIS packet leaves every complex parameter outside the real ray
`[45/64,+infinity)` untreated. Of the separately computed thirteen-value
exceptional envelope only `45/64` lies on the covered ray. No all-but-four
family exclusion, universal wall-crossing theorem, or JC2 conclusion is
asserted.

FILES:
`proof.md`, `check_controls.py`, `handoff.md` in this directory only.

COMMITS:
None by this worker. No stage, commit, push, authoritative-state edit,
independent-review edit, other worktree, or remote computation was made.
The coordinator owns integration after review.

REVIEW REQUEST:
Reconstruct the literal geometric attachment and common tube independently.
Audit the fibre-surjection proof and the complete-source application.
Challenge the cap overlaps with the actual fifth-order endpoint motion;
do not replace that motion by labelled subsets. Confirm the exact real-ray
scope and keep it separate from the all-parameter family question.

## Frozen candidate

SHA-256:

    proof.md
      5754733117e92e3df38b2a2c26f938b465a29b201d3e36c77c8dcac37b6e4d39
    check_controls.py
      081d5f849eca49265fa615ab00c0d0a281ab9a84f4b44cd3644715249b10a0e3

Uncommitted patch SHA-256:
`475a861aacef3e112e5c2ac99660097a0b367e74f99444f9a7412d42b9afcc38`.
This is the byte concatenation, in the displayed order, of
`git diff --no-index -- /dev/null <path>` for `proof.md` and
`check_controls.py`, run from the repository root with their full
repository-relative paths. This metadata handoff is excluded to avoid a
self-referential digest. Exact base plus patch is the review input.

## Consumed source pins

All paths below begin `research/frontier-global-20260920/C/`.

    forest-local-core-source-euler-20260921.md
      bace602c578ce2d35788893056cd5ed50513f3450eb9f31c39322e3dba8a75de
    300-luna-review-forest-local-core-source-euler.md
      0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187
    284-heavy-r1-tube-frame-repair.md
      0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7
    285-luna-review-heavy-r1-tube-frame-repair.md
      8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5
    201-actual-keller-source-interface.md
      1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    202-luna-review-actual-keller-source.md
      ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236

The source proofs/reviews were read, not inferred from their filenames.
The contextual query
`scripts/proof_context.py --node C_20260921_SIX_SHEET_MARKED_CONTINUATION --deps 1`
reported 804 nodes and no unknown dependency, with dependency certification
false. It was used as a context index, not as proof or promotion evidence.
The old endpoint-refinement failure was retained as the wrong-frame guard.

## Execution receipt

Command, executed twice successfully:

    python3 research/frontier-prompts-20260921/INFINITY-CORE/a4-wall-39d5c5b2/check_controls.py

Observed output:

    PASS: literal uniform ray inequalities; fifth-order A4 gap; below-wall mutation
    PASS: isolated selected preimages, smooth centre and actual (2,5) endpoints
    PASS: complete finite collision divisor; actual infinity (3,17), line contact nine
    PASS: wrong-frame subgroup control and D5 full-A4-braid/A2 mutation
    Python 3.14.6; SymPy 1.14.0
    LIMIT: no independent audit of disk/tube construction or Keller applicability

The oracle derives divided differences and local expansions from the
literal polynomials and checks independent displayed identities; it does
not merely inspect repository labels. Repetition is not independent review.
The writing skill's heading/prose checker returned PASS for the proof and
handoff. The three no-index whitespace checks emitted no diagnostics;
their exit status one records a new-file diff, not a theorem check.
The shared full gate was not run: its files are concurrently modified
outside this worker's scope. The coordinator must decide its integration
checks. No execution or proof status beyond the stated receipt is claimed.

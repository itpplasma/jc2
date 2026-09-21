# CI-04c frozen author handoff

Freeze: 21 September 2026, 22:00:55 UTC (22 September in Vienna).
Author: Astra continuation. Status: AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED;
fresh independent review pending. No self-review or promotion is claimed.

The universal CI-04b numerical discriminant implication is refuted by an
explicit 140-vertex skeleton with `mu=16`, `det(L)=-1`, signature `(1,139)`,
and `disc(<A,B_Q>^perp)=256=mu^2`. All 29 listed conditions pass, including
the global canonical square. This is not a Keller map. The underlying
boundary compactification is constructed; the two polynomial functions
and their simultaneous morphism are not.

## Frozen inputs

Base commit:

    84f723efcc328809461cc15d68ddd2a7e3c7a6a7

The exact reviewed author files are these four additions under this directory:

    01-frontier.md
    02-result.md
    build_counterconfiguration.py
    verify_counterconfiguration.py

Their combined addition-patch SHA256 is

    388911efb0cac896643841ece02ec1d3ffcb9fd4a1ef036d876180b721c932d8

The hashed stream is 41,967 bytes: concatenate, in the order above, the
stdout of `git diff --no-index --binary -- /dev/null PATH` run from the
repository root, with each `PATH` the full repository-relative filename.
Each command exits one because it prints an addition. This handoff is
excluded to avoid a self-referential digest. An uncommitted hashed patch
is the reproducible review input.

File SHA256 values:

    6791711644a0edd0ba2520e95a328b438a4e89770587b759c7b6342db62fbdea  01-frontier.md
    e7a1860af8ee98e975739ed83e4e9344801dad4e33bcb165180d4ef94e869c35  02-result.md
    ce04783d2d95b6a22a648c2f695f8bbe7d59a1a4e424230c7ceca47722ee390e  build_counterconfiguration.py
    53aa439399c78bef2f135d5c05ff554b602dab2d12a35b54871a062c406c404d  verify_counterconfiguration.py

The complete initial CI-04b packet and both reviews were read. During the
task, the coordinator corrected the Chau branch-count import. The changed
dependency was read and pinned as follows:

    CI-04b/02-result.md current Git blob:
      4e57d1091d8a1a109d75d3c829b1e68423697d82
    SHA256 of git diff --binary BASE -- CI-04b/02-result.md:
      4e1fe28afb3d5f2866ade8afe6d3433227803100834921a89e8444fd3afabc13
    CI-04b/review-independent-20260921/review.md Git blob:
      c16ae4ed68124936985acd4ad23651c97b1a718d
    CI-04b/review-luna-repair-20260921/review.md Git blob:
      9616a840c8f8d2310f3576bd5557f13157bc5d4a

Here `CI-04b` abbreviates the sibling directory
`CI-04b-joint-pole-sections`. The candidate satisfies `b_p=b_q=8`, so it
remains in the both-large subcase after the correction. No source class
covered by an earlier Stein theorem is reopened.

Primary literature: Borisov, *Frameworks for two-dimensional Keller maps*,
EJC 27(3) (2020), P3.54, published author PDF at
`https://people.math.binghamton.edu/borisov/documents/papers/Frameworks_EJC_final.pdf`.
Its streamed bytes have SHA256
`e8058e3aa7968198880031171ebc94242bca0016b57705e22771ac2e7147a855`.
Read depth and exact pages are recorded in `02-result.md`; no canonical
literature registry was changed.

## Executed certificate and controls

Command from the repository root:

    python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/verify_counterconfiguration.py

Exit status: zero. The complete named checks were:

    PASS tree
    PASS integral labels
    PASS pole roles
    PASS section attachments
    PASS D and VF attachments
    PASS reduced VF contract
    PASS section reduction
    PASS all fibre and degree rows
    PASS two isotropic fibres
    PASS adjunction
    PASS effective ramification
    PASS ramification roles
    PASS corner resonance
    PASS section forced defect
    PASS strict missing-sheet budget
    PASS pole budgets
    PASS counterexample branch counts
    PASS common D slope
    PASS star identity
    PASS summed star identity
    PASS genus
    PASS canonical square
    PASS signature
    PASS unimodularity
    PASS negative corner form
    PASS negative VF form
    PASS complement orthogonality
    PASS complement discriminant
    PASS negative complement

Metrics:

    r=140, mu=16, det=-1, signature=(1,139,0),
    K2=-130, KA=KB=12, corner determinant=67108864,
    L0 discriminant=256, L0 signature=(0,138,0).

Controls:

    M1_POSITIVE_CONTROL True
    MU3_NEGATIVE_CONTROL ['canonical square', 'unimodularity']
      K2=0, KA=KB=-2, det=-3, signature=(1,7,0), L0 discriminant=27
    MUTATION D lambda REJECTED True by adjunction
    MUTATION section pole REJECTED True by all fibre and degree rows
    MUTATION VF weight REJECTED True by adjunction
    MUTATION D weight REJECTED True by unimodularity
    FAILS 0 []

The verifier has no third-party dependency. Coefficient field is `Q`, with
integer input labels. Vertex order is the fixture insertion order; the
integral complement basis has corners and VF first, section differences
second, then the corrected D vertex. There is no saturation, localization,
search bound, modular inference, or floating-point step. Every denominator
in the Schur calculation is a nonzero rational pivot; zero-diagonal cases
are handled by an exact two-by-two symmetric pivot.

Additional executed checks, all exit zero:

* The blowup generator and the closed table give identical labelled
  vertices and edges. Its operation ledger contains 141 blowups and two
  blowdowns. This checks provenance agreement, not an independent theorem.
* The generator's direct integer-matrix computation gives determinant
  `-1`, `A2=B2=0`, `AB=16`, `K2=-130`, `KA=KB=12`, componentwise adjunction,
  and all corner resonance inequalities.
* The separate infinity-block calculation gives `det(H)=-8` and root
  cofactor `5`. The displayed 24-term continuant gives `D_23=5/9`,
  `D_24=-8/9`; the removed-branch determinant product is `9`.
* The writing skill's heading/prose checker passes both Markdown proof
  files. `git diff --check` passed for the changed CI-04b dependency.

Full repository gate and Lean were not run by this worker. Shared gate
scripts were already dirty and are outside this worker's ownership; the
coordinator retains repository integration and promotion. No existing
file outside this directory was edited, and no commit or push was made.

## Review request and next implication

Request fresh Luna reconstruction of the exact integer certificate and its
fit to the corrected CI-04b contract. Check the two-point tail operation,
all role/ramification rows, the `[-3]` VF cluster, the canonical square,
the block determinant `2*(-8)+3*5=-1`, and the distinction between a
realizable weighted boundary and an actual joint Keller morphism.

The first failed bridge is numerical admissibility implying
nonunimodularity. Retain S.1--S.4, the identity system, the discriminant
formula, and the finite enumeration at their scopes. If this author
refutation passes review, retire that universal numerical implication.
The next mathematical task is an additional source-faithful obstruction
to simultaneous polynomial pencils or a different mechanism; neither a
larger arbitrary search cap nor a revised proof of the same false
numerical statement can supply it.

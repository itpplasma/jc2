# Frozen author packet and execution receipt

21 September 2026. This freezes an uncommitted but reproducible author
candidate. No commit, staging operation, source-status promotion, full gate
or Lean run was made by this worker.

Task base: `e7d79aaddf7507e4dc7a875f01980348182a70d0`.
Freeze base, read from both local HEAD and remote main:
`9bd39d2f2a72c5efe857b325cf759927806ebc99`.
The load-bearing source files listed below had no committed differences
between those revisions. Their live hashes were checked separately.

## Exact candidate bytes

All paths below are inside this packet. This receipt is excluded from its
own candidate digest; it contains no additional mathematical premise.

| File | SHA-256 |
| --- | --- |
| README.md | `7c1d22de079d20b0a35d5660d0a58418a7f4c1631319a6a8501b502b44d68e26` |
| affine-control.md | `138e290c15d230bdf92bd4660e676c6a528af05f1d092368b1c17c2292cd561b` |
| check_arithmetic.py | `e27817075f1fb9b697d04bcceac72c865f52e1608eb5203a29ee2b0660e70c73` |
| proof.md | `a17c1a14af30b44638d667b880ea16a223711c6b141863dca545a0409a86923e` |

Exact concatenated worktree patch SHA-256:

    befe07163582535642fc9a95145f619293efb12756467a2bfc817ce01e7b0bde

Construction: from the repository root, concatenate the output of
`git diff --no-index --binary -- /dev/null PATH` for the four files above,
in the order README, affine-control, check_arithmetic, proof, with PATH the
full repository-relative packet path. Hash the resulting byte stream.
Every candidate file is a new untracked addition relative to the freeze
base. The diffs' exit status one indicates additions, not an execution
failure. No unknown worktree state or other worker's patch enters this hash.

## Direct source pins

| Source | SHA-256 |
| --- | --- |
| C/201-actual-keller-source-interface.md | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| C/202-luna-review-actual-keller-source.md | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/126-luna-review-t123-branch-separation.md | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/31-local-retention-and-source-euler.md | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| slack-one-445e31a3-astra/03-marked-collar-repair.md | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| rank-zero-source-ee44446a-astra/proof.md | `703b90756dd90dfa718a2f7ad096c441b067ca6c404c4460eea745f105bd1a27` |
| rank-zero-source-ee44446a-astra/review-stein-trace-20260921/review.md | `74680e4f0f5ecb8987e30e621898117dd4b8bbd9cd1ee25310f805bb76b9c887` |
| T123/actual-gluing/07-global-transfer-and-six-cap-patterns.md | `34b64bece580e48f5dd6b912adc90ddb7292aa865e1fdb92dded8ae945ec2693` |

The full C paths are under `research/frontier-global-20260920/C/`;
the cap/rank paths are under `research/frontier-prompts-20260921/R1-TUBE/`;
the T123 path is under `research/frontier-parallel-20260921/T123/`.
The cap's original proof, marked-cap review and second contract review were
also read, as were the rank-one proof/focused review and the H_C source
packet. Their scope is reported in the README and proof; no unchanged
one-prime review is represented as a two-prime review.

## Actual validation

Command, from the repository root:

    python3 research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/check_arithmetic.py

Exit status: 0. Python 3.14.6; SymPy 1.14.0. Output: PASS, explicitly
scoped to author bounded arithmetic/polynomial controls.

The finite arithmetic specification used cap orders 1--12 and genuine
inherited orders 2--12, at most two total genuine orders, with their
required coprimality. It visited 272 patterns. After `r+s>=5` and positive
integral normal indices, 99 rows remained: 45 two-regular and 54
one-exceptional rows. All had the claimed adjunction obstruction. Separately
68 two-exceptional patterns failed the required integrality. These counts
are not a source-existence census or an all-degree exclusion theorem.

The same run verified the exact surface relation and Jacobians in Q[x,t],
the two successive monic finite-map identities, all three simple roots,
the compactification intersection matrix, primitive pairings and zero
Chern vector of the affine control. It also passed eight deliberate
mutation controls:

* Dropping Chern pairings removes the selected component obstruction, while
  the actual regular-cap annulus sphere still obstructs.
* Subtracting `2D` from both framings removes the selected adjunction
  obstructions but violates the actual peripheral markings.
* Setting the off-diagonal linking to zero violates those markings.
* Assigning the false Keller Chern vector rejects the genuine affine control.
* Changing an affine -2 framing to zero rejects its primitive sphere.
* The null-homologous sphere exception is kept explicitly.

The script separately confirms that deleting the retained critical factor
from the displayed polynomial Jacobian changes the identity. These are
mathematical negative controls, not independent certification of topology.

Whitespace checks on all four new files used `git diff --no-index --check`
against `/dev/null`; there was no diagnostic. The wrapper accepted the
ordinary addition status one and returned 0. The read-only
`python3 scripts/proof_context.py --validate` returned 0 with 860 indexed
nodes, no misplaced records, no unknown dependencies and no unknown roots;
as its output states, this is not a dependency certificate.

The full repository gate was not run because it regenerates files outside
this worker's isolated write scope. No independent mathematical review or
Lean result is claimed. The coordinator can now send these exact bytes to
a fresh Luna Max proof/source reviewer using the scopes in `proof.md` §7.

## External theorem receipt

Franc Forstneric, *Stein domains in complex surfaces*, Journal of Geometric
Analysis 13(1) (2003), 77--94; DOI `10.1007/BF02930998`.
Primary source:
https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf

Read depth: the Appendix's Theorems I--II, printed pp. 90--92, their
proofs, and specifically the negative-square, nonzero-sphere case. Exact
use: generalized adjunction with the actual ambient c1 for compact
embedded oriented surfaces in the affine Stein Y; the trivial-sphere
exception is removed by the explicit primitive cocore pairings. The
source-to-lattice argument is new author work, not a literature import.
The authoritative literature registries were not edited.

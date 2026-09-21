# Complex exceptional members: frozen author handoff

21 September 2026. **AUTHOR-PROOF / independent review pending.**
Source/assignment base: `29535ff189a9550a8247d9b8116252155823ad10` on shared
`main`; mathematical task base: `8bc51d49`. The sole write scope is this
directory. No authoritative files, commits or pushes are part of this packet.
Unrestricted JC2 remains OPEN.

## Result and scope

The literal six-sheet family is stated in full in `proof.md`. At
`delta=-25/1728 +/- i sqrt(2)/54`, its full finite profile is six ordinary
nodes and two distinct points each carrying an ordinary cusp and a smooth
transverse branch.

- Sections 1--4 prove a source-derived reduction, independently of the
  corridor: total missing degree `e=2`, defects `Delta_+=Delta_-=1`, and
  original Keller field degree `mu=5`. The source action is `S5`, with one
  missing prime of normal index 2 and residue degree 1, and exact mixed-point
  orbit sizes `3+2`. This statement alone is not an exclusion.
- Sections 5--7 give a direct exclusion of both complete irreducible actual
  Keller-source members. Exact inequalities keep the two outer punctures
  outside explicitly specified central rectangles. A convex overlap at a
  mixed point identifies the actual actions of two meridians from different
  analytic branches, contradicting C/126 unless the action is trivial.
  No equal-label endpoint isotopy, marked continuation, infinity cap or
  arbitrary action cutoff is used.

The smallest fallback residual if the corridor fails review is exactly the
degree-five state above. A local `S3 x C2` action realizes its local counts;
do not claim the degree bound by itself excludes that state. The direct
exclusion has no remaining internal author gap, but both new source adapters
await independent reconstruction. No arbitrary-complex-family or universal
JC2 parent is closed.

## Execution

Actually run from the repository root:

```text
python3 -B research/frontier-prompts-20260921/INFINITY-CORE/complex-exceptions-source-8bc51d49-astra/check_complex_exceptions.py
```

Completed output: `PASS_EXACT_ALGEBRA_AND_BOUNDED_ACTION_CONTROLS`, **730
checks**, including 41 direct characteristic-zero resultants and 207
transitive `B3` permutation pairs through degree five. Environment: Python
`3.14.6`, SymPy `1.14.0`. No files are written by the checker.

The 41 direct resultant evaluations certify an exact polynomial identity:
the independently reconstructed divided differences have total degrees 5
and 8, so their Sylvester resultant has degree at most 40 in the remaining
parameter. The all-interval inequalities have exact positive-coefficient
certificates. Neither mechanism is a numerical sample-to-universal leap.
The permutation enumeration is expressly a bounded regression; the
all-degree cusp bound is the hand proof using three pairwise-generating
meridians.

Sharp positive control: the actual finite cubic cusp map has local missing
degree 2 and defect 1. Negative control: the actual finite `A4` cusp map in
section 7 has missing degree 3 and defect 2, disproving any extension of the
half-missing bound to arbitrary multiplicity-two cusps. Both etale open
sources are `C* x C`, not the source plane. Additional mutations test the
ordinary-cusp relation, the positivity interval, and the ledger bound.

No independent proof review, topology verification, Lean run or full
`scripts/gate.py` run is claimed. The coordinator owns integration checks.

## Frozen SHA-256 inputs

Paths below are relative to this directory unless prefixed with `/repo/`,
which denotes `/Users/ert/proj/jc2/`.

| Input | SHA-256 |
|---|---|
| `proof.md` | `cc4460c177712235ed389280be9c673f404b4845c3708674e8c435933016efe9` |
| `check_complex_exceptions.py` | `4abd1a68a90a696d0e1d4d8cbddb08ef8554547689e7c3df9a932b44e62fe35c` |
| `/repo/research/frontier-global-20260920/C/126-luna-review-t123-branch-separation.md` | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| `/repo/research/frontier-global-20260920/C/201-actual-keller-source-interface.md` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| `/repo/research/frontier-global-20260920/C/202-luna-review-actual-keller-source.md` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| `/repo/research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md` | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| `/repo/research/frontier-global-20260920/C/288-luna-review-intersecting-union-source-core-budget.md` | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| `/repo/research/frontier-global-20260920/C/291-intersecting-union-section5-repair.md` | `db20c4bf6adde035b59e5f054f249c3829758f1569ca4dd103055062ba39f877` |
| `/repo/research/frontier-global-20260920/C/299-luna-review-immersed-source-extension.md` | `4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4` |
| `/repo/research/big-picture-20260921/BP21-ea118a91/meridian-support-and-defect.md` | `564c6214273780bdb8cc2ac20281fb38c56fc8a4e09ebc66455d9bb42b0d2883` |
| `/repo/research/big-picture-20260921/BP21-ea118a91/review-e1-gate-04b870fa/review.md` | `3905e26368b111ebdbb3bd0a1db668d8d183d5ca2de7baf52934bf647efdfa41` |
| `/repo/research/frontier-parallel-20260921/T123/higher-singularities/01-local-branch-budget.md` | `2a871f323347a6389a026b7ae11ee23964342f169a0ed5a40394cc0d89a15a87` |
| `/repo/research/frontier-parallel-20260921/T123/source-forcing/01-defect-dispersal-and-concentrated-singularities.md` | `39e39f562211014b4d7e37ffa337835cb596b9cabbf49f7727ddbdf77a8e4383` |
| `/repo/research/frontier-prompts-20260921/INFINITY-CORE/session-b169331c-noncyclic-complex/all-but-four.md` | `c79124900f30906377fe151d4f687d15c841a3e8499ca039abbfc88799e770bf` |
| `/repo/research/frontier-prompts-20260921/INFINITY-CORE/session-b169331c-noncyclic-complex/check_all_but_four.py` | `78b98b4b314418af9d42d7586fe22f74f0b8d8400d8cd2eb265fa5b79dc18748` |
| `/repo/research/frontier-prompts-20260921/INFINITY-CORE/review-rational-exceptions-a6faf3ea/review.md` | `ad627767f162dcf3d83240a312d1639d76db0e753c6267c4d68b1c84ec8d9659` |

## Fresh Luna review request

Freeze the exact base and the worktree patch digest, retaining uncommitted
files as reproducible inputs. Review the original polynomials and actual
source hypotheses, not just this claimed verdict or the transformed data.

1. Independently reconstruct sections 1--4: both mixed fibres, full `A2`
   germs and all other finite branches; the filling quotient to the FULL
   cusp group; the three-meridian capacity proof with `alpha_z f_z`; its
   original-ledger composition; and the unique missing-prime/residue
   conclusions. Return a separate verdict for the `mu=5` reduction.
2. Independently attack sections 5--7: the literal separation identities,
   rectangle transport inside the actual complement, cyclic image inherited
   from the smooth hub, the convex intersection with a genuine local ball,
   the two same-based branch meridians, C/126's disjoint supports and the
   explicit source conjugation. Return a separate verdict for exclusion.
3. Audit the resultant degree bound and independent evaluation certificate,
   exceptional factors/multiplicities, and the sharp higher-cusp control.

A failed corridor must leave the valid degree-five suffix intact. A passed
checker is not a passed geometric/source argument. The coordinator alone
may integrate reviews and promote exact scopes.

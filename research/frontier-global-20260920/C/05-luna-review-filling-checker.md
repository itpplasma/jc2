# Luna review: canonical filling checker

20 September 2026. Independent bounded computation/specification review.

## Frozen input

The audit target is the immutable source commit
`a0d1429d37be06d1a2841bc8a28efc0485c280ab`.

| file | Git blob | SHA-256 |
| --- | --- | --- |
| `03-normalization-filled-end.md` | `4bbf593b93baafd74acb6006500cc3fc1a1bcbd4` | `c8eeae96f4411ca2cbd32f2eb63c878ef5c7d6cb740dcd8fc8a4551896a18ea9` |
| `check_normalization_filling.py` | `753f1d82b84d12839cbf7b79f3a275445a3d1837` | `018898ad49ac7ce39b470a0f36f4e8f258408838cf47de1bf8fc1bfc2d0b888c` |

The supplied checker still matches its frozen blob. The note acquired a
concurrent worktree edit after the initial freeze (worktree hash at the final
pre-write recheck: `1a38a070ea9156028eef4f9ea0b066ce19d98c86`), so this review
uses `git show a0d1429...:<path>` and does not certify that newer text. The
tracked worktree patch digest at the final pre-write recheck was
`6711100446cd2c30d90540bc4f8c505d061f1231497cfe587326954b79c3d295`.

## Specification reconstructed

The note defines the missing boundary by support, not by a cycle-size guess:

1. On the resolved cover, mark a boundary component missing exactly when its
   image in `B=(Ybar\Y) union closure(M)` lies in the deleted set. The full
   divisorial preimage is taken, so exceptional curves over a
   retained/missing crossing are missing too.
2. In a point blowup, the new exceptional component has support equal to the
   union of the supports of the components through the center. Therefore its
   label is missing iff at least one center component is missing. This gives
   `(False,)`, `(True,)`, `(False,False)`, `(False,True)`, and `(True,True)`.
3. A blowup lowers the self-intersection of every center component by one and
   creates a `-1` exceptional component. At a crossing it removes the old
   edge and adds edges from the exceptional to both strict transforms; at a
   smooth point it adds only one edge. The missing-only intersection matrix is
   the surgery matrix for the deleted plumbing neighborhood.
4. Retained filling restores normal discs and crossing charts outside the
   missing support. The arithmetic model therefore tests the support and
   intersection-lattice part of that construction, not the analytic
   identification of an arbitrary filling with it.

This is the exact support rule implemented by both the supplied checker and
the independent oracle below.

## Replay of the supplied checker

Commands, run from `/home/ert/proj/jc2` with Python 3.14.7 and SymPy 1.14.0:

```text
python3 research/frontier-global-20260920/C/check_normalization_filling.py
PASS: identity, mixed-crossing mutation, localized negative control; 64 sequences, 544 exact blowups, all five label types.
Oracle: divisor classes and total-transform multiplicities; SymPy 1.14.0.
Scope: marking and plumbing arithmetic only; no general sphere recognition, algebraization, independent proof review, or JC2 closure.
```

The implementation is internally coherent in the reviewed scope. `Plumbing`
performs the stated weight/edge update. `DivisorOracle` independently tracks
the divisor-class rows in the diagonal blown-up-`P2` lattice, and
`check_total_transform` checks that multiplicities preserve the original
hyperplane class. The matrix comparison and support comparison are exact at
each replay step. `reverse_missing_blowups` applies the Schur complement only
to recorded missing exceptional curves in reverse chronological order; the
replay exercises this on every generated sequence.

The `homology` routine computes the cokernel invariants of the displayed
integer plumbing matrix. Its output is `(free H1 rank, non-unit torsion
invariants)`, not a diffeomorphism type.

## Independent oracle and controls

I added `check_filling_independent.py`. It does not import the supplied
checker: labels are finite support sets propagated by set union, and the
integer Smith diagonal is obtained by a separate in-file row/column
reduction. It was run with:

```text
python3 -m py_compile research/frontier-global-20260920/C/check_filling_independent.py research/frontier-global-20260920/C/check_normalization_filling.py
python3 research/frontier-global-20260920/C/check_filling_independent.py
PASS: independent support propagation, identity, mixed-crossing mutation, localized control; 64 sequences, 544 exact blowups, all five label types.
Oracle: support-set unions and in-file integer Smith reduction; no import of supplied checker.
Scope: support labels and H1(coker plumbing); no sphere recognition, resolution, algebraization, or JC2 closure.
```

The named controls are:

| control | exact arithmetic result | interpretation within scope |
| --- | --- | --- |
| identity, one missing and one retained `+1` line | missing matrix `[[1]]`, trivial cokernel | positive support/filling control; not by itself a proof of `S3` |
| mixed retained/missing crossing | labels `(missing, retained, missing)` and matrix `[[0,1],[1,-1]]`; Schur reduction returns `[[1]]` | the crossing exceptional is correctly missing |
| deliberate exceptional-curve mislabel | missing matrix `[[0]]`, free H1 rank one | catches the mutation; identifying the result as `S1 x S2` needs the geometric circle-bundle argument |
| localized `C* x C` control | initial missing matrix `[[1,1],[1,1]]`, free H1 rank one; crossing exceptional has union support | negative localized control, not a plane Keller counterexample |
| all center types | all five one-/two-component retained/missing types observed | support rule has no omitted label branch in this model |

The random replay also preserves the expected full-lattice and missing-lattice
H1 invariants under 544 exact blowups. This is useful arithmetic evidence, but
it remains only an H1/cokernel check.

## What this code does not verify

Neither checker proves any of the following:

- Riemann-existence algebraization, finiteness of the normalizations, surface
  resolution, SNC structure, or the cited Zariski--Main/factorization inputs;
- that a supplied cover has complete peripheral-orbit labels, admissible
  retained ramification index one, or the required Keller source;
- that a particular resolved complex surface has exactly these genera,
  Euler numbers, slopes, framings, incidence data, or all infinity pieces;
- the collar/retained-filling identification, resolution independence, or the
  assertion that the resulting end is the source end;
- the oriented diffeomorphism type of the boundary. In particular, a zero
  determinant, unimodular matrix, or trivial first homology does **not** prove
  that a boundary is `S3`; no such inference is made here;
- the universal exclusion `Z_can != S3` for nontrivial admissible covers, or
  any unrestricted JC2 conclusion.

The supplied implementation starts from the two-line `P2` calibration and
its replayed blowups. The independent oracle broadens the label calculation
to support sets, but neither is a verifier for arbitrary higher-genus or
non-plumbing input. The localized example is deliberately a control with an
affine source; it cannot be promoted to a Keller counterexample.

## Proof-audit verdict

**VERDICT: PASS (scoped).**

**REVIEWED SCOPE:** the note's support-label rule and the supplied checker’s
blowup/intersection-lattice controls, including positive, mixed, mutation,
localized, and all five center-label cases.

**FIRST BAD BRIDGE:** none in that arithmetic/specification scope. The first
bridge outside the evidence is the geometric assertion that the canonical
plumbing boundary is the source `S3`; it is explicitly conditional in the
note and is not established by these scripts.

**EVIDENCE:** frozen source replay; exact matrix/support assertions; independent
support-set oracle; 64 deterministic sequences and 544 blowups; Python 3.14.7,
SymPy 1.14.0 for the supplied run.

**REPLACEMENT ARGUMENT:** none required for the reviewed arithmetic. A future
terminal proof still needs independent source/admissibility, resolution,
framing, and boundary-identification audits.

**CONDITIONAL SUFFIX THAT SURVIVES:** the checker is valid evidence that the
any-missing support rule and the stated local blowup controls are implemented
as specified. The note's remaining theorem and its explicit universal
exclusion remain open/conditional.

**UNNECESSARY DEPENDENCIES:** none needed for this bounded replay. SymPy is
needed only by the supplied checker’s SNF call; the independent oracle uses no
SymPy or import of the supplied code.

**NON-CLAIMS:** this review is not a proof of the normalization theorem, a
3-manifold recognition result, a determinant-to-sphere implication, or JC2
closure.

**REOPENING CONDITION:** review the exact slopes, framings, genera, infinity
components, and source-cover hypotheses for each proposed application; then
run a separate independent 3-manifold/boundary audit before promoting any
`S3` conclusion.

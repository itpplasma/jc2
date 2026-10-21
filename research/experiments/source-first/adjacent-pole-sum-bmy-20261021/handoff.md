# Handoff: adjacent pole sum and logarithmic BMY

VERDICT: OPEN — unweighted source BMY is proportional/redundant; no new exclusion or pole-sum/Theta bound.

Read base: d049f3e744e17f74bf5d9bbdcf51e023feeeb16d.
Controller HEAD observed at completion: 92041799c9c0187cd2b2717a67204052fff36579.
BEFORE/AFTER surviving hypothetical Keller class: unchanged by this worker.

VERIFIED: on the actual finite compactified cover, K+B pulls back exactly;
its square and Euler number scale by mu. On a common smooth source model,
an exceptional square <=0 makes the raw source inequality weaker.
Plane resolution gives a lower bound on the total correction, with no
bound on the marked adjacent pole sum or the generic-pencil Theta.

VERIFIED controls: 72 exact checks; six deliberate mutations rejected.
G0 complements are A1 times C*. Polar source complement is (C*)^2 while
the target is A1 times C*: interior Jacobian zeros invalidate étaleness.
Automorphisms have empty S_F. The original 3D Keller control is a threefold,
so surface BMY does not apply. Positive general-type cover scales exactly.

Files: result.md (proof and limits), check.py, checks.json, literature.md,
archive_audit.py, archive-audit.json, freeze.py, freeze.json; primary PDFs
and extracts are retained locally. Full file/input hashes are in the manifests.
SHA256:
result.md e23d07c1bdbd2eacd653b13edf4da858352eb46e1dc879fdb834f97dda04b57a
check.py 60a0d6c6f8a19029b75b5217f149a5f5e112e3daa5a04a64cf6da8b502fbc244
archive_audit.py fd15a7bf62b3d84e8c42fffee4270f165da172756ee77f8bf30f489b9fe83686
freeze.py f81b41c830c1718a385464b67523bd3ac3fb703b94ba302f9e45a068dc46b266
freeze.json b547883a5fcd1e6f079c1bcd33c2d66036b679d314c78c0fd8870d4b159fc8a1

Re-run from /Users/ert/proj/jc2:
```sh
cd research/experiments/source-first/adjacent-pole-sum-bmy-20261021
PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python check.py
PYTHONDONTWRITEBYTECODE=1 /Users/ert/proj/jc2/.venv/bin/python archive_audit.py
PYTHONDONTWRITEBYTECODE=1 /Users/ert/proj/jc2/.venv/bin/python freeze.py
```

Archive: live and c63b7036 graphs searched; three archived BMY packets
read and credited. Fractional-boundary higher-cost sign questions remain open.
Literature: Langer raw-square hypotheses read; low-kappa read depth and
inaccessible/RECALLED sources are explicitly separated in literature.md.

HYPOTHESIS — first unproved implication: the simultaneous global polynomial
Keller hypotheses force a new inequality on the actual E-marked source
resolution data controlling adjacent poles or Theta beyond log proportionality.

Recommended next step: park this unweighted producer. Reopen only with an
explicit source-forced marked inequality or new fractional-boundary sign input.
No independent review, shared-state edits, commits, delegation or cluster jobs.
No worktrees created or retained.

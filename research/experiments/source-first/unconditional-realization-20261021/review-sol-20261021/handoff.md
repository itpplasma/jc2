Read base revision: 71f49b52e3da9c7d9378ee24ff4641ded62f148a

VERDICT: PASS-WITH-SCOPE — Theorem B is correct; its Keller consequence is
already implied by an archived independently reviewed result.

VERIFIED: The independent proof checks e-1, arbitrary separable residue
degree f, equality/no-cancellation, normalization when gcd(M,a)>1, and
polynomial membership of BOTH outputs. First invalid proof step: none.

VERIFIED BEFORE/AFTER: unchanged relative to the complete reviewed library.
At c63b7036, R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION already forces
one output's initial cancellation, hence constant theta and e>=a-M+1.
The finite-Jacobian-residue extension is valid, but is not a new Keller
exclusion. The current dashboard/census omitted that archived implication.

VERIFIED: 394 exact checks passed, including random polynomial maps,
f>1 and cusp-image controls, prior section-5 families, normalized noncoprime
positive control, negative controls, and sign/index/truncation mutations.
The first checker helper error was traced to original check.py:36 and fixed;
failure-01.log retains its traceback. No mathematical check failed.

VERIFIED frame scope: mixed-to-mixed polynomial source automorphisms preserve
(-M,a), up to swapping coordinates; proof uses the recorded Jung normal form.
Thus e_E>=sup_mixed_frames(a_frame-M_frame+1), equal here to a-M+1.

Files and SHA256, relative to this owned review directory:
review.md: 1c595097996c52299a951222312e14c6b244710f9aec15874f79a43d5260c918
result.md: cfe110f51acbba8d210be951abe77e716a9a8195524b614e25f256d728e7e152
check.py: 40db8dc3fcda3642b2b065dcb72eb6a1f5f36c3dab2732f094eb5ebdfe2725d0
checks.json: 87e701326b6928e00bc9f9199c0d3c5875ce60dfeafd06185ca42e8141792f49
freeze.json records every artifact/input hash, including this handoff;
its own hash is excluded. Archive source/review snapshots and search evidence
are included. No shared file, Git index, commit, or branch was changed.

Re-run from /Users/ert/proj/jc2:
MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/unconditional-realization-20261021/review-sol-20261021/check.py

HYPOTHESIS / first unproved implication left: surviving resonant mixed places
with e>a-M are incompatible with one whole polynomial Keller source.
None of that implication, arbitrary finite-profile realization, or Theorem A
is established by this review. Actual-prime adapters are written DVR proofs;
finite checks are not universal theorems.

Recommended next step: controller reconciles the archived restriction with
PLAN/census and banks the correct residue-level extension without claiming
new Keller-profile removal or launching an automatic successor.

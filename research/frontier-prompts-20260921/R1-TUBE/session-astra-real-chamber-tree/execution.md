# Execution and evidence boundaries

21 September 2026. Local working directory: /mnt/data/r1_real_chamber_tree.
Python 3.13.5, SymPy 1.14.0. No other mathematical package is required.

Commands actually run for the finalized checker:

    cd /mnt/data/r1_real_chamber_tree
    python check_real_chamber_tree.py --output checks.json > check-run.txt
    python -m py_compile check_real_chamber_tree.py
    sha256sum proof.md realification.md controls.md check_real_chamber_tree.py checks.json

Both Python commands exited 0. checks.json is the complete compact receipt,
including the eight detected negative controls. The paper's universal proofs,
not bounded replay, are the evidence for the all-degree statements.

Earlier exploratory commands ran /mnt/data/r1_seed_control/explore.py and
calibration.py. Exploratory code is not part of the frozen final checker.
The first integrated checker run stopped on an overly strict assertion that
SymPy's gcd(T_r',T_r'') must equal the scalar 1. Over ZZ the gcd may be another
nonzero integer content. The corrected squarefreeness test is that its degree
is zero. The finalized checker was rerun after this specification correction;
no failed run is reported as a pass.

The checker uses exact free words, explicit finite permutations, rational
polynomial arithmetic, gcds, resultants, exact matrix rank, and deterministic
random finite controls. It does not compute approximate braid monodromy or
infer topology from a finite group fingerprint. All polynomial inputs are
literal target-curve controls, not alleged polynomial Keller pairs.

No repository-wide test suite, proof-graph gate, Lean build, literature novelty
certification or independent review was run. The group, topology, realification
and source-composition proofs remain author-level until separately reviewed.

GitHub writes use the connected repository tools on main, with fresh-ref
synchronization and no force-push. Exact resulting commits and proof hashes
are frozen in review-request.md after the coherent proof commit. No token,
secret, local filesystem outside the lane, unrelated work, PLAN or authoritative
proof graph is included in these changes.

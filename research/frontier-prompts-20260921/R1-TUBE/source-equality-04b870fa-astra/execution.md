# Execution receipt and specification

21 September 2026. AUTHOR execution, not independent verification.

Actual commands in this session:

    python /mnt/data/source-equality/check_source_equality.py --output /mnt/data/source-equality/checks.json > /mnt/data/source-equality/run.log
    python -m py_compile /mnt/data/source-equality/check_source_equality.py
    python /mnt/data/source-equality/check_global_control.py --output /mnt/data/source-equality/global-checks.json > /mnt/data/source-equality/global-run.log
    python -m py_compile /mnt/data/source-equality/check_global_control.py

Both final runs exit zero. Python 3.13.5, SymPy 1.14.0. The repository files use relative output paths in their usage strings; either path form is equivalent.

Source checker: 9,286 assertions; 3,252 retained-set instances in the exact transitive conjugate-pair action specification through degree five; e=2..12 cycle/Artin controls, e=2..4 group closures, e=2..7 normalizer polynomials and odd v in {1,3,5}. Seven subprocess mutations reach AssertionError and return one. Its source SHA256 is 53eafdd04b278ef7e12d359302b239629b30560a5b3260e449cb8807e938b22c. The final full checks.json SHA256 is 93524db45407e21e603d37e4a35057be31144c8ff2078835de34f507c6245a9e. The uploaded checks-summary.json is explicitly a summary, not a byte-identical copy of that full local receipt. Running the command regenerates all detailed polynomial fixtures.

Global checker: 149 assertions, k=2..12, six detected subprocess mutations. Its source SHA256 is b350267b87c13789f7e8a301125fd2f5fc372615809ebe52ddc924f039b23223. Initial nested-rational simplification failed with cancel alone; the final checker uses together before cancel and was rerun. The earlier exploratory source script with a syntax error is not a successful check and is not included.

Specifications: index counts fixed cycles, retained sets may be proper subsets of fixed sheets, and a missing fixed singleton is explicitly tested. The genus/cover proofs are not inferred from the finite group orders. The normalizer checker differentiates and factors the actual polynomial; its map is deliberately NOT called Keller. Global controls test both the plane-volume form and the different pullback form of the supplied finite map, with an explicit affine critical point.

Unrun: whole-repository scripts/gate.py, Lean, fresh independent checker reconstruction, normal-space topology and global geometry verification by a separate reviewer. There is no authenticated local repository checkout or live-worker process view in this session. Source and ownership synchronization were through the GitHub connector only. The paper proofs, not these bounded computations, contain all universal arguments.

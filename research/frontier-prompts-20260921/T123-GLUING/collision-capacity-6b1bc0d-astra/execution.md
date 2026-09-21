# Execution and provenance receipt

21 September 2026. Author execution only; independent review PENDING.
Environment: Python 3.13.5, SymPy 1.14.0.
Local working directory: /mnt/data/t123_collision_capacity.

Commands actually run, final exit status zero:

    python check_collision.py --output checks.json > run.txt
    python check_single_centre.py --output single-centre-checks.json > single-centre-run.txt
    python -m py_compile check_collision.py check_single_centre.py

Results: 270 named collision controls, 15925 bounded inequality trials,
35 finite equality-germ regressions; 464 named single-centre controls,
23 polynomial-family regressions and the symbolic all-a resultant.
There is no timing/performance or independent mathematical review claim.

During development, check_collision.py stopped on an erroneous +2 in its
checker-only recombination of the genus inequality. The expression was
corrected to match the paper's pq>=3L+1 consequence. The second program
stopped on a QQ-versus-ZZ Poly structural comparison; this was replaced by
an expanded-expression difference test. Both final programs were rerun.
Neither correction changes a paper hypothesis or suppresses a mathematical
counterexample. The degree-528 scalar countercontrol is preserved.

Frozen checker files:

| file | bytes | Git blob | SHA-256 |
|---|---:|---|---|
| check_collision.py | 7056 | 164bb40265d6bcee99bb58e4a6b0dd1202114239 | 46a457d2a925326c8275d9e0e3bd1f6617b1672621b6a9c27eb5d69fdf5077c5 |
| check_single_centre.py | 4172 | 43b99d795998f0711369a0f8a28e1b3959d0ba6f | 0743d5fb5d5c319a64a35fff2ff7d7d106b509975599ed15447848103264fb6d |

GitHub tree readback of both checker blobs matched these locally executed
files byte-for-byte by Git object identity. The two original proof blobs
are c484a26884801cde78a8b10a503fa5ceea7dcbe8 and
6e1c27fc80ae0af9758c16bf7300f5d4ebd44251, preserved unchanged.

Full generated JSON report hashes:

    checks.json:
    84e31f5d63a2c9674ee8e0f74cb180adfcf43ce9a164c5be3ea17783230e6c08
    single-centre-checks.json:
    bbb6aba0afd37a834bae600f0496de257589ba8e03919d67319046001790c805

Those verbose per-assertion reports are reproducible outputs, not additional
premises; the committed compact checks-summary.json contains their hashes,
counts, full scalar witness and mutation results. The two stdout files are
committed exactly. No full repository gate, Lean, or separate review ran.
A separately authored checker is not a separate reviewer. These computations
do not establish the source-to-cap interfaces or universal coverage.

# Actual execution and write record

All three checkers were run in the current tool session, under Python 3.13.5
and SymPy 1.14.0. Commands actually executed:

    python /mnt/data/ramification_core/check_ramification_core.py --output /mnt/data/ramification_core/checks.json
    python -m py_compile /mnt/data/ramification_core/check_ramification_core.py
    python /mnt/data/ramification_core/check_coordinate_branch.py --output /mnt/data/ramification_core/coordinate-checks.json
    python -m py_compile /mnt/data/ramification_core/check_coordinate_branch.py

Additional commands actually executed:

    python /mnt/data/ramification_core/check_exact_open.py --output /mnt/data/ramification_core/exact-open-checks.json
    python -m py_compile /mnt/data/ramification_core/check_exact_open.py

Every command exited zero. The third checker returned 238 assertions. The first checker returned 219191 assertions
and nine named mutations. The second returned 95 assertions and four
named mutations. Exact results and their checker digests are in the two
JSON files; no failing mathematical case is suppressed.

The checker blobs created through GitHub match the executed local bytes:

    check_ramification_core.py
    10389 bytes; Git e787157c44864d54071d80a66983f5ba16ac0e89
    SHA256 137c5de0b6fd8d8ad143a512cb8a37c7fc7220ed3fb1ddcd66a88289eb37b847

    check_coordinate_branch.py
    4137 bytes; Git c4ee36b4e3e9e517751043d3a22fc8bdce6a269f
    SHA256 5a97656e68c665915bdd12dc9761795ba969fc5d927aa2ca433913dd1b870029

The main paper was committed by the contents API to main as
fa17f8cb602e08b2fc2e2502992987b789391157 and main was read back at that
exact SHA. Later changes are added only in this owned directory, on fresh
parents with force=false. No local-shell git push or access to other
workers' uncommitted files is claimed. Main/delta reads preserved incoming
R1, BP21, CYCLE-LEAKAGE and T123 files. Shared PLAN/graph are not changed.

Replay from this directory with the same commands using relative paths
and separate replay output filenames. The uploaded proof remains
AUTHOR-PROOF. No independent review, repository-wide scripts/gate.py,
Lean build, performance benchmark, or generic source-realization test was
run. Presence on main is not a theorem-status promotion.

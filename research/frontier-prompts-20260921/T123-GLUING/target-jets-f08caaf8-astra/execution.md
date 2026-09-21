# Execution receipt: target jets and capacity versus boundary

21 September 2026. Author execution, not independent mathematical review.
Environment: Python 3.13.5; SymPy 1.14.0. Rational arithmetic is exact.
Working directory during execution:
/mnt/data/t123_current/target-jets-f08caaf8-astra/

Commands actually run, all exit status 0:

    python check_jets.py > jet-run.txt
    python check_boundary.py > boundary-run.txt
    python check_oracle.py > oracle-run.txt
    python -m py_compile check_jets.py check_boundary.py check_oracle.py

check_jets.py: 80 named exact algebraic/regression assertions. Includes
symbolic coefficient extraction, parameter scaling, every zero/exception
stratum in J18, the separate degree rectangles, the all-b polynomial
countercontrol, and wrong-coefficient/omitted-primitivity controls.

check_boundary.py: 18 named checks; 7,868 six-pattern records for coprime
2<=p<=15, p<q<=60; 23,604 semilinear shifts; 1,614 modular two-cap residue
rows. Every one of the six patterns is exercised. There are exactly two
small scalar equality controls in this range, both at (2,3). Capacity
contradicts 7,414 admitted arithmetic records with beta0>T+1 in this test.
These are regressions of the all-parameter inequalities proved in the note,
not an exhaustion of source configurations or a proof by bounded search.

check_oracle.py imports neither other checker and uses distinct algorithms:
rational series reversion instead of the multinomial Lagrange formula,
and the RAW signed integral filling equation instead of the six solved
formulas for the cap count v. It passes 122 coefficient comparisons on
28 rational (7,11) frames plus the (5,13) cases; checks the actual global
polynomial controls b=7,9,11; and checks 68,662 raw filling trials containing
516 admitted records, of which 443 meet the capacity-exclusion test.
The two equality controls agree with the first boundary checker.
This is a separately implemented AUTHOR oracle, not a separate reviewer.

The scripts and their three JSON outputs and three stdout files were
uploaded byte-for-byte. GitHub tree readback matched all nine local Git
blob hashes; the three checker SHA-256 values are in freeze.json and the
output JSON. No cross-source state, private credential, or unrelated file
was included. No Lean, full scripts/gate.py, external mathematical review,
or proof of the source-to-cap hypotheses was performed.

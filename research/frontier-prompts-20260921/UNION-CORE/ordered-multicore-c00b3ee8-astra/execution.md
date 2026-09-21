# Actual execution and repair record

Environment: Python 3.13.5; SymPy 1.14.0. No external service or independent
reviewer was invoked for these runs.

Commands actually executed:

    python /mnt/data/ordered_multicore/check_ordered.py --output /mnt/data/ordered_multicore/ordered-checks.json
    python /mnt/data/ordered_multicore/check_capacity.py --output /mnt/data/ordered_multicore/capacity-checks.json
    python /mnt/data/ordered_multicore/check_ordered.py --output /mnt/data/ordered_multicore/ordered-replay.json
    cmp /mnt/data/ordered_multicore/ordered-replay.json /mnt/data/ordered_multicore/ordered-checks.json
    python /mnt/data/ordered_multicore/check_capacity.py --output /mnt/data/ordered_multicore/capacity-replay.json
    cmp /mnt/data/ordered_multicore/capacity-replay.json /mnt/data/ordered_multicore/capacity-checks.json
    python -m py_compile /mnt/data/ordered_multicore/check_ordered.py /mnt/data/ordered_multicore/check_capacity.py

All displayed final commands exited zero. Ordered result: 5604 assertions,
12 named mutations. Capacity result: 4895 assertions, 9 named mutations.
Both replay JSON files were byte-identical to their recorded results.

An earlier ordered-checker development run failed at the independent-S3-
rewhiskering mutation: with composition p[q[j]], the chosen 3-cycle had
the wrong direction. Its inverse (2,0,1) gives the intended exact conjugate.
This was a checker-control implementation correction, not evidence that
the geometric generation theorem passed an independent audit.

The first proof/checker checkpoint had 5600 assertions and 11 mutations.
A subsequent all-parameter audit found that an outer node can coincide
with a central collapse in the u-projection. The proof now handles their
disjoint disks explicitly and the checker contains an exact algebraic
centre exhibiting the event. The resulting four extra assertions are
included in the current 5604 total. The old proof hash is not reused.

To replay in the repository directory:

    python check_ordered.py --output ordered-replay.json
    python check_capacity.py --output capacity-replay.json
    cmp ordered-replay.json ordered-checks.json
    cmp capacity-replay.json capacity-checks.json

The scripts use exact integer, rational, complex-algebraic and polynomial
arithmetic. Sturm counts certify only the listed finite calibration cases;
the paper inequalities prove their all-parameter statements. Neither checker
certifies relative isotopy, source existence, arbitrary source coverage,
novelty, or mathematical independence. No full repository gate or Lean
command was run. Replay files and __pycache__ are not part of the packet.

Subsequently read the full incoming independent review at 747cd6ae, blob
d8c804d4a8236f55c5e8d093b405a60eb349472d. Its PASS-WITH-SCOPE is for the
first proof revision, not these checker executions or the new capacity proof.
The result JSON independence fields describe these author checker runs.

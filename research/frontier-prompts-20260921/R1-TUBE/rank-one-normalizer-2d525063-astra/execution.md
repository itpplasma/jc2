# Actual execution record

Python: 3.13.5. External packages: none.
Working directory: the directory containing this file.

Commands actually run:

    python check_rank_one.py --output checks.json > run.log
    python -m py_compile check_rank_one.py

The checker launches the ten child mutation commands listed verbatim in
checks.json. Every child fails at a mathematical assertion, not merely at
argument parsing. The final run has 16885 main-process
assertions. It includes 504 unit-perturbed rank-one germs, 30 contact
controls, 1,234 cross placements, 1,233 same-side placements, 525 invariant
subset tests and 29 rank-zero polynomial maps. All numerical arithmetic
is exact Fraction/integer arithmetic.

The first completed run had 15,651 checks; adding the explicit rank-free
end-factorization corollary produced the final 16,885-check source. The
final receipt matches the final checker digest. No failed mathematics was
hidden by that addition. The file hash is in checks.json and manifest.json.

These are finite consistency controls. The universal rank-one statement,
branch-ring colength, retained-frame adapter and actual topological cap are
paper arguments. No finite degree search certifies them. There is no fresh
independent referee, independent checker author, whole-repository gate,
Lean run, or successful remote publication in this record.

The separate git-access.txt records the actual direct Git access test.
The connector was used to read main and dependencies; it has no discovered
write action in this turn. No Git commit is represented as having been
created or pushed. Packaging/replay checks are recorded outside the frozen
packet to avoid a circular manifest.

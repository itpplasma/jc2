# Two-high-coordinate finite-field charts

This is a native CPU scan of all 15 coordinate planes in the six HIGH coefficients, over F_8191 and F_8209, for all 16 sectors/sign configurations. Both selected coordinates are nonzero; axes are omitted. The six LOW coefficients and permitted Magnus constants remain existential, using the existing necessary early-tail pencil system.

The complete declared scope is 32,267,367,360 finite-field states across 480 tasks. These are finite-field chart samples, not that many distinct characteristic-zero families. A time-bounded task records the exact completed prefix; a partial plane remains incomplete. The source code and binary, field, configuration, interval, and certificate bitmap are hashed. A later continuation uses the recorded `next` as `--start`.

This replaces a flat stochastic objective with exact polynomial compatibility. At each two-coordinate state, it constructs two polynomials in the shared LOW parameter sy and computes a fixed-degree Sylvester determinant, using the proved bounds (4,4) for beta9 and (3,4) for beta11. A zero determinant is stratified by polynomial gcd; entire rank-drop and degree-drop charts are retained. It exhaustively scans the stated finite-field coordinate plane; it does not claim to interpolate/eliminate that entire plane over C. No residue-magnitude or floating-point closeness score is used.

Each state uses two bits:

- 0: fixed-degree Sylvester determinant is nonzero modulo the declared prime;
- 1: a nonconstant common sy polynomial remains;
- 2: both necessary pencils vanish identically, leaving a rank chart;
- 3: fixed-degree determinant vanishes but the actual polynomial gcd is constant, leaving a degree-drop chart.

All three nonzero classes remain queued. Every chart is recoverable from its bitmap index and pinned evaluator, including charts absent from the small sample log. Native output contains at most sixteen sample states per class, plus sparse progress records. A full plane bitmap is under 17 MB before compression, usually much smaller after compression. There is no successful-state JSON log.

Modular chart samples immediately enter a separate exact Fraction/gcd queue. At most two samples per nonzero class are processed during the scan, asynchronously with one worker. Previously closed centered integer lifts in [-4,4]^6 are skipped. A nonconstant exact gcd represents all its complex sy roots, but remains only an early-tail system. Neither modular survivors nor these early exact systems stop the scan or count as plane candidates. Full shared-tail equations, original Q descent, direct plane Jacobian, and independent noninvertibility verification remain required.

`followup.py` consumes the full bitmap queue in bounded batches. It tries small-height rational lifts as well as the initial centered-integer samples. An exact remaining system triggers up to two full complex affine-line calculations with the existing exceptional-locus solver. The latter requires python-flint; its rank and degree drops are retained. Rational lifting alone cannot recover arbitrary complex points. Failure and timeout records remain unresolved.

## Build and launch

From massive-specialized:

```sh
python3 wave2/planes/build.py
python3 wave2/planes/check.py --prime 8191
python3 wave2/planes/check.py --prime 8209
python3 wave2/planes/run.py --config 0 --plane 14 --prime 8191 --end 4096 --seconds 30 --output wave2/planes/runs/test
```

Each field passes 241 independent controls using Fraction binomial series, full 8x8 determinants, interpolation, and a separate Sylvester implementation. Controls call the native configuration API, so the sector/sign convention is tested end to end. They include exact rank defects and degree-drop behavior.

The controller can submit `array.sbatch` once per cluster, with `JC2_PLANES_ROOT` set to the absolute massive-specialized directory and `JC2_PLANES_PRIME` set to a different prime on each cluster. Each array has 240 tasks and a cap of 64 simultaneous two-core tasks, with 1 GB RAM per task, 1,500-second native budgets, and 32-minute scheduler limits. The native scan and one asynchronous exact followup use at most the two requested cores, for a maximum of 128 allocated CPUs per cluster. The controller owns submission.

Transfer this source directory plus parent kernel.cpp, intersection_kernel.cpp, exact_intersection.py, refine.py, and oracle.py. Build independently on each cluster. The initial scan and exact point followups use only Python's standard library. The later optional complex-line solver also needs exceptional-locus/slice_v2.py and python-flint.

```sh
python3 wave2/planes/followup.py --run wave2/planes/runs/JOB-TASK --output wave2/planes/followups/JOB-TASK-0 --limit 64 --seconds 900
```

Local first-4096 benchmarks at config0/plane14 were 0.078 s and 0.080 s for the two primes, projecting roughly 21–22 minutes per complete plane on that CPU. Prime8209 produced two common-root charts and one degree-drop chart; all three selected integer lifts had exact gcd one. Other configurations can be slower; interval status, not projected runtime, determines coverage.

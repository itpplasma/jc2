# Bounded rational-high tempered discovery pilot

This implements tempered stochastic optimization with four temperatures, rational coefficient mutations, restarts, neighboring-temperature swaps, and exact visited-state deduplication. It is **not distribution-correct MCMC**: proposals are asymmetric after canonicalization and previously visited proposals are rejected, without a Hastings correction. No equilibrium-distribution claim is made.

The six HIGH coefficients are rational numbers with bounded numerators and denominators at most seven. Every vector in the already closed integer box [-4,4]^6 is skipped. LOW coefficients and the Magnus constants are not sampled: necessary early pencils leave them existential over C. The original sparse support and endpoint/descent parameterization are inherited from the parent experiment. Independent agent work owns algebraic exceptional-locus decomposition.

The exact modular score records both augmented ranks (at lower parameter zero and one) and the two-pencil gcd degree, over F_65521. Its integer energy rewards gcd/rank defects; it never uses numerical residue magnitude. These two sampled matrices are only necessary early equations, **not** the full shared-Magnus sample system. All later stages are unevaluated, never assumed satisfied.

Every modular exception triggers immediate exact Fraction-series and primitive-integer polynomial gcd followup. Gcd one excludes the entire complex LOW family for this rational HIGH state. A nonconstant gcd is retained as its exact polynomial defining all complex roots; a zero pair is a rank chart requiring further analysis. Either unresolved outcome interrupts that pilot and returns immediately for the controller's full-tail/shared-constant/descent continuation. Neither is a plane Keller candidate. The parent simultaneous sieve/verify_tuple applies only after a complete rational twelve-tuple is lifted, not directly to a high-vector pencil root.

The score is expected to be generically flat. After 4096 distinct visited states, a largest energy bin of at least 99.9 percent stops the pilot. This measured result is a reason to parameterize an exceptional chart before further stochastic runs. A ten-minute ceiling also applies. Checkpoints and visited rational states are retained; checkpoint files are evidence, not chain-resume snapshots. Discovery samples are not exhaustive coverage. Modular rejections are not counted as characteristic-zero exclusions in this pilot.

## Run

From the massive-specialized directory:

```sh
python3 tempered/build.py
python3 tempered/check.py
python3 tempered/run.py --config 0 --seed 2026091001 --seconds 600 --output tempered/runs/local-0
```

Before cluster submission, transfer the complete `tempered/` source directory (exclude `build/` and `runs/`) and parent `kernel.cpp`, `intersection_kernel.cpp`, `exact_intersection.py`, `refine.py`, and `oracle.py`. Build once on each cluster before submitting the array. Python uses only the standard library; SymPy is unnecessary for this exact gcd stage. `launch.slurm` requires absolute `JC2_TEMPERED_ROOT` and distinct `JC2_TEMPERED_SEED_BASE` per cluster. It requests 16 one-core tasks, capped at eight simultaneous tasks; the controller owns submission.

`check.py` supplies 50 independent checks: generalized-binomial Fraction pencils, Gaussian ranks, primitive gcds, four exact high-zero rank-defect controls and four nonintegral negative controls, across all four sectors, plus a known modular common-root artifact whose exact characteristic-zero gcd is one. That archived integer vector is used only as a control. Source and binary hashes, seed, host, scheduler IDs, all visited states, and exact followups are recorded per run. The local pilot report is evidence for score usefulness, not a mathematical exclusion of its search domain.

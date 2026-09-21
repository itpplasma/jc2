# TA handoff: a control for Hamiltonian trace averaging

21 September 2026. AUTHOR CONTROL; awaiting fresh independent review.

MODE / RESULT: FALSIFY. The attempted positive continuation of SF source
translation reaches a false intermediate inference. Polynomial Hamiltonian
trace averaging does not preserve local nilpotence, even for a finite free
map of polynomial planes and a source-coordinate translation with an
integral slice and integral invariant companion.

## Frozen mathematical input

Task base: `bc85929cf8482585ae9b80410564be15f238189d`.
Final checked base: `db811329c67955a1e47393bc550149d00073836d`.
The SF/AP/AG and A0 dependency files read for this task were unchanged over
that interval. The decisive reviewed source files are:

- `SF-958d25f2-astra/02-source-translation-and-target-descent.md`, Git blob
  `a707dd48227da593f75f647d6f9ab9c2b7675a64`.
- `SF-958d25f2-astra/review-luna-bfdf7a23/review.md`, Git blob
  `af93cb73a9c924f8028ade54b30c38e884535d2f`.

The new proof/control and oracle are uncommitted. Their SHA-256 values are:

    01-hamiltonian-average-control.md
      99dd68468155ac10f33c33eaeb60788fa8e9e070e375e9c027d3945c0e39fb96
    check_hamiltonian_average.py
      00a9eae0cce220b5ad28fb4ce5c1cf87ec4b9f30b2b82a550861ca33670e9dd1

The SHA-256 of the concatenated `git diff --no-index -- /dev/null FILE`
patches for those two files, in the displayed order, is

    6e64f89da68e50f409a0cb9afbbed14b15680ada9dce75f0d18c6ac84e3c7e5d

This handoff is outside that mathematical-input digest. No file was staged,
committed or pushed by this worker. No authoritative state was edited.

## Exact mathematical delta

For every `n>=2`, use the actual finite free degree-`n^2` map
`(r,s)->(r^n,s^n)`. The legal source-coordinate translation with slice
`k=r+s` and invariant companion `h=s+(r+s)^2` has normalized trace mean

    D=2n(U partial_U-V partial_V).

This is Hamiltonian with Hamiltonian `2nUV`, but
`D^j(U)=(2n)^j U` for every `j>=1`. The original translation does not descend
even to the target fraction field. Averaging its whole polynomial source
flow does not give an additive-group action either.

The precise missing Keller datum is visible, rather than omitted:

    J=n^2 r^(n-1)s^(n-1),
    c=Delta(J)/J=(n-1)(1/r+2s/r-2r/s),
    E(c)=0,                  E((r+s)c)=n-1.

Both interior critical primes are retained and included, each with normal
index and residue degree `n`. The example is NON-KELLER and has no missing
prime. It refutes the strengthened averaging inference, not the full Keller
producer or the SF one-missing-prime hypotheses.

## Executed oracle

Command:

    python3 -B research/route-A-20260921/TA-75738149-astra/check_hamiltonian_average.py

Result: exit 0, `PASS_FINITE_HAMILTONIAN_AVERAGE_CONTROL`, 193 checks.
Environment: Python 3.14.6, SymPy 1.14.0.
Range: `n=2,...,7`, plus the `n=1` automorphism control.

The oracle uses exact multiplication matrices for the finite field algebra;
the written all-index proof uses the character selector. It checks the
source coordinate/slice and flow, both ramification factors, normalized
traces, Hamiltonian mean, nonnilpotence, zeroth and weighted defect moments,
and complete flow averages. Thirty deliberately unsafe mutations are
rejected across the six indices. This is author execution of an independently
specified algebraic oracle, not a fresh mathematical review. Both new files
also passed `git diff --no-index --check`.

## Consumer, open implication and review request

Consumer: SF/02 Section 4.2 and any continuation that tries to repair its
non-Hamiltonian averaging control by imposing a Hamiltonian target mean.

FIRST GAP: no argument here consumes the pointwise Keller identity `J=kappa`
to annihilate the explicit SF trace-kernel class, force target descent, or
prove trace regularity. Weighted logarithmic-Jacobian moments distinguish
this control, but their vanishing has not been turned into the required
source-forcing implication. No new actual source class is excluded.

Review should reconstruct the full finite normalization and all `n^2` trace
factors, the source-coordinate inverse, the all-index nonnilpotence, the
flow formulas, and identity (8) with its pointwise versus averaged scope.
No repository gate, Lean build, independent mathematical review, unrestricted
source coverage, or JC2 proof is claimed. Literature novelty is unresolved.

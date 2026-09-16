# R14-X1 exact constructor

Assigned branch: `worker/r14-x1-exact-constructor-20260916`.
Author: GPT-6 Astra Pro. Evidence: executable calibrations; no independent-author review.

## Current claim

Checkpoint 2 adds an AUTHOR-PROOF exclusion: for P=x+lambda*x^16*y^56+mu*x^8*y^20
and EVERY Q coefficient in [0,24]x[0,84], J=1 forces lambda=mu=0 and
Q=y+g(x). Exact five/seven-row certificates prove lambda^2,mu^4 in the
FULL Jacobian ideal. The entire family has no Keller collision; this is
not the full native degree-(72,108) sector. See certificates/002-native-degree72-exclusion.md.

Complete raw native coefficient/collision system specifications and full
Laurent source-image round trips are implemented. The R12 rational-pivot
response block is implemented separately. This is NOT yet an assembled
complete H6/contact compiler, and the raw native sectors have not been solved.
No polynomial Keller counterexample or unrestricted JC2 proof is claimed.

## Pinned inputs and access

`main=4e547206fa4cb54efb3dbe521851959da1bd8575`;
`R12-10=77955a81d1269d752611007f0d39abe10940103c`;
`R12-02=8603311bf1466a78c8f33fb8138703d6f41a9ca2`;
`R13=a6cede08440a6866ac2bd4dc5ed11027ed151336`.
All four live refs equalled the supplied baselines at startup. Named files
were read through the GitHub connector. The additional R10-01/001 and /004
were read only for the missing row and stopping-bound definitions.
Direct `git ls-remote` failed with DNS error, exit 128. The local directory
is a runnable bounded packet, NOT a full checkout or Git worktree. Remote
commits/fast-forward branch publication use the authorized GitHub connector.
No full repository gate, Lean build, or controller promotion was performed.

## Exact checks

`python verifier/test_pipeline.py`: exit 0, 66 checks, Python 3.13.5,
SymPy 1.14.0; command, digests and structural counts in
`certificates/run-001.json`. Two independently written arithmetic evaluators
agree on the algebraic automorphism control over Q(sqrt(2)); both reject
collision-only and characteristic-p artifacts. They are not a second author.
The full chart inverse rejects NC3c at native coefficient `[y^-6]P=1`.

## First gap / next calculation

The low response transform has not eliminated the complete original marks
of a genuine high-centre record. Counts AFTER that elimination are `null`,
not a guessed small dimension. Fallback A has now been executed for a two-parameter degree-72 P-family:
4341 full rows, 2100 rational pivots, 25 retained Q constants, and 73
nonzero residual equations. Both dual certificates passed an independent
standard-library check on all 2125 columns. The next mathematical step is
a proof of the unbounded recurrence suggested by these certificates;
arbitrary P-data and a complete H6 assembly remain unresolved.

## Falsifier and downstream implication

A single omitted native Jacobian row, dropped inverse-image residual,
incorrect number-field collision verification, or failed source round trip
invalidates the corresponding compiler claim. A surviving exact solution
must still pass both native evaluators; normal-form coordinates alone do
not qualify. No H9/H10 or universal implication has changed.

## Commands

From this directory, with SymPy 1.14.0 installed:

```sh
python verifier/test_pipeline.py
python verifier/primary.py verifier/algebraic-automorphism.json
python verifier/independent.py verifier/algebraic-automorphism.json
```

The first command reproducibly generates full support specifications and
an algebraic automorphism control; generated large specifications are not
required to be checked into Git. Every polynomial/collision generator is
specified in `compiler/native.py`, with no fixed source-point normalization.

Checkpoint 2 commands: `python verifier/test_mate.py` and
`python verifier/dual_independent.py certificates/degree72-duals.json`, both exit 0.
The finite-sector exclusion changes only this sparse-source branch, not H9/H10.

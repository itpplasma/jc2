# Author handoff: uniform CI-04d tail rank

22 September 2026. **AUTHOR-PROOF; independent review pending.**

## Frozen inputs and owned output

Base commit: `ba8be04fe02046117b5ac98f8463cfd2102e8ee7`.

Only this new `cluster-rank-astra/` directory was written. The uncommitted
CI-04d review updates, other agents' packets, shared scripts, PLAN and graph
were not changed or included.

The two review inputs, in order, are:

```text
4c5dee7fbd2a8c7299adda59146fd82e4daf28414e819b9bca89211663987b8e  02-result.md
a87ce87c036064bf142bfdc74ef6725b42572c0f1d5310a26422fd8ce693aa19  check_cohomology.py
```

Their concatenated addition-patch SHA256 is

```text
6e62c06442b946e35d5d53f05440d47a0d8c3d87776e82db8ba24427b07f22f5
```

This digest was computed by concatenating, in that order, the outputs of
`git diff --no-index -- /dev/null <repo-relative-path>`, then applying
`shasum -a 256`. This handoff is a receipt, not part of that proof-input
digest.

## Mathematical delta

For every allowed common fifteen-slot cluster:

- `h0(T0)=11`, uniformly; the proof gives integer exact-sequence
  certificates rather than an expected-dimension argument.
- Each final degree-99 system has `h0=1` or `h0=2`.
- In the first case its entire polar divisor is fixed; in the second case
  its complete system is a base-point-free polynomial pencil.
- The first-tail condition is membership in a nonempty affine six-space
  inside eight position parameters. Over it, the second-tail condition is
  membership in an affine three-space inside eight slope parameters.
- The two good systems can be chosen with distinct first centres on all
  eight roots. Thus simultaneous polynomial pencils exist, on one marked
  surface, with generic product-map degree sixteen.

This removes polynomial-pencil nonexistence as an obstruction to the
fixture if the author proof passes. It supplies no constant-Jacobian
identity and no Keller example or unrestricted exclusion.

## Exact execution

Command executed:

```text
python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/CI-04d-pencil-realizability/cluster-rank-astra/check_cohomology.py
```

Exit status: zero. Python: `3.14.6`. External packages: none. Arithmetic:
integers and `fractions.Fraction`.

The run printed 41 PASS checks and ended:

```text
PASS good first stratum has rank six
PASS good full stratum has rank nine / h0 two
PASS bad first stratum has ranks seven and ten
PASS bad second slope has rank ten / h0 one
PASS mutation: dropping the actual second slope falsely predicts rank nine
PASS simultaneous good systems can avoid all first-point collisions
Python 3.14.6
script SHA256 a87ce87c036064bf142bfdc74ef6725b42572c0f1d5310a26422fd8ce693aa19
FAILS 0 []
```

The graph intersections were cross-checked against all 484 pairings in
the independently reconstructed diagonal blowup basis. Thirteen
fixed-component/vanishing certificates cover the six displayed types,
including each of the eight `T-a_i` cases. Controls include the exact
`H1(P1,O(-1))`/ `H1(P1,O(-2))` threshold, a line pencil, an omitted
base condition, and a separately specified polynomial-jet model with
good, bad-first, bad-second and deliberately forgotten-slope cases.

The jet model tests the linear-algebra interpretation; it is not a
coordinate realization of the degree-99 sections. The geometric proof
quantifies over every common marked cluster using the exact sequences,
restriction maps and actual transverse blowup charts.

No fresh independent review, full repository gate, Lean execution,
commit or push was performed by this worker.

## Review targets and next implication

Review the rational-curve addition certificates; the fixed-component
identification `H0(T-A)=s_(T-U)H0(U)`; the quadratic evaluation image of
normal derivatives; the simple-root/second-slope correspondence; and
nonvanishing propagation on the final connected polar support.

After review, the named consumer is PLAN P1-CJ. Its next unresolved
implication is the constant-Jacobian/coframe constraint on the
simultaneously realized polynomial pairs. The theorem does not settle
that implication.

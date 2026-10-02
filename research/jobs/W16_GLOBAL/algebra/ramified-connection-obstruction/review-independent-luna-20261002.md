# Independent review: generic connection/tensor no-go

2 October 2026. Review for `W16_GLOBAL/algebra/ramified-connection-obstruction`,
consumer `W16_SCOPE_ASSEMBLY`, target U3. Outcome: **PASS WITH SCOPE** for the
generic-field no-go. No broader source-global obstruction is established.

## Frozen inputs

- Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- The author no-go is untracked at review time. Its SHA256 is
  `9c0cc946c9bbcc4d3f745868e610917a8ebd2d0e161c3754193eab24061f261d`;
  its binary addition-patch SHA256 (against `/dev/null`) is
  `37d5524217babaabb4c8bf3f8ee1b4046f60c3aaf62fe63a6287dac3a2b5a3f8`.
- Source map `research/coord-20260926/proof-paths/w16-assembly.md`:
  `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
- Multiplication interface
  `research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/multiplicative-factor-obstruction-20260926.md`:
  `8821c89f923483a58ef50f9142b04f2b9f5253a179f40861363d9343713357e2`.
- `docs/proof-graph.yaml`:
  `7908cecdfee8b1358a78b886de14c59c712eddce219310434205764b5ab4624a`.
- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

## Audit

For the actual Keller pair, the displayed formulas for `D_P,D_Q` are the
inverse Jacobian matrix applied to `partial_x,partial_y`. They give
`D_P(P)=D_Q(Q)=1` and `D_P(Q)=D_Q(P)=0`; thus the derivations preserve `S`,
restrict to the coordinate derivations on `R`, and commute on `L`. More
abstractly, their commutator is an extension of zero on `K`, and uniqueness
of extension through the finite separable field extension `L/K` forces it to
vanish.

In any `K`-basis of `L`, applying `D_a` to each multiplication equation
`e_i e_j=sum_k c_ij^k e_k` gives exactly the displayed tensor-horizontality
identity. Applying it to `1` gives a horizontal unit. These statements use
only that `D_a` is a derivation extending `partial_a`; they are valid for
every finite separable extension. The index placement and signs in the
formula are correct. The generic connection is flat and multiplication
compatible, so these generic identities alone cannot distinguish an actual
Keller source or obstruct its ramification.

The scope caveat is essential and is correctly stated: a `K`-basis gives a
generic vector-space connection, not a regular connection on the finite
normalization `A`. While `A` is the source-forced finite `R`-lattice and
`D_a(A)\subset S` follows from `A\subset S` and preservation of `S`, neither
fact proves `D_a(A)\subset A`. Differentiation of a generic multiplication
tensor does not supply that containment or a substitute extension condition.
The separate reviewed retained-pole result rules out the specific finite
`R`-module containing `1/x` and stable under both exact-J derivations; it does
not rule out every possible finite object.

There is an automatic candidate defect object: for either derivation,
`(A+D_a(A))/A` is a finite `R`-module, since differentiating an `R`-linear
combination of finite generators of `A` adds only derivatives of
coefficients in `R` and the finitely many generator derivatives. This records
failure of preservation when nonzero. It supplies no contradictory
vanishing, forbidden character, or literal-`R` integrality. Ramification
already has its separate Fitting/discriminant boundary classes in the graph;
renaming this expected connection defect would not be a new U3 producer.

## Quantified result and remaining producer

Before: seek an actual-source obstruction, uniformly over finite
normalization degrees and every actual ramified/missing divisor, from the two
target derivations, meromorphic connection, and full multiplication tensor.

After: the generic-field mechanism is eliminated for every finite separable
`L/K`; no actual-source quantifier is discharged for the integral extension
problem. The exact source, fields, and normalization remain unchanged. The
review identifies no new source-forced lattice/cohomology input that turns
the generic identities into a contradiction.

The missing producer is a theorem from the literal Keller source equations
that forces a specified finite lattice at the actual ramification on which a
connection extension condition holds, or forces another named finite class
whose required value contradicts the source (for example by yielding
literal-`R` integrality or a forbidden algebra character). `D_a(A)\subset A`
cannot be assumed. Without such a producer, the audited mechanism yields
**NO NEW INFORMATION** beyond this scoped generic no-go.

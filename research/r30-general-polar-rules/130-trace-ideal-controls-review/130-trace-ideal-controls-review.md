# Independent review: TD-3 trace-ideal controls

19 September 2026. This is the bounded independent review of the uncommitted
TD-3 packet in 129-trace-ideal-controls. It checks the two membership
implementations, the cyclic and symmetric controls, the torus negative
control, and the serialized metadata. It does not promote the computation
to a statement about an actual Keller map.

## Frozen inputs and replay

The current worktree head while reviewing was

    main@fcc19ee2918f1fff8b9777e86399ec4ff3556532

The 129 packet explicitly records execution at base commit
0da885758373ed8543542ad9749020c5a39a70f7, which exists in the repository.
The packet-07 input is unchanged at the current worktree and its digest agrees
with the JSON metadata.

| input | SHA-256 |
|---|---|
| 129-trace-ideal-controls.md | 180418a94ce9db99ece990865544715ef731c7b001d02c891d18cb22a2734b53 |
| check_trace_ideal_controls.py | 07c410aeef0c544b0c754cc528b903fbc43e7a3c6eb13d4492d36713d4705e2d |
| trace-ideal-controls.json | 7e7b879f2dfa27d27ca06e805b3d7fe905ed84d1d29d1fc2fb37cf2e53adb4cd |
| frontier-cross-domain-20260919/07-trace-ideal-codifferent-and-valuative-test.md | 4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0 |

I replayed the declared command with bytecode writes disabled and a temporary
JSON destination. The output was

    PASS_WITH_NEGATIVE_CONTROL: cyclic=True, symmetric=True, torus-negative=True

The temporary JSON was byte-for-byte identical to the checked-in worktree
JSON, with the digest shown above. An independent monomial oracle, separate
from the checker functions, matched all 30 rows: 9 cyclic, 9 symmetric, and
12 torus rows.

## Verdict

VERDICT: PASS

REVIEWED SCOPE:

* exact trace pairing and codifferent formulas for the cyclic factor;
* both module-membership paths and the outside-J_k probes;
* the symmetric orientation;
* the compactified and localized torus controls;
* JSON row counts, declared hashes, coefficient field, and nonclaim scope.

FIRST BAD BRIDGE: none inside the bounded checker. The first unproved bridge
after the computation is lifting the displayed monomial models to the actual
ideals J_k and valuations of a supplied finite normalization, including the
analytic-to-algebraic adapter. The checker does not claim that bridge.

## Evidence

### 1. The two cyclic membership implementations

For U=s^e and V=t, S has A-basis

    1, s, ..., s^(e-1),

and the trace formula used by the checker is

    Tr(s^a t^b) = e U^(a/e) V^b

when e divides a, and zero otherwise. The symmetric branch exchanges the
roles of s and t and of U and V. The code path trace_cyclic implements this
formula directly and cyclic_trace_membership tests every A-basis pairing
against the target ideal (U^k,V^k). This is exactly the trace criterion for

    z in (U^k,V^k) S^vee.

The codifferent formula is

    S^vee = (1/(e s^(e-1))) S.

Therefore the same membership is equivalent, after multiplying by the unit
e s^(e-1), to

    s^(e-1) z in (s^(e k), t^k) S.

cyclic_generator_membership tests precisely this exponent condition through
source_ideal_membership. The two paths use different predicates and
different intermediate rings. They share the hard-coded monomial model, so
they are independent implementations of the stated local identity, not
independent proofs of the model itself.

The dual-basis shortcut is also valid: for i,j in the bounded range
0,...,e-1, i-j is divisible by e only when i=j. The explicitly generated
trace matrices independently display the expected entries e and eU on the
two anti-diagonals. The torus dual check below tests divisibility directly.

For z=t^k, both tests accept for every e in {2,3,4} and k in {1,2,3}.
For z=t^(k-1), with z=1 at k=1, the pairing with the basis element 1 is a
nonzero multiple of t^(k-1), outside (U^k,V^k), and the codifferent-cleared
monomial has exponents e-1 and k-1, below both ideal thresholds. Both tests
therefore reject every outside probe. The same argument applies after the
symmetric exchange.

### 2. Cyclic and symmetric row coverage

The checker enumerates e in {2,3,4} and k in {1,2,3}. It produces 9 cyclic
rows and 9 symmetric rows, all with pass=true, matching the packet's stated
18-row total. The symmetric rows correctly report U=s, V=t^e, retained
equation s, ramified source t, and codifferent generator
1/(e*t^(e-1)); this is not merely a relabelled output with the old
codifferent variable.

The centered valuation control is compatible in both orientations:

    v(c)=1,       min(v(U),v(V))=1,

when v of each source coordinate is one. The recorded deficit is zero. This
checks the intended compatible control and supplies no obstruction.

### 3. Torus negative control

For U=s^e and V=t^f, the A-basis has e*f monomials and the trace formula is

    Tr(s^a t^b) = e f U^(a/e) V^(b/f)

when both divisibilities hold, and zero otherwise. The trace matrix is the
tensor-product pairing. The codifferent generator is

    1/(e f s^(e-1) t^(f-1)).

At the compactification origin, c=1 fails both membership tests for every
tested (e,f,k), because the codifferent-cleared monomial has exponents
(e-1,f-1), below the pulled-back ideal thresholds. After localizing to the
actual torus, U and V are units, so (U^k,V^k) is the unit ideal and both
membership tests accept. The code records these as separate compactified and
torus-open outcomes, not as contradictory results.

For the centered compactification valuation v(s)=v(t)=1,

    v(c)=0,
    min(v(U),v(V))=min(e,f),
    v(s^(e-1)t^(f-1))=e+f-2.

The recorded first integer witness

    k = floor((e+f-2)/min(e,f)) + 1

strictly violates the prelimit inequality after clearing the codifferent.
The witness is computed numerically from exact integers, and the compactified
membership failure is checked for every listed k. The code correctly records
that the centered origin has no center in the localized torus.

The rows cover (e,f) in {(2,2),(2,3),(3,2),(3,3)} and k in {1,2,3}, giving
12 negative-control rows, all with negative_control_pass=true.

### 4. Metadata and scope honesty

The JSON schema is jc2.td3.trace-ideal-controls.v1. Its packet hash equals
the independently computed SHA-256 of packet 07, and its base commit exists.
The declared coefficient field is Q embedded in C, matching the Fraction
arithmetic in the checker. The finite monomial identities base-change to C,
but the run is not a numerical computation over arbitrary complex
coefficients.

The JSON scope truthfully records only the finite lists of exponents and k
values, source_uniform_claim=false, and actual_Keller_source_search=false.
Its nonclaims explicitly reject a source-uniform deficit, an
analytic-to-algebraic valuation adapter, and sufficiency of the cyclic
control. The torus is marked as a non-A2 negative control rather than a
Keller counterexample. No hidden global source, valuation, or equality claim
is encoded in the result.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:

The exact cyclic and symmetric finite-flat monomial controls pass their
two membership tests, while the both-axes-missing torus control fails on the
compactification and becomes trivial after localization. This is valid
bounded control evidence for the displayed models only.

UNNECESSARY DEPENDENCIES:

* No CAS approximation, numerical root finding, or generic parameter
  sampling is used.
* No global Keller-map construction or branch geometry is needed for these
  local controls.
* The torus valuation is not used as evidence against an A2 source.

NON-CLAIMS:

* The checker does not construct or classify the actual ideals J_k.
* It does not prove a source-uniform valuation deficit or the
  analytic-to-algebraic valuation adapter.
* It does not certify the finite-pencil cokernel as M_P or establish any
  unrestricted JC2 conclusion.
* Byte-for-byte JSON replay verifies serialization and the bounded
  computation, not the mathematical theorem that every actual source has
  this local model.

REOPENING CONDITION:

A stronger TD-3 claim requires supplied finite-normalizer data with the
actual retained-prime ideals and valuations, followed by an independent
check that those data are the algebraic/analytic objects used by packet 07.

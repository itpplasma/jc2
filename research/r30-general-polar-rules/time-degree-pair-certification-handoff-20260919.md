# Executable time-budget and polynomial-pair certificate handoff

19 September 2026. AUTHOR implementation and exact controls, not an independent
review or unrestricted JC2 theorem. This is the execution companion of
`time-pole-degree-and-missing-sheet-budget-20260919.md`, first committed at
2cb7b1ce and registered by concurrent main at 8331a86d. The first proof checkpoint
correctly claimed no checker execution; the executions recorded here occurred
subsequently. Preserve that provenance rather than rewriting a review history.

## 1. The two inputs have deliberately different trust boundaries

`time_boundary_budget.py` consumes a COMPLETE normalized boundary of the actual
source generic fiber P=p. It accepts either eta orders or projective records
(name, ord sigma, ord f_X, residue degree). It checks the infinity-line degree,
Bezout upper bound, and differential divisor degree 2g-2, but these numerical
checks do not prove that the records came from the source. Its conclusions are
explicitly CONDITIONAL_ON_CERTIFIED_COMPLETE_SOURCE_BOUNDARY. Supplying
`complete=True` is a declared obligation, not a geometric certificate.

`keller_pair_certificates.py` instead consumes an actual pair in QQ[x,y]. It
checks polynomiality and the FULL constant nonzero Jacobian. It works without
the native-pencil cutoff or any unproved normalization hypothesis. It can be
called directly, or via `certify_native_positive(P, outcome)` on an explicit
POLYNOMIAL_MATE output. That output label is not trusted; the source pair is
checked again. Rational times and rational-only outputs are rejected.

## 2. Generic degree is supported by ideal certificates, not a printed number

For an accepted polynomial pair, the producer constructs a lexicographic
Groebner basis of

    (P(x,y)-U, Q(x,y)-V) in QQ(U,V)[x,y].

Every generated basis polynomial retains its two polynomial multipliers in the
original generators. The separate verifier checks BOTH ideal inclusions:
each basis element is the recorded combination of the original equations,
and each original equation reduces to zero in the basis. It then checks every
Buchberger S-pair and enumerates the entire standard-monomial staircase.
No producer success flag, advertised dimension, sampled parameter value, or
numerical rank is accepted as a certificate.

For a genuine Keller pair the generic ideal is the localization of the source
domain at the target function field. It is zero-dimensional and its dimension
is exactly [QQ(x,y):QQ(P,Q)], unchanged by extending constants to C.

At dimension one, normal forms of x and y produce inverse candidates in QQ(U,V).
The code requires them to be POLYNOMIAL and verifies all four identities by
simultaneous exact substitution:

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V.

The companion proof supplies the birational-Keller polynomiality argument. A
failure of the implementation's polynomiality check raises an inconsistency;
it does not convert a rational inverse into a polynomial one by assumption.

A dimension greater than one would certify noninvertibility ONLY after the
actual pair has passed the polynomial and constant-Jacobian checks. No such
Keller pair was found or supplied here. Degree-two and degree-six non-Keller
controls test the staircase without being called counterexamples to JC2.

The producer/verifier are separate code paths sharing exact polynomial
arithmetic; this is not a fresh independent mathematical review. Serialized
basis/membership witnesses for the six positive controls are in
`generic_pair_control_certificates.json`.

## 3. Execution and exact controls

Executed, then replayed with matching code hashes, certificate bytes and counts:

    python3 -m py_compile keller_pair_certificates.py time_boundary_budget.py check_time_degree_and_pair_certificates.py
    python3 check_time_degree_and_pair_certificates.py

The receipt is `verification_time_degree_and_pair_certificates.json`.
Python 3.13.5, SymPy 1.14.0. The reported elapsed time is one actual execution,
not a performance promise. The suite includes:

* six polynomial Keller pairs, including opposite shears, a mate gauge and a
  nonunit constant Jacobian, with 24 explicitly checked inverse identities;
* four non-Keller generic-degree controls, two deliberately tampered ideal
  certificates, and eight rejected rational/float/resource/incomplete inputs;
* fourteen projective source controls, twelve rational-fiber source controls,
  one genus-one rational-time control, and one grouped-value arithmetic control;
* seven surjective-etale punctured-curve controls, of degrees 3 through 9,
  whose passing budget must NOT be reported as a polynomial mate certificate.

A checker-only equality initially used Python `/` for an expected integer
coefficient. It was replaced by exact integer `//`; the complete suite was
rerun and passed. No theorem or source hypothesis was changed by this repair.

The old native-pencil solver was NOT executed in this checkpoint. The adapter
was tested with explicit supplied outcomes; a full end-to-end replay with the
current native backend is a distinct integration task. No full repository
gate or independent review is claimed. The local workspace is partial and a
real `git ls-remote` attempt failed because github.com could not be resolved.
Existing frozen records have not been edited to imply otherwise.

## 4. Precise Luna integration contract

Use `PLAN.md` for priority; the following are the input/output obligations.

A. Independently inspect the exact time-degree identity, generic-plane
surjectivity proof, strict grouped budget, and the birational inverse argument.
Check geometric generic base change and all conjugate boundary points. Keep
this review separate from the finite arithmetic replay.

B. Feed every actual native POLYNOMIAL_MATE output to the pair certifier.
Save the original P,Q, exact Jacobian, basis/membership witnesses, staircase,
and either the four inverse identities or a genuine noninvertibility certificate.
Do not leave positive outputs unclassified merely because a source was labeled
noncoordinate. A resource limit remains unclassified, never excluded.

C. For still-admissible original sources, compute the COMPLETE boundary of
P=p and the orders of eta. Do not use the critical locus P_x=0 or the primary
polar resultant as a substitute. If eta has a simple pole, nu=0, or a finite
end has local degree at least nu, apply the corresponding proved-candidate
consumer. If all tests pass, keep the source alive and apply exactness/target
torsion; passing necessary conditions does not construct a mate.

D. Seek a source-uniform implication beyond the new necessary tests. An exact
remaining formulation is

    I_P=(1) implies nu(P)=1

for every relevant source, or equivalently no admissible noncoordinate source
has a polynomial mate. This is still a full-strength uniform discovery target,
not an automatic consequence of a bounded matrix or four-identity checker.
The punctured-curve controls show why the two-dimensional source constraints
cannot be replaced by abstract surjective-etale curve arithmetic.

The old q3 H1-H3 source bridge remains open. This implementation does not
reopen its already accounted-for partition calculations or promote a control
family into a new minimal-source exclusion. Luna audit 110 subsequently
reviewed the curve/plane proof chain and returned PASS WITH SCOPE; the finite
implementation remains an exact author control, and actual-source
applicability is still open.

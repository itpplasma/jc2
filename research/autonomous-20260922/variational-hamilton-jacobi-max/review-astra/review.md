# Independent variational/Hamilton–Jacobi audit

VERDICT: PASS WITH SCOPE.

REVIEWED SCOPE: Theorems 1 and 2, the uniform-real-convexity lemma,
exactness and dimension controls, and the conditional properness consumer.
FIRST BAD BRIDGE: none within these claims. No properness producer is claimed.

## Frozen inputs

Base commit: `f43084fb6918dff2ad4623461d145d5da48d1c9d`.
The authored files are untracked relative to that base. `candidate.patch`
is the concatenation, in the following order, of their `git diff --no-index
--binary -- /dev/null PATH` additions; SHA-256:
`17980f2377716477d78cdd011cb504902a7ff79e4e6b071dc9a19bd9e93315c7`.

- `../proof.md`: `2b49a945ea7a828280c7ecb07ce611e767ae0fe2a866978cc26b4521c2ef206d`.
- `../check_exact.py`: `20f8cb78346689061141276811489ab326372e228ccd739a65699b1ce5141e0a`.
- `docs/control-normalization.md`: `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`.

This is an independent completion of the interrupted review on 22 September
2026. No prior variational review artifact existed in this directory.

## Reconstruction and applicability

The three shears have determinant one and their reverse substitutions give
both inverse compositions. Their Liouville changes sum to the displayed H.
For every pair of nonzero source/target linear forms, the four cases
distinguished by alpha and u exhaust the possibilities. Their unique
highest-total-degree terms have respective degrees 7, 6, 3, 2 and nonzero
coefficients. Hence no cancellation makes the mixed Jacobian constant.
A nonconstant complex polynomial has a zero, so every such projection is
critical somewhere. Affine translations have no effect. This proves the
quantified assertion, not merely four sampled projections. It does not
exclude nonlinear coordinates or generating families.

For Phi, the multiplier derivative is F-c and the source derivative is
DF-transpose times w. Invertibility of DF identifies the critical locus
exactly. The block-column permutation has even sign and gives Hessian
determinant det(DF)^2=1, even away from the critical locus.
If F(z_j) tends to c and c is not nonproper, z_j must be bounded: an
unbounded subsequence would contain one whose norms tend to infinity.
The inverse transpose is continuous and bounded on its compact closure,
so dPhi tending to zero forces w_j to zero. Conversely a nonproper
sequence with w_j=0 violates precisely the zero-level compactness condition.
This establishes all three equivalent conditions without coercivity,
surjectivity, or an assumed inverse. The argument in fact needs only a C1
local diffeomorphism of equal-dimensional Euclidean spaces, not polynomiality.

For Psi, real invertibility of the derivative identifies all critical
points, and its Hessian there is positive definite. Holomorphicity gives
the positive Levi form with determinant 1/4 in the stated normalization.
Varying c against any nonzero second directional derivative makes the real
second variation negative. Polarization therefore proves that convexity
for every c forces affinity. The converse is immediate. Strict
plurisubharmonicity alone is insufficient, as the explicit shear confirms.

Coercivity for one fixed c is exactly norm-properness. A proper local
diffeomorphism has open and closed nonempty image and is a covering of C2;
connectedness and simple connectedness give degree one. For the polynomial
Keller map this yields the polynomial inverse: equivalently use the reviewed
actual-source finite-normalization interface, or the birational etale open
immersion supplied by Zariski's Main Theorem together with surjectivity.
This is a conditional consumer, not a new source application proving
properness.

The holomorphic exponential control is correctly separated from polynomial
Keller maps. The C3 control's determinant and three exact colliding images
were independently recomputed. The cotangent lift has polynomial inverse
derivative coefficients, preserves the Liouville form, and its block
Jacobian determinant is det(DG)det(DG^{-T})=1. Zero covectors preserve the
collision. No normalization or historical attribution claim is needed here.

## Evidence and limits

Both commands passed with exact symbolic arithmetic:

```sh
.venv/bin/python research/autonomous-20260922/variational-hamilton-jacobi-max/check_exact.py
.venv/bin/python research/autonomous-20260922/variational-hamilton-jacobi-max/review-astra/independent_oracle.py
```

The existing reverse-shear inverse is a behavioral oracle, not a repository
state check; it was reused. The independent oracle additionally checks the
C3 collision and a mutation, the full real four-dimensional shear Hessian
diag(1,1,-1,3), and an exact escaping zero-action holomorphic sequence.
None of these finite controls substitutes for the quantified proofs above.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: properness implies polynomial inversion.
UNNECESSARY DEPENDENCIES: R28, retained-pole and multi-place curve results
are contextual comparisons, not premises of Theorems 1 or 2. The C3
normalization theorem is unnecessary for its cotangent collision control.
NON-CLAIMS: no novelty assessment, plane counterexample, universal
compactness, global Hamiltonian flow, or JC2 resolution. No author file or
authoritative status was changed.
REOPENING CONDITION: a plane-specific global compactness producer or a
nonlinear generating construction that controls infinity; exactness and
local nondegeneracy alone do not provide it.

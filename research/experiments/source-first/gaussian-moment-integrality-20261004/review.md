# Independent adversarial review

VERDICT: PASS

REVIEWED SCOPE: The frozen Theorems 1 and 2, their actual polynomial-plane
source adapter, the exact controls, and the conditional inverse suffix.
FIRST BAD BRIDGE: none in the proved statements. The automatic
multiplication/differentiation closure is correctly identified as unsupported.
REPLACEMENT ARGUMENT: no mathematical repair required. The final author packet
uses the independently validated analytic trace proof reconstructed below.

## Frozen input and execution evidence

Final reviewed base: `6f154b66737ba13be80ae573367fdab66d1a9f23`; the checkout HEAD
matched this commit. Final author-patch SHA256:
`3fda08c3d7ce45ce457781690090bdc02951712dd2bc62bab9445ddaa8e0d22e`.
The patch digest was independently reproduced by concatenating the binary
no-index diffs from /dev/null for result.md and then verify.py, in that order.
The file hashes were independently reproduced:

- `result.md`: `56be41bc214b40ec7246dae65ef7a6faa61659df720b937c8ff002d60be38a44`.
- `verify.py`: `ea0d3da6b919de28cc942baf933ee616f04714f260d3cf2c0f956be31843aa0f`.

The reviewer read the proof-audit skill, applicable home/repository instructions,
PLAN, the source-first question, the mathematical contract, target, control
normalization, and relevant failure synthesis. The live idea search for
Gaussian positive moments returned no match among 1,480 configured documents;
this is not a priority claim. `verify.py` completed successfully, reporting
three automorphism controls, four Laurent controls, sixteen radial boundary
checks, four Jacobian mutations, determinant -2, and three collision points.
These computations check the named identities, not the universal theorem.
No shared authoritative file, commit, or remote resource was changed.

## Final delta audit

The final frozen input, identified by the hashes above, is self-contained;
no inaccessible earlier revision is required to reproduce this review.
Theorem 1, all exponent/element/lambda quantifiers, actual-source hypotheses,
controls, and the conditional inverse suffix are unchanged. Theorem 2 now
uses the independently checked Cauchy-Schwarz proof below; it still requires
integrability over every compact target set and proves only the stated trace
containment and finite-module conclusion. The new largest-subalgebra/power
consequence exactly matches the complete independent proof below.

Theorem 2's scope wording now says that no algebra structure or derivative
stability is asserted. This removes an ambiguity in the earlier wording
"need not be": the Laurent control disproves an automatic closure inference
at its weakened source scope, not the existence of closure for every actual
plane map. No actual plane nonclosure example is asserted in the final text.

The archived formal-Gaussian packet at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` was independently read through
line 118, and the archived historical PLAN lines 200-210 were read. They
support the reported formal-series/fiber-cohomology distinction and prior
operator-domain/boundary-flux warning. No archived theorem enters the proof;
repository novelty remains scoped to the stated selective search.
The unchanged executable was not rerun during this delta audit.

## Reconstruction of the geometric and analytic bridges

The nonzero Jacobian makes F etale and quasifinite. Its image is dense, its
function-field extension is finite separable, and Zariski-main factorization
identifies X with an open subset of the finite normalization Y. An element of
L integral over R is integral over S, hence is in S by normality: A is indeed
contained in the original source ring.

The area formula does not require properness. Cover the source by countably
many injective local charts and partition this cover measurably; summing the
ordinary change-of-variables formula counts each source point once. The
multiplicity is exactly mu outside a proper target algebraic subset: remove
the finite normalization's branch locus and the image of Y minus X. That
exceptional set and its inverse image have measure zero, since F is locally a
real diffeomorphism. Thus the asserted formula holds for every nonnegative
measurable H, including infinite values. The real determinant is |kappa|^2;
in particular the Gaussian mass constant is correct.

For every irreducible target h, algebraic independence makes h(P,Q) a
nonconstant polynomial. Constant units ensure a nonempty source hypersurface.
A component cannot map to a point under a quasifinite map, so in the plane it
dominates D. Its closure in Y is retained, its generic ramification index is
one because F is etale there, and its residue degree is positive. The finite
normalization over the target DVR is torsion-free of rank mu, giving
mu = sum e_E f_E. Each missing summand therefore has e_E <= mu-1. Neither
residue degree nor a retained component is silently identified with an
analytic branch count.

If f is not in A, the Krull-domain intersection of height-one valuation rings
produces a divisor E with negative valuation. It must be missing because f
is regular on X. Finite morphisms send this divisor to a divisor. Normality
ensures Y is smooth along a dense open subset of E; characteristic zero makes
the residual finite map generically separable. Choose a closed point where
E and D are smooth, the restriction E to D is unramified, and other boundary
components, singularities, zeros of the leading coefficient of f, and
codimension-two boundary pieces are absent.

On this chart a target defining equation is t^e times an analytic unit.
Taking a local e-th root of the unit and using the remaining target coordinate
as z gives precisely pi(t,z)=(t^e,z). The boundary in this chart is only t=0,
so the full punctured chart belongs to X. With f=t^(-a) times a nonvanishing
unit, pullback of the target volume has density comparable to
|t|^(2e-2) dV; the source density is this divided by |kappa|^2. The bounded
target Gaussian has positive upper and lower bounds. Integrating in the
transverse complex disc therefore gives integral r^(2e-2qa-1) dr, divergent
exactly when qa >= e, including equality. Since a >= 1 and e <= mu-1,
every asserted q works independently of lambda.

There is no cancellation because the integrand is nonnegative. There is no
codimension-two or infinity gap: necessity needs just one generic bad divisor;
sufficiency uses a global monic root bound on f in terms of F, followed by the
area formula and Gaussian decay. Generic charts are not used to prove
sufficiency for lower exponents. The real-valued q quantifier is valid.

## The carrier and trace dual

M is an R-module by the elementary square-norm inequality and boundedness of
target polynomials on each compact set. A is contained in M by the monic bound
and the area formula. Applying the same local disc calculation with q=1 to
f in M gives v_E(f) >= 1-e_E at every missing prime. Retained primes have
v_E(f) >= 0 and e_E=1. The characteristic-zero DVR different has exponent
e_E-1. Consequently each local trace test Tr(fa), a in A, is regular at
every height-one target prime. Intersecting those target DVRs gives R.
The trace dual is finite: the nondegenerate field trace embeds it as the
finite module Hom_R(A,R) inside L. Since R is Noetherian, its R-submodule M
is finite. Singular closed-point integrability was not discarded.

The final author packet uses the following simplification, separately proposed
by the controller and independently checked by this reviewer. For a in A and a compact target ball C, the monic
bound makes a bounded on F^(-1)(C), hence fa is square integrable there when
f is in M. On the generic target open the rational function Tr(fa) equals the
sum of fa over all mu sheets. Cauchy-Schwarz and the area formula give

    integral_C |Tr(fa)|^2 <= mu*|kappa|^2
                            integral_(F^-1(C)) |fa|^2 < infinity.

Equality of sheet trace and field trace follows from separability on that
open. Its complement has measure zero. A rational function locally L2 on
C^2 cannot have a divisorial pole: near a general point of such a divisor
its transverse integral is integral r^(1-2a) dr with integer a >= 1.
Normality then makes it polynomial. Thus Tr(fa) is in R for every a, proving
M contained in A^vee without using the different. This does not show equality
or remove singular-source integrability conditions from M.

## Hostile controls and scope

The Laurent source becomes C[t,t^(-1),v], with normalization C[t,v] and
Jacobian factor n*t^(n-1). Radial integration of x^j=t^(-j) gives
n*pi^2*Gamma(1-j/n) exactly when j<n, with divergence for j>=n. The
normalization discriminant here has a totally missing index-n divisor;
there is no retained sheet at P=0. This violates the actual-source
constant-unit/polynomial-output premises, so it cannot contradict Theorem 1.

A Laurent polynomial has a highest pole whose coefficient is nonzero on an
open set of v, so cancellation cannot improve the local carrier threshold.
This proves M=t^(1-n) C[t,v]. The displayed f, f^2, and D_P(f) have exactly
the stated pole orders. For x^a y^b the t exponent is (n+1)b-a, at least -N
if a+b <= N. Taking n>N makes every such term integrable; the positive norm
inequality handles arbitrary linear combinations. At large t or v the
Gaussian exp(-|t|^(2n)-|v|^2) controls every polynomial factor. Thus the
arbitrary-degree cutoff statement has a proof beyond the sampled tests.

The high-degree triangular automorphism formulas compose in both directions
for every m,k, and their field degree remains one. Nothing substitutes
polynomial degree for mu.

The three-dimensional determinant and collisions are exact. The independent
field-degree reconstruction uses t=y+1/x and the cubic
c*t^3-2*t^2+b*t-2*a: the quotient over C(b,c)[a] is a polynomial domain,
and the primitive cubic is irreducible over C(a,b,c). The displayed rational
reconstruction recovers x,y,z, proving generic degree three. Thus its Gaussian
mass is 3*pi^3/4; its Levi matrix is J*J and has determinant four. It really
refutes a dimension-independent inference of injectivity from these properties.
It does not provide a plane counterexample or independently audit all claims
about its normalization in the separate control document.

## Consequences and the remaining obstruction

The individual-element equivalence is meaningful: it identifies a numerical
integrability threshold and a canonical finite carrier without assuming
integrality, coordinate moments, or an inverse. It is not merely a renamed
terminal condition. However requiring both original coordinate moments at
that threshold is inverse-strength, and supplies no new producer of those
moments. The conditional finite-etale/inverse suffix is valid.

A direct additional consequence follows from the reviewed argument:

    A = {f in S : f^k is in M for every integer k >= 1}.

Indeed A is an algebra contained in M. Conversely, any f outside A has a
missing pole of integer order a; f^k fails local square integrability when
ka >= e. Therefore A is the largest C-subalgebra of S contained in M.
Under mu >= 2 this simplifies to

    A = {f in S : f^(mu-1) is in M}.

For necessity use (mu-1)*a >= e; for sufficiency every power of an integral
element is integral and locally L2. This is a proved individual-element
consequence, not an automatic multiplication closure of M.

CONDITIONAL SUFFIX THAT SURVIVES: finite critical moments of x and y imply
x,y in A, hence S=A; the finite etale map from C^2 is a trivial connected
cover, and the polynomial inverse has both required compositions.
UNNECESSARY DEPENDENCIES: the final trace-containment proof omits tame
different theory using the independently checked analytic argument above. No
hypothesis of generic smoothness everywhere, properness of F, or equality
M=A^vee is needed.
NON-CLAIMS: no coordinate-tail bound, closure of M, JC2 solution, threshold
optimality for actual plane maps, or global novelty has been established.
REOPENING CONDITION: a source-derived bound proving the critical coordinate
moments, or an independently justified algebra/derivation action on a suitable
finite carrier, would address the remaining bridge. Finiteness of mass or M
alone does not.

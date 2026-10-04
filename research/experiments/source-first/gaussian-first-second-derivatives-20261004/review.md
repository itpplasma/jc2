# Independent audit: Gaussian first and second derivatives

2026-10-04. Fresh reviewer, distinct from the author. Review is evidence, not
mathematical acceptance or promotion. No authoritative queue or graph changes.

VERDICT: PASS within the stated scope.
FIRST BAD BRIDGE: none in the theorem or the scoped controls. The attempted
curvature-to-global-gap implication is correctly identified as unsupported.

## Frozen inputs and read scope

Base: `2ae79f08ea405fe662aca4b76b836760eee423f3`.
Final ordered binary patch digest (`result.md`, then `verify.py`, each compared
with `/dev/null` by `git diff --no-index --binary`):
`b01d8af3720374eb7882d005f2668f5ba01638b23666c5ee0d3a03755f8c3c21`.

File SHA256 values independently recomputed:

- `result.md`: `6d27923a6fb09ac4850048832b7d56b934f1f07596495f5e9f5a884079681ec5`.
- `verify.py`: `47f56b3c45435b0f698a8662965c6c84d1f94006c489c889eccb6fa161537b67`.

The initial audited patch was
`11a40710721f29ab1403dc8a4afcb4016d87c436cb795ac469ab21514b24ae98`.
The final deltas narrow verification prose to three sampled automorphism
degree choices and four sampled derivative orders; formulas and executable
are unchanged.

Read the entire author result and executable; root and research instructions;
PLAN and relevant source-transfer/exact-computation/purity contract sections;
prior Gaussian-moment proof through its local obstruction; cited cubic control
Section 4; and the new full-normalizer control's statement and normalization.
The configured idea search returned no match and accepted no proof.
Checked the full statement of Stacks Lemma 58.21.4, tag 0BMB, at
<https://stacks.math.columbia.edu/tag/0BMB>; its proof was read through the
reduction to the preceding purity lemma, without separately auditing that
external theorem's proof.

REVIEWED SCOPE: the universal first-order theorem for actual polynomial Keller
pairs over C; the existential second-order obstruction at a missing ramified
prime; its conditional applicability when mu>1; the compact trial space; and
the two explicitly weakened curvature controls. No novelty determination.

## Independent reconstruction: universal first-order theorem

Use the actual finite normalization of R=C[P,Q] in L=C(x,y), and the actual
open immersion X into Y. Since S is normal, integrality over R implies
membership in S; hence f and its Keller-frame derivatives are source
polynomials. This algebraic observation does not imply their integrability.

Multiplication by f on L/K has mu roots counted with multiplicity. Its
characteristic coefficients are integral over R and belong to K, so normality
of R puts them in R. The resulting H=sum |root|^2 is continuous on all target
points and has polynomial growth by a monic root bound. No primitive-element
assumption on f is needed; repeated roots simply repeat sheet values.

On the common finite-etale retained-sheet open, H is a sum of squared moduli
of holomorphic functions. For every complex line not contained in the algebraic
exceptional set, its restriction extends subharmonically over the finitely
many exceptional points because it is locally bounded and continuous. For a
line contained in that set, translate it to generic parallel lines. Uniform
continuity on compact neighborhoods passes the submean inequality to the
limit. Thus H is plurisubharmonic at every target point, including singular
closed points of the normalizer's branch image. Its distributional real
Laplacian is a positive locally finite Radon measure.

With the ordinary Euclidean real Laplacian, away from the exceptional set,

    Delta H = 4 sum_i (|partial_p f_i|^2+|partial_q f_i|^2).

The target exceptional set has measure zero. Its source inverse image does
also, because F is everywhere a local biholomorphism. The real Jacobian is
|kappa|^2, and all mu sheets are retained on the selected open. Consequently
the source first-derivative energy is exactly 1/(4|kappa|^2) times the
absolutely continuous contribution there. The author's inequality retains
any additional positive exceptional measure. Local finiteness proves the
bounded-target carrier claim for every compact target set.

For b=exp(-lambda|w-c|^2), choose 0<=chi_R<=1 tending pointwise to one,
with its first two derivatives supported on the expanding annulus. The identity

    integral chi_R b d(Delta H) = integral H Delta(chi_R b) dw

has uniformly bounded absolute right side: Delta b is a quadratic polynomial
times b, while the two cutoff terms have factors O(R^-1), O(R^-2).
Polynomial growth of H and Gaussian decay dominate their whole-space
integrals for every fixed lambda>0 and c. Positivity and Fatou prove finiteness
of the full Gaussian Laplacian integral. The root bound and source mass formula
also give finite scalar norm. No generic-divisor calculation is being used as
a substitute for the closed-point argument.

## Independent reconstruction: second order and purity

A DVR uniformizer in A_E can be written a/b with a,b in A and b outside E;
then v_E(a)=1. At a general point of E, normality makes Y smooth, and residue
separability makes the tangent map along E unramified. Absorbing an analytic
unit into t gives pi(t,z)=(t^e,z). The actual open immersion ensures that the
punctured chart is in X after excluding other boundary components and their
intersection points. Thus the local integral is an actual source integral.

For f=a=t b_0 with b_0(0,z) nonzero, set u=t^e. Direct differentiation gives

    partial_u^2 f = (1-e)/e^2 b_0(0,z) t^(1-2e)
                   + higher powers of t.

A fixed direction j=P or Q has nonzero transverse coefficient on a smaller
patch. Its squared coefficient multiplies this leading term in D_j^2 f;
coefficient derivatives and tangent terms have strictly smaller pole order.
Target-coordinate Jacobians are units, and the source volume is comparable
to |t|^(2e-2) dt dz / |kappa|^2. The squared leading term therefore yields
r^(1-2e) dr, divergent for every e>1. The Gaussian is bounded below on that
bounded target patch for every lambda and center. The first derivative instead
has radial exponent 1, consistent with the first-order theorem. The claim is
existence of one f and one fixed j, not divergence for every f.

For the purity adapter, pi is finite and dominant, A normal, R regular,
and corresponding local dimensions agree (finite integral extension and
going down over normal R). In characteristic zero, index one and separable
residue extension make every height-one localization unramified. Tag 0BMB
then makes pi etale, including at closed singular candidates. Its analytification
is a finite connected covering of simply connected C^2, so mu=1. Thus mu>1
forces a height-one ramified prime. That prime is missing since F on X is
etale. This invokes no classification of the boundary.

## Compact trial space and weakened controls

Outside the nonproper algebraic set, a sufficiently small closed target ball
has exactly mu disjoint retained inverse balls with compact closure in X.
Identical pulled-back bumps have identical mass and energy because the same
constant Jacobian applies on each sheet. Coefficients summing to zero give
an exactly mean-zero space of dimension mu-1. Gaussian normalization divides
by mu*pi^2/lambda^2 in metric volume. Interior norms stay bounded below,
whereas gradient support outside radius r gives O(lambda^2 exp(-lambda r^2))
energy. This proves small Rayleigh quotients directly; it asserts no discrete
spectrum. Conditional on mu>1, the proposed 2lambda gap fails on compact tests.

For the monomial control, changing from (z,t) to (z,q) gives volume
 e^2|z|^(2e-2) dV_z dV_q, exactly the pullback metric volume. The angular
multiplicity and Gaussian integral give mass e*pi^2/lambda^2. Independent
radial substitution s=lambda r^(2e) gives

    E|z|^2 = lambda^(-1/e) Gamma(1+1/e),
    E|grad z|^2 = 2/e^2 lambda^(1-1/e) Gamma(1/e).

Rotational symmetry makes both real-part quantities half the corresponding
complex quantities. Gamma recurrence gives the exact quotient 2lambda/e.
The second derivative has exponent 1-2e in z coordinates and the resulting
volume exponent 1-2e. Equivalently the target-p radial exponent is 2/e-3.
Both yield the asserted divergent Hessian energy for e>=2.

Logarithmic target-normal cutoffs have scalar energy O(1/log(1/epsilon)).
For z, the extra cutoff term is at most
O(epsilon^(2/e)/log(1/epsilon)); the norm and original energy removed by the
cutoff tend to zero. Cutoffs at target infinity have vanishing Gaussian energy.
Together these give compactly supported approximations of both 1 and z in
form norm, not merely finite formal energy. The closed scalar form has
E(1,v)=0 for every v in its domain; thus 1 is in the associated Friedrichs
operator domain with operator value zero. Its semigroup preserves 1 in the
finite Gaussian L2 space. This is exactly scalar conservativeness.

For the cubic, p-2=(z+1)^2(z-2) and p+2=(z-1)^2(z+2). Removing z=+/-1
removes the critical double sheets, but leaves the simple sheet at each
critical value; all other fibers remain unramified. The control is surjective.
Each removed end has the same zero-capacity normal logarithmic cutoff, now
with index two. A ball centered at p=0 and avoiding +/-2 has three inverse
balls, so the preceding compact trial argument disproves the 2lambda gap at
large lambda. Its Jacobian-one identity holds only on the punctured source.
Neither control has whole-plane polynomial Q or constant source units.

## Operator precision and code evidence

Pointwise weighted Ricci=2lambda*g is correct. The integrated Bochner identity
on compact tests is also correct. Passing a scalar form core to a global
second-order/operator estimate is the unsupported step. The monomial control
shows that finite mass, finite first-order energy, local positive curvature,
and scalar conservativeness do not repair it. A global gap cannot follow
from those hypotheses, because the explicitly approximable form-domain
function has quotient 2lambda/e.

Finite first-order energy alone is not asserted to place every f in A into
the Friedrichs form domain on a hypothetical actual Keller source. Nor does
infinite Hessian energy alone place f in that source's Friedrichs operator
domain or prove failure of an operator-core assertion there. The actual-source
small compact Rayleigh quotients and the weakened controls establish the
stated no-go independently of either unproved domain assertion.

Executed `timeout 120s python3 .../verify.py`: exit 0 in under one second,
`PASS: 96 exact identities`; all frozen code remained unchanged. The derivative
oracle reconstructs from known inverse functions rather than comparing the
repository to its patch. The radial checks compare integrals with the stated
moments, and the deliberate incorrect factor violates the target-coordinate
frame. These are meaningful exact controls, not proofs of the universal theorem.

Precisely, the code samples e=2,3,4,7 and derivative orders n=1,2,3,4; its
three automorphism choices are (m,k)=(2,2),(3,2),(2,4). It does not computationally
verify every degree or order. Both finite-verification wording clarifications
are included in the final frozen result. The displayed general derivative
coefficient and automorphism inverse admit direct symbolic reasoning, but no
universal computation is being inferred from those finite samples.

REPLACEMENT ARGUMENT: none required for the reviewed mathematical claims.
CONDITIONAL SUFFIX THAT SURVIVES: all stated theorem parts and no-go controls;
actual second-order divergence and small compact Rayleigh quotients remain
conditional on a hypothetical mu>1 Keller pair.
UNNECESSARY DEPENDENCIES: the first-order proof needs neither the prior finite
carrier theorem nor boundary classification, retained-sheet degree bounds,
conservativeness, or weighted curvature. Monicity, positivity, local sheet
change of variables, and Gaussian decay suffice. The second-order obstruction
needs only the generic normal ramified chart and the actual source adapter.
NON-CLAIMS: JC2, normalization equality, derivation stability, actual-source
operator/form-domain equality, source completeness, spectral discreteness,
novelty, mathematical acceptance, or publication permission.
REOPENING CONDITION: a separate whole-plane theorem controlling the incomplete
metric boundary or forcing mu=1 would be needed to reopen the curvature route.
This review completes the bounded audit; it starts no further exploration.

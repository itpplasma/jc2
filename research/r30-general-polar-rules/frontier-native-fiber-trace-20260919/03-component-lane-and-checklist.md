# Component-lane guard and frontier handoff checklist

19 September 2026. AUTHOR work, fresh independent review pending. PLAN.md is
still the sole live queue. This note records mathematics and handoff boundaries,
not a second scheduler and not a claim that every red target was solved.

## 1. A precise way to certify an automorphism component

Xavier's June 2026 preprint proves that the automorphism locus is closed inside
the bounded-degree Jacobian-one locus. Its actual argument was read, not inferred
from a search abstract: https://arxiv.org/html/2606.22041v1 , Theorem 1.1 and
Section 2. No novelty is claimed for that closedness/dichotomy theorem.

Here is a usable sufficient certificate. Let K_d be the bounded-degree Keller
scheme, and let psi:T->K_d be an explicit family of polynomial automorphisms.
At a smooth parameter t0 with F0=psi(t0), suppose a checked derivative rank is r
and the defining equations give dim T_(F0) K_d <=r. Then image-closure dimension
is at least r, local dimension of K_d is at most r, and both equal r. Thus K_d
is smooth of dimension r at F0 and has a unique irreducible component there.
The closure of the family image contains that component; after restricting to
the relevant component of T it is dense in it. Closedness of the automorphism
locus then certifies the whole Keller component as invertible.

Use this only with actual coefficient equations and an actual automorphism
family. A positive sample or a tangent calculation without smoothness and a
local-dimension justification is not the certificate. The raw Keller equations
may define a nonreduced scheme; excess tangent directions are not themselves
extra reduced components. The criterion is sufficient, not a promise that a
suitable smooth point can be found in each component or degree.

## 2. Why the identity is a bad universal test point

For normalized plane maps F(0)=0, DF(0)=I of degree at most d, every first-order
Keller perturbation has the form

    F_epsilon = id + epsilon*(h_y,-h_x),

where h has terms of degrees 3 through d+1. Over the dual numbers its inverse
is id-epsilon*(h_y,-h_x), also of degree <=d. Thus first-order invertibility
at the identity is automatic and does not separate a hypothetical bad component.
The first-order space has dimension (d+2)(d+3)/2-6.

The failure is visible even in a completely solved degree. Let d=2 and

    h=A x^3+B x^2 y+C xy^2+D y^3.

The exact nonlinear Keller equations are

    3AC-B^2=0, 9AD-BC=0, 3BD-C^2=0.                  (1)

If A!=0, they give C=B^2/(3A), D=B^3/(27A^2), so h is a scalar cube.
If A=0, successively B=C=0, and h=D y^3. Hence the reduced locus is the
2-dimensional pure-cube cone. Every map on it is an explicit triangular shear
in a linear coordinate. For h=(a x+b y)^3/3,

    F=(x+b(a x+b y)^2, y-a(a x+b y)^2)

preserves a x+b y and its inverse changes both added signs. Yet all equations
(1) are quadratic, so the identity has 4-dimensional tangent space and is
singular. This is an exact all-parameter countercontrol to the idea that a
large identity tangent space signals a noninvertible component, or that mere
tangent matching at the identity establishes dominance.

Away from the vertex the cone is smooth of dimension two. At (A,B,C,D)=(1/3,0,0,0)
the equation Jacobian has rank two and the pure-cube family has derivative
rank two. This is a complete small-degree example of the sufficient certificate
in section 1. It does not certify any unbounded-degree family.

## 3. Completed frontier deliverables and exact remaining work

The accompanying discovery files supply the following AUTHOR results, each with
its scope rather than a blanket green label.

A. **Done at the theorem's scope:** dim ker C_P(c)=b_c-1, including an effective
polynomial-idempotent bound. This identifies local fiber-value rank defects;
it does not eliminate all parameter-family degenerations or identify the time
class inside every nonzero torsion module.

B. **Done at the theorem's scope:** all irreducible fibers imply a polynomial
left inverse to C_P and a denominator-free projector H=I-C_P L. Under the
existing completeness theorem, rational and polynomial mate compatibility
coincide. **Open:** H e0=0 must imply a coordinate/degree-one source.

C. **Done at the theorem's scope:** for a quasi-finite plane map of degree N,
traces of x^j,y^j through N-1 detect finiteness. The explicit family
(x,xy^N+y) makes the bound sharp without the Keller equation. **Open:** force
those traces to be regular for every actual Keller pair.

D. **Done at the theorem's scope:** a finite Keller normalization with torsion
canonical class is impossible unless the map is invertible. Global monogenic/
complete-intersection normalizations are thus excluded. **Open:** derive a
suitable canonical or finite-algebra restriction for the actual normalizer;
local Gorensteinness and target-module freeness do not supply it.

E. **Done countercontrol:** the explicit smooth affine surface Y_a contains A2
but has K=E of infinite order. This refutes a blanket plane-open canonical-sign
shortcut. A finite candidate map on it must have N=3+sum(mu_p-2), and the
pure-fold case is excluded. **Open:** cusp-bearing cases and any all-source
coverage by this surface class. No counterexample pair has been constructed.

F. **Done component-lane guard:** the component certificate and singular-identity
control above. **Open:** exhibit the needed dominating automorphism family on
every relevant component, or reconstruct a genuine noninvertible component.
No genericity claim or sampling result is substituted for that proof.

## 4. Handoff without duplicating Luna's work

Have fresh reviewers check the Sylvester idempotent bound, the polar-conjugate
Newton argument, the finite-normalizer divisor basis/purity step, and the
surface normalization/cusp argument. Keep mathematics review separate from the
checkers. The code was written and executed by this author; it is not a second
model's certification.

For the irreducible-fiber lane, stop looking for vertical torsion after the
hypothesis is actually established: the whole finite pencil splits. Work on
its residual vector or the positive branch. For the trace lane, retain the
sharp non-Keller polynomial control rather than only formal root lists.
For the surface/reconstruction lane, exclude global-CI normalizers early but
retain nontrivial canonical line bundles. Any proposed finite map on Y_a must
pass the exact ramification and cusp-excess contracts before being advertised
as a possible plane pair. For the component lane, use a genuinely certified
smooth point, not the common singular identity specialization.

The ultimate red target remains either a source-uniform trace/residual
regularity theorem, or another argument proving that every actual polynomial
Keller pair has degree one. The new results reduce and clarify several work
packages, but do not turn that assertion into a routine remaining calculation.
No success percentage is inferred from these checkpoints.

## 5. Verification limits

Both checkers passed exact standalone runs and Python compilation in the
assistant container (Python 3.13.5, SymPy 1.14.0); receipts give the actual
counts and source hashes. All inequalities/uniform claims still depend on the
written proofs, pending independent review. No native backend or full gate
was rerun by these new checkers. A real git ls-remote failed DNS resolution;
a gate invocation failed because scripts/gate.py is absent from the partial
local reconstruction. No full-gate pass, subagent consultation, independent
review, universal source closure, or genuine Keller counterexample is claimed.

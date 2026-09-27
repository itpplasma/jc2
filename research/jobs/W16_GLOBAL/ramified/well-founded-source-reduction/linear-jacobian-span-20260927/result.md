# U1: exact four-bracket feasibility on the complete late-band source

27 September 2026. **AUTHOR PROOF / SCOPED MECHANISM NO-GO; independent review pending.**
Consumer: W16_INTEGRALITY. Universal target: U1.
Existing owner: W16_GLOBAL/ramified/well-founded-source-reduction.
Read base: 9f656628e52379f1b137da2e68565eb18cebfc28.
No graph/queue promotion, independent review, or AI-agent launch is claimed.

## 0. Quantified change, and what has NOT been solved

The preceding ramification-gap packet constructs an entire late-band family
whose pair Jacobians generate the unit ideal over the ORIGINAL source S.
That fact did not establish that 1 belongs to the complex LINEAR span of
Jacobians of pairs in the chart intersection I. Source coefficients in an
S-ideal certificate need not belong to I and cannot silently be integrated
into one pair.

This continuation proves a strictly stronger, explicit statement: for every
d>=1, FOUR complete source-polynomial pairs in that same I have Jacobians
summing to 1. There is no coefficient-degree search or truncated Jacobian.
The resulting lifted alternating tensor has rank EIGHT, not two. In particular
it is not a Keller pair. Another preimage of 1 could have another rank; no
nonexistence theorem for such a preimage is claimed.

Thus an intersection-only COMPLEX-LINEAR separator cannot eliminate this
whole residual family. This is an obstruction to that proposed proof method,
not an exclusion of the residual family. The remaining R and B terminals,
source-wide U1 obstruction, W16 and JC2 remain OPEN.

Globality contract:
- kind: theorem
- claim: The full all-d late-band source intersection admits an exact four-bracket representation of 1, defeating a separator based solely on the linear image of its complete Jacobian map.
- quantifiers: Every integer d>=1, explicit complete finite polynomials in the ORIGINAL two source coordinates; no truncation or conjectural source-degree bound.
- gain: Resolve the gap between the preceding S-unit-ideal control and genuine C-linear feasibility; force any successful continuation at this interface to retain pair decomposability or an additional actual-source hypothesis.
- failure: A failed Bezout identity, source-membership calculation, differential identity, or independence proof invalidates its stated conclusion. Neither the tensor's rank nor the sum of brackets proves the existence or absence of a single Keller pair.

## 1. One unchanged source and its actual intersection

Fix d>=1 and embed S=C[x,y] into E=C(u,z), z transcendental, by

    x=u^(-2d), y=u^(-3d)+u^(3d+1)+u^(3d+2)*z.             (1)

Set I=S intersect C[u,z], inside E. The source field L=C(x,y) is not
identified with E; u^(2d)=1/x is the auxiliary Kummer relation.
Use J(f,g)=f_x*g_y-f_y*g_x throughout.

Put, all in the original source polynomial ring,

    H=y^2-x^3, c=2^(2d), K=x*H^(2d)-c,
    C0=K+c=x*H^(2d), V=y*H^(3d),
    P0=x*K^(2d), Q0=y*K^(3d).                             (2)

These six functions lie in I. Indeed the COMPLETE finite pullbacks give

    H=2u+2u^2*z+u^(6d+2)*(1+u*z)^2,
    K=2d*c*u*z + terms of u-order at least two.            (3)

The valuation is the u-adic Gauss valuation over C(z). Hence nu(H)=nu(K)=1;
nu(C0)=nu(V)=nu(P0)=nu(Q0)=0. Every pullback is finite Laurent in u and
polynomial in z, so nonnegative valuation implies polynomiality in this
chart. This does not use a formal-prefix extrapolation. Products and sums
of these six members remain in the same I.

The preceding packet also realizes this intersection on a normal affine
surface containing the whole original affine plane as an open. That
geometric conclusion has its own BGV/import and review dependencies. The
explicit identities below do NOT use it and can be checked independently.
No finite target normalization for a constant-Jacobian pair is constructed.
Here e=d+2 is the exponent parameter in (1), not the ramification of an
exhibited finite Keller-target map.

## 2. A Bezout equation with all coefficients inside I

Write N=5d. This N is not the N0 used in the preceding gap budget. Define
polynomials over C in one independent variable t:

    E_N(t)=c^(-3) sum_(j=0..N-1) (-1)^j binom(j+2,2)*(t/c)^j,

    R_N(t)=(-1)^(N-1)*c^(-N)*[
               binom(N+2,2)+N*(N+2)*(t/c)+binom(N+1,2)*(t/c)^2].

There is an EXACT polynomial identity

    E_N(t)*(t+c)^3 - R_N(t)*t^N = 1.                    (4)

For proof, the coefficients (-1)^j*binom(j+2,2) are the coefficients of
(1+Z)^(-3). Multiplying its finite prefix through degree N-1 by (1+Z)^3
leaves only degrees N,N+1,N+2, with exactly the displayed three coefficients.
This coefficient argument is finite and valid for every N>=1; no analytic
convergence or approximation is used. Substitution Z=t/c proves (4).

Abbreviate E=E_N(K), R=R_N(K). All these functions lie in I. Then

    E*C0^3 - R*K^(5d) = 1,                               (5)

now an identity with its coefficients in I, not merely S.

## 3. Two complete source differential identities

Let

    theta=(2x dy-3y dx)/5,       d theta=dx wedge dy.

We claim the following exact equalities of polynomial one-forms on the
ORIGINAL source, at all d:

    C0^3*(2x dy-3y dx)
       =C0*H^d*[(6d+1)*V dH - 2H dV],                   (6)

    K^(5d)*(2x dy-3y dx)=2P0 dQ0-3Q0 dP0.              (7)

For (6), direct differentiation of V=yH^(3d) gives

    (6d+1)*V dH-2H dV
       =H^(3d)*(y dH-2H dy)
       =x^2*H^(3d)*(2x dy-3y dx),

where dH=2y dy-3x^2 dx. Multiplication by C0*H^d=xH^(3d)
proves (6). For (7), differentiate P0=xK^(2d), Q0=yK^(3d).
The terms containing dK cancel exactly, leaving (7). This cancellation uses
both source coordinates and their actual derivatives, not a leading row.

Use (5) to combine (6)-(7). Define members of I

    A1=(6d+1)*E*C0*H^d*V,
    A2=-2*E*C0*H^(d+1),
    A3=-2*R*P0,
    A4=3*R*Q0.

Then, exactly in Omega^1_(S/C),

    A1 dH+A2 dV+A3 dQ0+A4 dP0 = 2x dy-3y dx.           (8)

In particular theta is the restriction of a genuine KAHLER one-form built
from I-functions, not only a reflexive form or a form defined on a cover.
Taking the exterior derivative of (8) yields the main theorem:

    J(A1/5,H)+J(A2/5,V)+J(A3/5,Q0)+J(A4/5,P0)=1.        (9)

Every argument in (9) is an explicit complete original-source polynomial
belonging to the same I. There is no S-valued coefficient outside a bracket,
no division by H or K, and no localized monicity assumption. Constant c is
nonzero, so its denominators are harmless complex scalars.

## 4. This particular linear solution is provably NOT one pair

Let W be the complex vector space spanned by the eight functions
A1,H,A2,V,A3,Q0,A4,P0. They are linearly independent for EVERY d>=1.
To prove this without an arbitrary finite coefficient calculation, split
by parity under y -> -y. H,K,C0,P0,A2,A3 are even; V,Q0,A1,A4 are odd.
The following are exact total source degrees:

    even functions   H       P0              A3               A2
    degree           3       12d^2+2d+1      12d^2+14d+3      30d^2+8d+3

    odd functions    V       Q0              A4               A1
    degree           9d+1    18d^2+3d+1      18d^2+15d+3      30d^2+17d+1.

Each row is strictly increasing for d>=1. The leading coefficients do not
vanish: H has total degree 3, K degree 6d+1, E_N degree 5d-1, and R_N degree 2.
A linear relation splits into even and odd relations, and its highest degree
term in either parity row cannot cancel. This proves independence.

On the finite-dimensional coefficient space W the lift of (9) is

    xi=(A1 wedge H+A2 wedge V+A3 wedge Q0+A4 wedge P0)/5.

Its alternating matrix consists of four nonzero 2x2 blocks, so has rank 8.
Equivalently xi wedge xi is nonzero. A single nonzero decomposable tensor
F wedge G has rank 2. Thus xi itself is not F wedge G, even after an invertible
complex-linear change of basis of W. This rank is the rank of the lifted
coefficient tensor, NOT a claim about the 2x2 source differential matrix.

CRUCIAL BOUNDARY: the linear map

    b: exterior^2_C I -> S,       b(F wedge G)=J(F,G)

has a kernel. Equation (9) gives b(xi)=1. It does NOT prove that the affine
fiber b^(-1)(1)=xi+ker(b) contains no decomposable element. It also does not
prove that one exists. Even inside W, another preimage could differ by the
kernel. The minimum attainable rank in this affine fiber is not determined
here. Combining all four first and second arguments as two sums introduces
cross terms and does not preserve (9).

The existing cross-lane lemma L5 already states the need to retain rank-one
constraints in a rectangular bilinear lifting. No novelty is claimed for that
linear-algebra observation. The new point is an explicit all-d, same-source
feasible linear lift, with exact rank, on the actual W16 late-band family.

## 5. Exact scope of the linear-method no-go

For any complex-linear functional ell:S -> C such that

    ell(J(F,G))=0 for ALL F,G in I,

equation (9) forces ell(1)=0. Consequently there is no linear functional
separating the constant 1 from the linear span of these complete Jacobians.
This is stronger than (J(I,I))S=S from the previous packet: the latter allowed
coefficients outside I and did not put them INSIDE a finite sum of brackets.

This forbids only the intersection-only linear-span separator. A method using
an additional consequence of the SAME hypothetical constant-Jacobian pair,
its finite target normalization, or nonlinear decomposability is not refuted.
Nor does it refute a fixed-Q linear solver, a linear restriction derived for
a narrower admitted family, or a complete nonlinear source-array argument.
One must first check that any proposed additional hypothesis is actually
supplied on every relevant hypothetical source.

The elementary differential principle behind this is general: if a C-subalgebra
A of S has a KAHLER one-form eta with restriction satisfying d eta=dx wedge dy,
write eta as a finite sum f_i dg_i. Then sum J(f_i,g_i)=1. Exactness of an area
form is therefore weaker than a representation dP wedge dQ=dx wedge dy by ONE
pair. For singular A, regularity on a resolution or reflexive regularity does
not automatically give a Kähler form; the qualifier cannot be suppressed.
Here (8) constructs that Kähler form explicitly, without a singularity import.

The repository's unweighted-residue-primitive result gives a separate geometric
criterion for a regular primitive on a full resolution. It was read to avoid
misrepresenting that already-known primitive as a new global contradiction.
The present calculation is independent of its proof and global hypotheses.

## 6. Remaining universal obligation and next admissible step

No R or B terminal is excluded by (9). The earlier phase-localization and
phase-preserving exclusions retain their precise scopes and review status.
The late-band source remains a candidate only in the weak geometric/intersection
sense; it is NOT a constructed Keller counterexample.

A successful continuation at this interface must prove that every possible
preimage of 1 on the actual source misses decomposability, or derive a different
source-global contradiction using an additional pair-dependent hypothesis.
It must retain full source polynomiality, every necessary source/cover adapter,
and unbounded source supports. Replacing the known S-unit-ideal certificate by
a complex-linear computation, or naming a regular primitive, cannot close it.
No finite-support bound, R-terminal exclusion, universal reduction, literal-R
integrality producer, or complete W16 proof is supplied here.

## 7. Validation, provenance, and first falsifiers

The companion verifier runs five local processes. It checks the finite Bezout
coefficient identities and sign/truncation mutations; a complete expanded d=1
source polynomial identity; an independent exact-rational forward-derivative
oracle; complete sparse chart polynomial products; and the degree/rank and
false-recombination controls. It uses neither floating-point inference nor an
unknown-support truncation. These are finite controls, not independent review.
The arguments in sections 1-5 carry the all-d quantifiers.

An initial validation used naive expansion of nested chart polynomials and
hit the 120-second limit; a diagnostic rerun also timed out. The final checker
uses exact sparse polynomial multiplication and exact removal of the known
factor u. It does not replace a full polynomial with a finite jet. Earlier
timeouts are not recorded as mathematical failures or successful checks.

Reproduce:

    python -m py_compile verify_linear_span.py
    python verify_linear_span.py

First review checks: reconstruct (4) independently; verify all eight arguments
in (9) lie in I before differentiating; check both signs in (7)-(8); distinguish
C-linear span from an S-ideal; and do NOT infer a minimum-rank theorem from the
rank of this one chosen lift. No actual AI agents or independent reviews ran.

Inputs at the read base:
- ramification-gap-localization-20260927/result.md in the same owner,
  blob 57df28ce7636e6e06c9561596a5760a66dd1a704;
- research/coord-20260926/cross-lane-bridges/lemmas.md, L5,
  blob a912512b2b432e575750b042d34e07fe185eafc4;
- research/jobs/W16/unweighted-residue-primitive-20260925/result.md,
  blob a182358219b1a03e25d176812fb9f0cf0bdbacf6.

All new identities are proved here by elementary polynomial and exterior
algebra. No new external theorem or literature-priority claim is imported.

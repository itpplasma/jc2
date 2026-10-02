# Single-flow independent review B

Date: 2026-10-02. Verdict: PASS for the scoped algebraic statements below.
No unrestricted whole-plane zero-count theorem or inverse promotion.

## Frozen inputs

Verified base: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61.
Verified git diff HEAD --binary SHA256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
Verified sol-flow-20261002-workerB.md SHA256:
ebbf68c252b2e48db0d1d7a37e6f9e4282791c825864812e095690b6f5452095.

This review independently derives the claimed implications. No additional
source assumptions, generic zero counts, or properness are introduced.

## 1. Triangular whole-zero theorem: PASS

Let E=A(x) partial_x+(B(x)y+C(x)) partial_y, with A'+B=c=r+s,
and let the whole zero set be finite nonempty, all its points nondegenerate
with spectrum {r,s}, r,s positive real numbers. The stronger integer,
coprime and rational-integrability hypotheses are not needed here.

If A=0, then B=c and every (x,-C(x)/c) is a zero, contrary to finiteness.
If A is a nonzero constant, no zero exists. Thus A has positive degree.

At any complex root alpha of A, the zero equation on its fiber is
B(alpha)y+C(alpha)=0. The Jacobian at a zero is triangular, with diagonal
A'(alpha),B(alpha). If alpha is a multiple root, then A'(alpha)=0 and
B(alpha)=c, so the fiber has exactly one degenerate zero. Hence every root
of A is simple. At a simple root the possibilities are exhaustive:

- B(alpha)!=0 gives one zero and A'(alpha) is r or s;
- B(alpha)=0,C(alpha)!=0 gives no zero and A'(alpha)=c;
- B(alpha)=C(alpha)=0 gives a full line of zeros and is forbidden.

In particular no empty translation fiber has been silently deleted from
the list of roots. Every root derivative belongs to {r,s,c}, hence is
positive real, irrespective of whether alpha itself is real or complex.

For a squarefree polynomial A, its exact partial-fraction decomposition is

    1/A(x)=sum_(A(alpha)=0) 1/(A'(alpha)(x-alpha)).

If deg A>=2, the left side has zero x^-1 coefficient at infinity. The
right side has coefficient sum_alpha 1/A'(alpha)>0, a contradiction.
Therefore A is linear. Its single root must give a zero by the nonempty
hypothesis, and gives exactly one. This proves the stated whole-zero
theorem, not merely a theorem about selected fibers.

The same proof actually covers constant complex divergence and varying
node spectra if every eigenvalue at every zero has strictly positive real
part: existence of one node gives Re(c)>0, and Re(1/A'(alpha))>0 at every
root, including empty fibers. This is a stripped-hypothesis observation,
not a claim about nontriangular fields.

Polynomial automorphic conjugacy preserves the result. Its Jacobian is a
nonzero constant; the divergence transformation therefore has no extra
log-Jacobian term. Zero points and linear spectra are transported by the
ordinary derivative conjugacy.

## 2. Two global invariant coordinate axes: PASS

Assume both coordinate axes are invariant and their intersection is a
positive nondegenerate node. Along y=0, the restricted vector field is
a(x) partial_x and every root of a is a whole-plane zero. Its tangent
derivative at that root is one of the stipulated positive eigenvalues.
An identically zero a would give an infinite zero set; a multiple root
would give a zero tangent eigenvalue. Thus the same partial-fraction
argument forces degree a=1. The origin is its root and its derivative is
r after assigning the tangent weights. Hence a(x)=rx. The other axis
likewise has restricted field sy partial_y.

Set V=E-rx partial_x-sy partial_y. It is a polynomial divergence-zero
field, so there is a polynomial F with V=F_y partial_x-F_x partial_y:
integrate V_x termwise in y, then adjust the resulting x-only error to
obtain F_x=-V_y. This uses no rational integration or topology.

Axis invariance gives F_y(0,y)=0 and F_x(x,0)=0, so F is constant on
each axis, with the same constant at their intersection. The exact axis
restrictions give the additional equalities F_y(x,0)=0 and F_x(0,y)=0.
After subtracting its constant, no monomial with x exponent 0 or 1, or
y exponent 0 or 1, can occur. Therefore F=x^2 y^2 G(x,y) exactly.

This proof requires actual global coordinate axes. It does not supply
a polynomial coordinate change from two merely local separatrices.

## 3. The nonlinear f(xy) subfamily: PASS

Take z=xy and F=f(z), with f in z^2 C[z]. Direct differentiation yields

    E(x)=(r+f'(z))x,  E(y)=(s-f'(z))y,  E(z)=cz.

On either axis f'(0)=0, so the sole zero there is the origin. Away from
the axes, a zero would require f'(z)=-r=s, contradicting c!=0. Thus
these fields have exactly one zero and its spectrum is {r,s}.

To audit the rational-H exclusion, identify C(x,y)=C(z)(x). A rational
H has a bounded-below formal Laurent expansion sum_n a_n(z)x^n at x=0,
with every coefficient in C(z). Since E is diagonal in the x powers,
the coefficient equations for E(H)=0 are

    cz a_n'(z)+n(r+f'(z))a_n(z)=0.

The n=0 coefficient, when present, is constant. Subtract it. If H is
nonconstant, some coefficient with n!=0 is nonzero. For that coefficient,

    cz a_n'/a_n=-n(r+f'(z)).

For rational nonzero a_n, z a_n'/a_n has a finite limit at infinity:
write a_n as a quotient of polynomials and compare their degrees. If
f!=0 lies in z^2 C[z], f' is nonconstant and the right side is a
nonconstant polynomial, contradicting this limit. Hence only constants
are rational first integrals in every nonlinear member of this subfamily.

The proof handles a pole of H at x=0 as well as a zero there. It does
not exclude the general Hamiltonian F=x^2 y^2 G(x,y).

## 4. Polynomial Euler semiconjugacy and positive-node invariant: PASS

Let Phi=(U,V) be dominant polynomial and suppose E(U)=rU, E(V)=sV.
Write J=det dPhi. Pull back the target volume and differentiate by E:

    L_E(J dx wedge dy)=(E(J)+cJ) dx wedge dy,
    Phi*(L_(weighted Euler)(dU wedge dV))=cJ dx wedge dy.

Thus E(J)=0, including where J vanishes; no division by J was used.

Independently, any invariant polynomial q is constant if E has a positive
nondegenerate node. Translate that node to the origin, diagonalize its
linear part (r!=s here), and subtract q(0). If the result is nonzero,
take its lowest homogeneous term q_d, d>=1. The degree-d equation is

    (rx partial_x+sy partial_y)q_d=0.

Each degree-d monomial has eigenvalue ir+(d-i)s>0; therefore the operator
has no kernel, a contradiction. Higher-degree terms of E cannot affect
this equation. Hence J is constant. Dominance in characteristic zero
means J is not identically zero, so it is a nonzero constant.

The conclusion is precisely that Phi is Keller. It does not prove that
Phi is an automorphism and does not construct an independent non-Keller
control. Rational semiconjugacy has no polynomial-J premise, so this
argument supplies no corresponding rational conclusion.

For the stated rational shear Y=y+g(x), the transformed second coefficient
is sY+rxg'-sg. A pole of order k at alpha!=0 produces an uncanceled
order k+1 term in rxg'. At alpha=0 its order-k coefficient is -rk-s,
which is nonzero. Thus polynomial coefficients force g to have no finite
poles, hence to be polynomial. This rules out these shears only.

## 5. Boundary statements: scope retained, no count promotion

The tested mechanisms above do not bound complete infinity residues.
The generic-fiber discussion does not imply one analytic branch per node:
a rational first integral can have several generic branches through one
node. Any later residue consumer must keep them all and the complete
normalization boundary. No arithmetic branch count or sign restriction
at infinity has been established by this review.

FINAL SCOPE: PASS the triangular whole-zero theorem, global-axis
Hamiltonian narrowing, nonlinear f(xy) rational-integrability obstruction,
and polynomial Euler semiconjugacy obstruction. The first remaining
global gap is an unrestricted nontriangular zero-count/boundary theorem
or a coherent full-hypothesis counterexample. None is supplied here.

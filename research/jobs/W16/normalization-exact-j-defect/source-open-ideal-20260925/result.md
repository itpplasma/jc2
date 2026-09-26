# Source-open denominator ideal in the actual normalization

25 September 2026. Author proof for W16_SCOPE_ASSEMBLY. This is a structural
constraint on one hypothetical actual Keller source with nonempty admitted
boundary; it does not prove source finiteness or exclude the source.

## Carrier and exact statement

Let S=C[x,y], R=C[P,Q] subset S, J(P,Q)=kappa in C*, K0=Frac(R),
and L=Frac(S). The nonzero Jacobian makes R a polynomial ring and L/K0 a
finite separable extension. Let A be the integral closure of R in L,
Y=Spec(A), and X=Spec(S). Use the reviewed actual-source embedding X open
in Y. Keep every
actual boundary component:
D=Y minus X=M_1 union ... union M_r, with distinct height-one primes
p_i=I(M_i) in A. This statement assumes r>=1, as do the source-admission
and common-frame inputs. It does not select a prime.

The reduced denominator ideal is
b=I_Y(D)=intersection_(i=1)^r p_i in A.
It is a proper radical ideal. The source-ring inclusion A subset S follows
because each a in A is integral over R subset S and S is normal in L.
The finite normalization A is finite over R. No finiteness of S over A is
used or asserted. Here L is K_source; K0 is the target field. The auxiliary
Kummer charts live in their stated cover fields; b and every p_i live in A
inside L.

**Theorem.** In this carrier, b is not principal. For any finite generating
set b=(g_1,...,g_m), the opens D_Y(g_alpha) form a finite principal cover
of the actual source open X, and A_(g_alpha) identifies with S_(g_alpha).
On each such open both exact-J derivations are regular, commute, and have
the overlap formulas below. In addition, for each generator g_alpha and
each of the two derivations, differentiation of a monic R-relation gives
an exact common-denominator identity in A. These statements do not imply
that either derivation preserves A or b.

The first conclusion is a genuine global constraint on the boundary ideal:
a nonempty complement of this affine plane source cannot be cut out by one
element of A. The last conclusion gives a simultaneous source-side
cancellation condition on each chosen boundary generator, beyond its mere
vanishing on X or a divisor-order ledger.

## Proof that the actual boundary ideal is not principal

Since b defines D, X=Y minus V_Y(b)=union_alpha D_Y(g_alpha). If b=(g), then
D=V_Y(g) and X=D_Y(g), so the open immersion identifies
S=Gamma(X,O_X) with A_g. The restriction of g to X is a unit in S.
The only units of C[x,y] are nonzero constants. Injectivity of A -> S
then says g is already a nonzero constant in A, which makes D_Y(g)=Y.
That contradicts the nonempty boundary. Thus b is not principal and every
finite generating set has at least two nonzero generators.

For any finite generating set, its restrictions have no common zero on X.
Equivalently bS=S; explicitly there are h_alpha in S with
sum_alpha h_alpha g_alpha=1. This identity uses multipliers in S and does
not say b=A or that S is finite over A.

## Exact-J comparison on the finite principal cover

Define the two derivations on L by
delta_P(f)=kappa^(-1) J(f,Q),
delta_Q(f)=kappa^(-1) J(P,f).
On S they are the polynomial derivations
delta_P=(Q_y/kappa) partial_x-(Q_x/kappa) partial_y,
delta_Q=-(P_y/kappa) partial_x+(P_x/kappa) partial_y.
They satisfy delta_P(P)=1, delta_P(Q)=0,
delta_Q(P)=0, delta_Q(Q)=1. Hence they preserve R and restrict on R
to partial_P and partial_Q. Their coefficient determinant relative to
(partial_x,partial_y) is
(P_x Q_y-P_y Q_x)/kappa^2=1/kappa.
They commute on L: their commutator vanishes on K0=C(P,Q), and a finite
separable extension L/K0 has no nonzero K0-derivation.

Fix the same finite generator list g_1,...,g_m of b. On each
D_Y(g_alpha) subset X, the open immersion gives
A_(g_alpha) ~= S_(g_alpha). Thus both derivations restrict to regular
derivations of this local ring. This is a statement on the source open:
it is not delta(A) subset A. For epsilon=P,Q put
ell_(alpha,epsilon)=delta_epsilon(g_alpha)/g_alpha in S_(g_alpha).
On D_Y(g_alpha g_beta), both g_alpha/g_beta and its inverse are regular,
and the two formulas agree by
ell_(alpha,epsilon)-ell_(beta,epsilon)
 = delta_epsilon(g_alpha/g_beta)/(g_alpha/g_beta).
Commutation gives, on each member of the cover,
delta_P(ell_(alpha,Q))-delta_Q(ell_(alpha,P))=0.
So the two exact-J derivations produce compatible local logarithmic
derivatives for the chosen generators. The overlap equations
are forced by restriction of the same rational derivations; they do not
supply a new class or a global extension across D.

Differentiating the source Bezout identity gives, separately for both
epsilon=P,Q,
sum_alpha (delta_epsilon(h_alpha) g_alpha
          + h_alpha delta_epsilon(g_alpha))=0 in S.
These are exact global syzygies, but alone they encode bS=S and add no
boundary obstruction. In particular, they do not put the multipliers
h_alpha in A.

There is a stronger finite-normalization identity for each generator.
Let
F_alpha(T)=T^d+sum_(j<d) r_(alpha,j)(P,Q) T^j in R[T]
be its monic minimal polynomial over K0. Its coefficients lie in R because
g_alpha is integral and R is normal; F_alpha'(g_alpha) is nonzero by
characteristic zero. Differentiating F_alpha(g_alpha)=0 yields both
identities
F_alpha'(g_alpha) delta_P(g_alpha)
 = -sum_(j<d) (partial_P r_(alpha,j))(P,Q) g_alpha^j in A,
F_alpha'(g_alpha) delta_Q(g_alpha)
 = -sum_(j<d) (partial_Q r_(alpha,j))(P,Q) g_alpha^j in A.
Here the left sides are first computed in L; they lie in A by the displayed
right sides, while delta_P(g_alpha),delta_Q(g_alpha) individually lie in S.
Thus for the fixed finite generating set,
D_b=product_alpha F_alpha'(g_alpha) is a nonzero element of A and
D_b delta_epsilon(g_alpha) lies in A for every alpha and epsilon=P,Q.
For every actual missing prime p_i the same element gives
v_(p_i)(delta_epsilon(g_alpha)) >= -v_(p_i)(D_b).
This is one source-derived denominator bound shared by both derivations and
all actual missing primes. It is not derivative stability: D_b may vanish
on the boundary, and neither delta_epsilon(g_alpha) in A nor
delta_epsilon(b) subset b follows.

This identity is more than chart vanishing or a divisor count: for every
chosen generator it identifies an actual element D_b in the literal finite
normalization whose multiplication cancels both exact-J derivatives back
into A, with numerator fixed by the same generator's monic equation over
literal R. What remains unproved is a cross-generator or cross-prime
consequence that makes this cancellation impossible, forces D_b to be a
unit, or forces either derivative back into A.

## Scoped hostile control for the stability inference

The following control tests only the inference from an affine-plane open and
its exact-J derivations to differential stability of the complement ideal.
It is not an actual W16 finite normalization and is not spliced with any
other control.

Take
A_* = C[X,Z,W]/(XW-Z(1-Z)), embedded in S_*=C[x,y] by
X -> x, Z -> xy, W -> y(1-xy).
The defining polynomial is irreducible, and the substitution kernel has
height one and contains that relation, so this is an embedding; D(X) also
shows Frac(A_*)=C(x,y).
The surface is smooth: the three partial derivatives of
XW-Z+Z^2 vanish only at (X,W,Z)=(0,0,1/2), which is not on the surface.
The opens D_A*(X) and D_A*(1-Z) are respectively isomorphic to
D_S*(x) and D_S*(1-xy); their inverse coordinates are y=Z/X and
y=W/(1-Z). Since (x,1-xy)S_*=S_*, these opens glue to an open
U_*=Spec(S_*) in Y_*=Spec(A_*). Its nonempty reduced complement is
V(X,1-Z), with ideal b_*=(X,1-Z) and quotient A_*/b_*=C[W].
Thus this is a smooth affine surface with a genuine nonprincipal
denominator ideal (by the units argument above) and source open A^2.

On S_* take the exact-J source pair P=x,Q=y, kappa=1. Its derivations
are partial_x and partial_y. The rational lift partial_x does not preserve
A_*: partial_x(Z)=y, and y has a pole along V(X,1-Z), so y is not in A_*.
It also sends the boundary
generator X to 1, which is not in b_*. This refutes the local inference
that an exact-J frame on the source open must preserve the global boundary
ideal. Scope limit: here y is not in A_*, so R=C[P,Q] is not contained
in A_* and A_* is not the normalization of R. The control does not refute
a further implication that might use those actual-normalization hypotheses;
it shows why the finite-cover derivation formulas alone cannot supply it.

## Hostile controls, first unsupported bridge, and consumer

Nearest controls checked:

- W16_ALL_CHARTS_NORMALIZATION_IDENTITY:
  all actual charts compute the ordinary normalization A, with A a proper
  subring of S when the admitted nonempty boundary applies. Membership of
  P,Q is automatic; the result does not give A=S.
- W16_RETAINED_POLE_DERIVATION_MODULE_NOGO:
  a finite R-module containing the retained reciprocal cannot be stable
  under both exact-J derivations. This packet uses no such module.
- W16_COMMON_SOURCE_FRAME_KUMMER_NORMALIZATION:
  the same actual primes admit one common cover frame, but it gives no
  literal-R integrality producer; the retained source line stays explicit.
- The finite-normalizer-map control shows chart regularity is not global
  regularity: u_i is regular on its chart but has a pole on the retained
  source line. For q_i>1, u_i is in K_cover, not K_source; only
  u_i^(q_i)=1/x lies in K_source.
- The arbitrary-jet control has nonconstant full Jacobian and is not an
  exact-J source. It cannot be combined with a rational pole model to make
  an actual polynomial Keller pair.

First unsupported bridge: the local derivations on all D_Y(g_alpha) glue
to derivations of O_X=S, but the current hypotheses do not show their
rational extensions preserve A or b. The monic identities give
D_b delta(g_alpha) in A, not delta(g_alpha) in A; the scoped control shows
the missing conclusion is not a consequence of open-cover exact-J algebra
alone. A source-specific argument using R subset A and the same actual
generator equations would be needed to strengthen it.

Decisive consumer: W16_SCOPE_ASSEMBLY can use the theorem to rule out
nonempty-boundary routes that require the actual boundary ideal b to be
principal (one-generated), so any generating set must have at least two
elements. It does not rule out every route that assumes a global denominator
in A, since D_b itself is such a denominator. It also receives the
simultaneous D_b cancellation test for any proposed derivative obstruction.
No contradiction for an actual Keller pair, no A=S, no source finiteness,
no chart-field identification, and no JC2 conclusion is claimed.

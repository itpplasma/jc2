# The leading symmetry and the actual polynomial infinitesimal lift

10 September 2026. User-assigned lane: the speculative G_m symmetry bridge only.
Base: f58b708559c33409e4e866bf79e3feb47644f95c. The Magnus dictionary and
Newton/Wronskian work remain owned by the other lane. PLAN.md is unchanged.
Status: author paper deductions; independent review and formal verification
pending. No unrestricted JC2 theorem or historical novelty claim.

## 1. The external consumer has a genuine action hypothesis

T. Shaska, Graded Keller maps and the Jacobian Conjecture,
arXiv:2607.20210v2, Theorem 3.4, proves inversion for a plane Keller map
F equivariant for algebraic G_m actions on source and target, with the
source action nontrivial. The actions need not be linear in the original
coordinates. The proof linearizes the actions, then treats the three
weight signatures. This is not a theorem about arbitrary polynomial
vector fields satisfying eigenfunction identities.

Inspected primary HTML: https://arxiv.org/html/2607.20210v2 , Sections 2
and 3.2, especially Theorem 3.4 and the linearization step. The theorem
number here is from v2, not an older version. Only this scoped consumer
is used; no wider claim from the paper is needed.

## 2. The infinitesimal lift is automatic and UNIQUE

Let F=(P,Q) in S=C[x,y]^2 with {P,Q}=c in C*. Define

  D=(Q_y partial_x-Q_x partial_y)/c,
  E=(-P_y partial_x+P_x partial_y)/c.

Then DP=1, DQ=0, EP=0, EQ=1. For any complex constants alpha,beta,

  delta_(alpha,beta)=alpha P D+beta Q E                 (2.1)

is a polynomial derivation, with

  delta(P)=alpha P,       delta(Q)=beta Q.              (2.2)

It is the ONLY derivation of S satisfying (2.2): the difference of two
such derivations annihilates P,Q, and the invertible polynomial Jacobian
matrix then makes it annihilate x,y. Thus constructing polynomial
coefficients for a fixed-weight lift is already finished; there is no
remaining freedom in its polynomial correction terms.

The same construction is established prior art: A. Regeta, Lie subalgebras
of vector fields and the Jacobian Conjecture, arXiv:1311.0232v1, Remark 3.1
and Lemma 3.2, inspected at https://arxiv.org/html/1311.0232v1 . The existing
research/keller-sl2-reencoding-20260909.md already records the related
algebraization gap for the full sl2 action. This note does not call the
infinitesimal pullback a new inversion mechanism.

## 3. Divergence disproves the literal proposed leading-Hamiltonian lift

For every polynomial derivation delta and f,g in S,

  delta{f,g}={delta f,g}+{f,delta g}-(div delta){f,g}.

Insert (2.2) and {P,Q}=c to obtain

  div delta_(alpha,beta)=alpha+beta.                    (3.1)

This is also immediate by expanding (2.1) and cancelling mixed partials.
It holds without assuming F invertible.

The mixed-layer paper supplies, at its stated scope, a homogeneous
quadratic S0 and a primitive homogeneous H such that

  h={S0,-},       h(H)=kappa H,       kappa!=0,
  P_top=a H^p,    Q_top=b H^q,        p,q positive integers.

Thus h gives leading target weights p*kappa and q*kappa. But h is
Hamiltonian and has divergence zero. An exact Hamiltonian derivation
with these weights on the FULL P,Q would have, by (3.1), divergence
(p+q)*kappa!=0. This is impossible.

More narrowly, a polynomial derivation whose highest total-degree part
is the given linear field h can differ from h only by a constant vector
field (derivation degree convention: coefficient degree minus one).
Such a correction also has zero divergence, so this proposed
filtration-preserving lift is impossible. The same statement holds in
the degree-completed rational setting if every correction has strictly
negative derivation degree: their divergences have strictly negative
homogeneous degree and cannot supply the missing constant.

This excludes the literal instruction 'extend the leading Hamiltonian
G_m grading to the full pair while keeping that leading field'. It does
NOT exclude a nonlinear polynomial torus action in different source
coordinates. Such an action generally has terms of HIGHER total degree,
so it is not an asymptotic lower-order correction to h.

## 4. The repaired positive-weight question is exactly local finiteness

Assume F(0)=0 and JF(0)=Id, after actual affine normalization. Fix positive
integer alpha,beta. For delta in (2.1), the following are equivalent:

 (a) F has a polynomial two-sided inverse;
 (b) delta is locally finite on S;
 (c) the two spans <delta^k x:k>=0> and <delta^k y:k>=0> are finite dimensional.

Here local finiteness means that every source polynomial lies in a
finite-dimensional delta-stable complex vector space.

Proof. Let G be the unique formal inverse and embed S into C[[u,v]] by
f -> f(G(u,v)). The chain rule transforms delta into
L=alpha*u*partial_u+beta*v*partial_v. If (c) holds, there are nonzero
polynomials A_x,A_y in C[T] annihilating x and y respectively. Their
formal transforms give

  A_x(alpha*i+beta*j) [u^i v^j]G_1=0,
  A_y(alpha*i+beta*j) [u^i v^j]G_2=0.

Each polynomial has only finitely many roots. Positive weights give only
finitely many pairs i,j>=0 of any prescribed weight. Thus both G_i have
finite support. Formal inverse identities are then identities of actual
polynomials in both composition orders. This proves (c)=>(a).
If (a) holds, (2.1) is the conjugate of L on C[u,v], which is locally
finite and diagonal on monomials. Thus (a)=>(b); (b)=>(c) is immediate.
This proof needs no group-linearization theorem and works in any number
of variables when ALL weights are positive. It therefore must not be
asserted automatically from the Keller determinant in any dimension.

For opposite-sign weights finite weight support need not give finite
monomial support. If actual local finiteness is obtained, the same
formal conjugacy nevertheless rules out Jordan blocks and gives integer
weights; its finite eigenvector decompositions define an algebraic G_m
action. Shaska's PLANE theorem then supplies inversion. This last route
uses the external plane consumer rather than the positive-weight proof.
We do not infer local finiteness from formal diagonalization in either case.

## 5. Every infinitesimal neighborhood already has the formal action

The formula G(t^alpha P,t^beta Q) defines a formal source action for every
normalized Keller pair. For positive weights its finite source jets have
polynomial coefficients in t. Each jet satisfies equivariance and the group
law to its stated order, by formal substitution and uniqueness. This does
not produce finite source support for the complete action.

The fixed-point linearization is also automatic: delta(0)=0 and
Jdelta(0)=diag(alpha,beta). Thus a diagonal tangent representation and
arbitrarily high compatible action jets do not discharge Section 4(c).
No analytic/formal linearization is used as a polynomial inverse theorem.

## 6. Concrete separation on an actual automorphism

For P=x+y^2, Q=y+P^2, the inverse is

  x=u-(v-u^2)^2,        y=v-u^2.

The scalar lift delta_(1,1) is

  (x-y^2+2y P^2)partial_x+(y-P^2)partial_y,

which has coefficient degree five, divergence two and is locally finite.
For weights (1,2) the unique lift is instead

  (x-3y^2)partial_x+2y partial_y.

It has divergence three and is locally finite, but is not Hamiltonian.
Thus even actual invertibility does not validate the zero-divergence
leading-Hamiltonian repair. The explicit polynomial torus action is
G(t P,t^2 Q); both inverse compositions supply its group law.

## Remaining task

The legitimate question is to prove finite orbit spans for the UNIQUE
polynomial delta_(alpha,beta), not to construct another formal lift. This
note does not supply that premise. The next packet tests its top symbol
and gives a finite polynomial certificate interface, keeping this lane
separate from the other agent's Magnus and Newton calculations.

All arguments above are independently written, with established inputs
credited. No external proof prose or code is copied. New deductions
remain author-level and are not promoted by symbolic fixture checks.

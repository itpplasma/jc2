# A positive-Euler obstruction on the full finite normalization

2026-10-03. AUTHOR PROOF; fresh independent mathematical review NOT RUN.
Read base: 6eb206ffe6dd3b16a70633bacc9f1957e334ffdc.
Consumer: B0_NEW_GLOBAL_INPUT. No canonical status or queue promotion.

## 0. Result, scope, and the missing producer

Let P,Q in S=C[x,y] have J(P,Q)=kappa in C*. Put R=C[P,Q],
K=Frac(R), L=Frac(S), A=the integral closure of R in L, and mu=[L:K].
The original plane X=Spec(S) is an open subset of the finite normalization
Y=Spec(A). No replacement of X or its embedded function field is made.

THEOREM. For any a,b in C and positive integers alpha,beta, let

    E = alpha*(P-a)*D_P + beta*(Q-b)*D_Q.

Here D_P(P)=D_Q(Q)=1 and D_P(Q)=D_Q(P)=0. If E(A) is contained in A,
then R=A=S, and F=(P,Q) has a polynomial inverse in both orders.

Equivalently, it suffices that the reduced BRANCH divisor of the finite
map Y -> Spec(R) be invariant under the positive weighted dilation about
(a,b). The hypothesis is on that whole branch divisor, not on a chosen
component, its leading form, or the nonproper divisor with its unramified
omissions discarded from the source geometry.

The proof passes through a different global object: a normal affine surface
cone containing the WHOLE affine plane has no boundary. A contracting action
makes its divisor class group finite, whereas the original affine plane makes
that group free on every omitted divisorial component. Both properties are
proved or imported at their exact hypotheses below.

This is a conditional inverse theorem and an unrestricted obstruction to
noninverse sources, not an unconditional proof of JC2. Polynomial regularity
of E on S is automatic and is NOT E(A) subset A. No theorem producing the
latter property for an arbitrary source or a minimum RNS source is supplied.
The result applies uniformly in all degrees, all ramification and residue
indices, all q,N, and any number of missing components. No clean/full fibre
at (a,b) is assumed. All unramified omitted components are retained.

## 1. A finite obstruction map, without a quotient derivation

Define the codifferent and its quotient in the unchanged field L:

    A^vee = {h in L : Tr_(L/K)(h*A) subset R},
    Q_ram = A^vee/A.

Use the normalization/trace interface reconstructed in
`docs/finite-boundary-carrier.md`, sections 2 and 5: A subset A^vee subset S,
and D_P(A),D_Q(A) subset A^vee. Its tame height-one calculation is

    z=t^e,  A^vee_E=t^(1-e) A_E,
    length((A^vee/A)_E)=e-1.

The modules A and Q_ram are finite over R. For any polynomial target
derivation delta, its unique field lift gives an ACTUAL map

    eta_delta : A -> Q_ram,      h |-> delta(h)+A.       (1)

This map is R-linear: delta(r*h)-r*delta(h)=delta(r)*h lies in A.
It does not claim that delta acts on Q_ram. In particular no denominator
stability or finite-dimensional Weyl representation has been assumed.
The map belongs to the fixed finite module Hom_R(A,Q_ram).

For the centred weighted Euler field,

    eta_E = alpha*(P-a)*eta_DP + beta*(Q-b)*eta_DQ.     (2)

Thus the proposed closing input is a specific finite-module relation,
not an action invented on T, IT, or a finite fibre quotient.

At a smooth generic point of a branch component D, split residue fields
and complete. If delta(z) is a unit, the images of t^k, 1<=k<e, are
(k/e)*delta(z)*t^(k-e) modulo the regular lattice. They generate the
whole local codifferent quotient. If delta(z) is divisible by z, the
images are zero. Restoring an actual residue degree f multiplies the
length by f. Therefore the generic cycle of im(eta_delta) contains
exactly the full (e-1)f contributions above target components to which
delta is transverse, and zero above components to which it is tangent.
No ramified or unramified source branch is substituted for another.

Q_ram and IT have the same ramification cycle under the existing dictionary;
this packet does NOT assert a canonical isomorphism between them. The terminal
argument below reaches A=S before concluding that both vanish.

## 2. Exact regularity criterion

Let f be a reduced equation for the entire branch locus of the finite
normalization, with f=1 in the unramified case. The target is regular and
the source normal; purity of branch locus rules out an extra isolated
branch component. This is the finite characteristic-zero case of Stacks
0BMB, not a purity assertion for the nonfinite original map.

For any polynomial target derivation delta,

    eta_delta=0
      <=> delta(A) subset A
      <=> delta(f) in fR.                             (3)

Here is the local-to-global argument. At a ramified generic target divisor
z=0, the tame normal coordinate satisfies z=t^e and

    delta(t)=delta(z)/(e*t^(e-1)).

Tangential coefficient derivatives are regular after the unramified residue
extension. If e>1, a transverse delta has a genuine pole, while a logarithmic
delta preserves the local normalization. At unramified primes its lift is
regular. Normality detects membership in A at all height-one localizations;
intersect them to obtain (3). This reconstructs the existing logarithmic
normalization criterion instead of promoting it to an unrestricted action.

Use target coordinates u=P-a,v=Q-b. If E(f) belongs to fR, its quotient by f
is constant because E has degree one as a polynomial vector field. Decompose
f into weighted homogeneous parts for positive weights alpha,beta. Distinct
weights have distinct eigenvalues, so f has just one weight. Consequently

    (u,v) |-> (lambda^alpha*u, lambda^beta*v)

preserves the COMPLETE reduced branch locus and its complement. Conversely
invariance gives E(f) in fR. Constant f causes no exception.

## 3. Lift the dilation to Y, not to an assumed complete source flow

We give the finite-cover lifting step explicitly. Set B=Spec(R),
U=B minus V(f), and Y_U=pi^(-1)(U). This connected finite etale cover has
mu sheets. Choose a base point and monodromy rho:pi_1(U)->S_mu.

The loop obtained by applying one turn of C* to the base point defines
gamma in pi_1(U). Its image is central: the action map
C* times U -> U sends the two commuting factors of pi_1(C* times U)
to gamma and pi_1(U). Let M be the order of rho(gamma); M divides mu!.
It is harmless to take M=mu! when no smaller order has been identified.

The map

    C* times Y_U -> U,
    (lambda,y) |-> lambda^M . pi(y)

has a unique topological lift to Y_U taking (1,y0) to y0. Indeed, its
fundamental-group image is generated by the cover subgroup and gamma^M;
the latter is in ker(rho). The covering-space lifting criterion applies.
On {1} times Y_U the lift is the identity. Uniqueness on the connected
space C* times C* times Y_U proves the group law. No Galois hypothesis
on L/K is used.

The lift is algebraic. Its graph is a section of an already algebraic
finite etale cover of C* times Y_U. The section selects a degree-one
connected component. Connected components of a complex algebraic variety
and its analytification agree; that component is algebraic. A finite
etale map of degree one is an isomorphism, giving an algebraic section.

To extend across the branch locus, retain lambda and consider the induced
automorphism of L(lambda) above the automorphism of K(lambda) which sends
u to lambda^(M*alpha)*u and v to lambda^(M*beta)*v. The integral closure
of R[lambda,lambda^-1] in L(lambda) is A[lambda,lambda^-1]: it is normal,
finite integral over that base, and has the required fraction field.
The field automorphism preserves this integral closure. Hence the action
extends to C* times Y -> Y. Its group law extends from the dense open.

Its infinitesimal generator is M*E, by uniqueness of the extension of a
derivation through a characteristic-zero algebraic field extension.
This constructs an action on the finite normalization. It does not first
assume the original polynomial Euler field is complete on X.

## 4. Positivity produces a genuine affine surface cone

The algebraic C* action gives an integer grading on A. R has strictly
positive generator weights M*alpha,M*beta. Because A is a finite R-module,
it has finitely many homogeneous module generators (decompose a finite
set of generators into weights). Thus the weights occurring in A are
bounded below. If a nonzero homogeneous element had negative weight,
its arbitrarily high powers would contradict that bound. Hence A is
nonnegatively graded. Its degree-zero part is finite-dimensional over C
and is a domain, so A_0=C.

Divide the nonzero weights by their common gcd. This changes no ring or
variety and supplies a homogeneous element of degree one in Frac(A).
We have obtained a normal, finitely generated, positively graded domain
of dimension two with degree-zero field C. In particular Y is an affine
surface cone in the sense needed for the next lemma; smoothness of Y,
a hypersurface presentation, or rational singularities are not assumed.

## 5. Cone lemma: an affine-plane open forces the cone to be the plane

LEMMA. Let B0 be a normal finitely generated nonnegatively graded
C-domain of dimension two with (B0)_0=C. If Spec(B0) contains a dense
open subset isomorphic to A2_C, then that open subset is the whole variety.

Proof. Write C0=Proj(B0). It is a normal projective curve, hence smooth.
The quotient rational map from the affine-plane open to C0 is dominant.
Restrict to a general affine line on which it is nonconstant, and extend
to a morphism P1 -> C0 by properness of the curve. Riemann-Hurwitz in
characteristic zero forces genus(C0)=0, hence C0 is P1.

We use precisely Demazure's normal graded-ring construction and Watanabe's
class-group exact sequence, as stated in Singh-Spiroff, arXiv:0901.0686,
Theorems 2.1 and 2.2, page 2. They express B0 by an ample rational divisor
D=sum(p_i/q_i)V_i on C0 (gcd(p_i,q_i)=1, q_i>0). With l=lcm(q_i),

    0 -> Z --[1 |-> lD]--> Cl(C0) -> Cl(B0)
      -> coker[Z -> direct_sum Z/q_i] -> 0,           (4)

where the last map sends 1 to (p_i mod q_i). Its cokernel is finite.
Since Cl(P1)=Z and deg(lD)>0, the first map has finite-index image.
Therefore Cl(B0) is finite. Regrading to effective weights supplies the
degree-one fraction-field element required by Demazure. No assertion
about rational singularities has been used.

On the other hand, let E_1,...,E_r be ALL codimension-one components of
the complement of the affine-plane open. Localization of Weil divisors
shows that their classes generate Cl(B0), since Cl(A2)=0. They are
independent: if div(h)=sum n_i E_i, then on A2 the function h and its
inverse are regular by normality and have no divisor. Both belong to
C[x,y], whose units are exactly C*. Thus h is constant in the unchanged
function field, and every n_i=0. Consequently

    Cl(B0) = Z[E_1] direct-sum ... direct-sum Z[E_r].  (5)

This rederives the original-source boundary-basis argument. Equations
(4)-(5) force r=0. Any remaining complement has codimension at least two.
A regular function on the affine-plane open is then regular at every
height-one point of Spec(B0), hence belongs to B0 by normality. Thus the
restriction B0 -> C[x,y] is an equality; the original open immersion is
an isomorphism. This also rules out a residual isolated-point omission.
QED.

The crucial input is a WHOLE affine-plane open, not merely rationality,
source coordinates on a Laurent chart, or an isomorphism near one boundary
point. The argument retains all missing components simultaneously.

## 6. Terminal composition and all four identities

Apply the cone lemma to A. Sections 2-4 give its positive grading, and
X=Spec(S) is the original affine-plane open. Hence A=S. The original map
F is now finite as well as etale. Its analytification is a connected finite
cover of simply connected C2, so mu=1. Since R is normal, its integral
closure in its own fraction field is R, giving R=A=S.

There are therefore polynomials g1(u,v),g2(u,v) with

    g1(P,Q)=x,       g2(P,Q)=y.

Substitute these equalities into P and Q. Algebraic independence of P,Q
makes the embedding C[u,v] -> S injective, so also

    P(g1(u,v),g2(u,v))=u,
    Q(g1(u,v),g2(u,v))=v.

These are the four immutable target identities, conditional only on the
normalizer-regularity hypothesis of the theorem. Translating a,b was a
choice of target coordinates for the action; the identities here are for
the original P,Q, not an untransported centred map. No further source
descent, N-descent, or full-fibre assumption has entered the suffix.

## 7. What this adds, and what it does not add

For an actual noninverse source, the finite obstruction (2) is nonzero
for EVERY centre and EVERY pair of positive integer weights:

    alpha*(P-a)*eta_DP + beta*(Q-b)*eta_DQ != 0.       (6)

Thus a single proved vanishing of this explicitly defined R-linear map
would close the whole-source theorem and force IT=0. Requiring regularity
of all target translations is unnecessary for this conditional consumer.
Equation (6) is NOT a proof that such a vanishing centre exists.

The existing archive packet
`research/unblock-round-20260920/01-quasihomogeneous-nonproper-set-and-abelian-complement.md`
at c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7 already excludes positive
quasihomogeneity of the ENTIRE nonproper locus and credits Chau. That
special case is not a new result here. The present argument uses the
finite-normalizer BRANCH locus instead, leaves unramified omissions in
the affine-plane-open argument, and exposes (1)-(2) as an exact finite
obstruction map. It also supplies the standalone cone lemma and the
non-Galois power-lifting proof. No literature-priority claim is made.

This is not the unsupported inference 'an initial algebra is a cone, so
the original normalization has torsion class group'. A grading/action on
A itself is required. A degeneration or finitely many homogeneous leading
rows do not supply it. Nor does a polynomial vector field on S, a formal
flow, an action on another surface, or a locally finite subalgebra suffice.

The remaining producer is exact: derive eta_E=0 for one positive weighted
Euler direction on the SAME A from additional whole-source information,
or extract a different contradiction from the nowhere-zero family (6).
Nothing in this packet proves that producer. No old global upper-law,
vanishing, uniform extraction, or JC2 node is promoted.

## 8. Hostile controls and verification boundary

1. Punctured-plane full-J control: P=1+x^(-n), Q=-x^(n+1)*y/n.
   Set t=1/x,z=Q. Then A=C[t,z], R=C[1+t^n,z], and I=(t).
   Its branch is weighted homogeneous and the corresponding positive Euler
   lift preserves A, while T and IT are nonzero for n>1. It is not a Keller
   source on all A2: P has a pole. The boundary-basis proof fails exactly
   because t is a nonconstant unit on the punctured source. This example
   defeats applying the theorem to a Laurent source or merely matching
   its local ramification lengths.
2. Polynomial non-Keller control: (x^n,y), n>1, has a graded finite
   normalization but nonconstant Jacobian. Finiteness alone does not
   supply the final etale-cover step.
3. Nonpositive-action control: Y={xz=v(v-1)} has the hyperbolic action
   (x,v,z)->(lambda*x,v,lambda^-1*z) and the affine-plane open
   (x,w)->(x,xw,xw^2-w), omitting {x=0,v=1}. The inverse is w=v/x
   where x!=0 and w=z/(v-1) where v!=1. This is a genuine larger affine
   surface; its action is not positive and its weight-zero ring is not C.
4. An action may need an isogeny: u=t^n lifts base dilation of weight one
   only with fractional infinitesimal weight 1/n on t; replacing the base
   parameter by lambda^n gives an algebraic action. No Galois assumption
   or unjustified weight-one lift may be inserted.

The deterministic verifier checks these identities, moving-centre tangency
against parametrized curves, tame codifferent matrices with residue blocks,
finite isogeny controls, class-group exact-sequence arithmetic, and genuine
polynomial-automorphism Euler/inverse identities. They are corroborating
controls, not a finite-case certification of the theorem. The global proof
uses its written lemmas and stated classical inputs. Independent review and
repository-wide CI are NOT RUN by this packet.

# Replacement for the rejected surface proposal: polynomial Calabi-Yau completeness

9 September 2026. This is the refined A5+ metric candidate, not a repair of FSR.
The original A1 is REFUTED by the Kulikov surface, as independently recorded in
concurrent commit 855bf6e095a0f621126b79e5a5ff153e72663786. Its primary source,
Adjamagbo arXiv:1210.5281v1, Theorem 1 and the construction preceding it, was
then checked here in HTML. Its source has every FSR hypothesis and an etale
map of degree three to A2. Nothing below revives FSR or changes that review.

The new metric arguments are author derivations, independently unreviewed.
No new complete JC2 theorem, novelty certificate, or formal proof is claimed.
This proposal refines A5's rejected topology-only route by adding the ENTIRE
polynomial Kahler metric, its positivity and its determinant equation. It is
not an inference from contractibility or a new name for the false FSR theorem.

## 1. A general geometric conjecture -- OPEN

**PCY2.** Let phi be a real-valued polynomial in the four real coordinates
of C^2. Suppose its complex Hessian

    g_(i,bar j) = partial_(z_i) partial_(bar z_j) phi

is positive definite at every point and det g is a positive constant.
Then the associated Riemannian metric is geodesically complete.

Flatness is NOT assumed. These are polynomial Ricci-flat Kahler metrics:
Ric(g)=-i partial barpartial log det g=0. This is a proposed completeness
principle for a class of metrics, not a statement about a selected pair P,Q.
It is at least as strong as JC2, and may be strictly stronger. No sufficiency
proof or counterexample satisfying all these conditions was obtained.

## 2. Actual JC2 adapter and all inverse identities

For a polynomial F=(P,Q) with det DF=c!=0, put

    phi=|P|^2+|Q|^2,        ds_g^2=|dP|^2+|dQ|^2.

This is a polynomial strictly plurisubharmonic potential on the ORIGINAL C^2,
with det g=|c|^2 and flat metric. The map F is a local isometry from (C^2,g)
to Euclidean C^2. If PCY2 held, g would be complete. Here is the needed
geometric inverse argument, with completeness explicitly as a premise.

Fix p. For any target a, the geodesic starting at p with velocity
(DF_p)^(-1)(a-F(p)) exists to time one by completeness and maps to the straight
segment from F(p) to a. Thus F is onto. Any q is joined to p by a geodesic
(Hopf-Rinow); its image is the straight segment to F(q), so uniqueness of the
geodesic initial-value problem makes q the same endpoint construction. Hence
F is one-to-one. An injective etale algebraic morphism is an open immersion;
with surjectivity it is an isomorphism. Its regular inverse G=(G1,G2) therefore
consists of polynomials, and gives exactly

    G1(P,Q)=x, G2(P,Q)=y, P(G1,G2)=r, Q(G1,G2)=s.

The argument neither assumes properness nor promotes a local/formal inverse.
Completeness is precisely the missing global metric input.

## 3. The flat subclass is exactly the polynomial-map problem

The geometric enlargement is not advertised as automatically easier. In the
FLAT subclass one can prove the following converse representation.

On simply-connected C^n a flat Kahler metric has a global parallel unitary
(1,0)-coframe theta_a. The forms are holomorphic because the Kahler connection
has (0,1) part barpartial, and closed because the connection is torsion free.
Write theta_a=sum_j A_(a,j)(z) dz_j. If the metric coefficients are polynomials
in z,bar z, then

    |A_(a,j)(z)|^2 <= sum_a |A_(a,j)(z)|^2 = g_(j,bar j)(z)

gives polynomial growth for each entire A_(a,j). Cauchy estimates make these
coefficients polynomials. Integrating the CLOSED polynomial forms gives
polynomials F_a with dF_a=theta_a. Thus g=sum |dF_a|^2. Constant det g makes
|det DF|^2 constant, so det DF is a nonzero constant. This proof does not use
completeness; it constructs the developing map, not its inverse.

Consequently completeness for all such flat metrics on C^2 is EQUIVALENT to
JC2. PCY2 goes beyond this by allowing nonflat Ricci-flat metrics. A successful
method must use additional metric structure to prove completeness, not merely
repeat the existence of the developing map or the flat connection.

### 3.1 A finite holomorphic sum-of-squares potential cannot make this nonflat

A useful further all-degree lemma prevents a false expansion of the class.
Suppose phi=sum_(a=1)^N |F_a|^2+2 Re(H), with finitely many holomorphic
polynomials F_a,H, positive Levi matrix, and constant positive Levi determinant.
Then the metric is flat and arises from a TWO-component polynomial map after
one constant unitary change of ambient coordinates.

Proof. If A is the N by 2 derivative matrix of F, Cauchy-Binet gives

    det g = sum_(a<b) |det A_({a,b},{1,2})|^2.

Every holomorphic minor is bounded on C^2, hence constant (polynomial growth
or Liouville). Their common exterior vector is constant and nonzero, so the
two-dimensional column plane of A is one fixed plane E in C^N at every source
point. Every constant covector annihilating E annihilates dF, making its
component of F constant. A unitary change sends E to the first two coordinate
axes; the remaining components of F are constant and contribute no metric.
The first two components have constant nonzero Jacobian. QED.

Thus simply adding more polynomial square profiles to |P|^2+|Q|^2 does not
access the nonflat part of PCY2. General strictly plurisubharmonic polynomial
potentials have not been proved to admit this holomorphic sum-of-squares form.
No such factorization is assumed in the proposed completeness theorem.

## 4. Deeper negative tests that a metric proof must pass

### 4.1 Positivity and unit determinant without Kahler integrability are false

Use the polynomial holomorphic coframe theta=B(z) dz, with

    B(z1) = [[z1^2,1],[z1^4-1,z1^2]],       det B=1.

The Hermitian metric sum |theta_a|^2 is positive everywhere, has polynomial
coefficients and determinant one. Nevertheless the real escaping curve

    z1=t, z2=-t^3/3-1/t, t>=1

satisfies

    B(gamma(t)) gamma'(t)=(t^-2,0).

Its length is exactly integral_1^infinity t^-2 dt=1. The metric is incomplete.
It is NOT Kahler: g_(2,bar2)=1+|z1|^4, so
partial_(z1) g_(2,bar2)=2 z1 bar(z1)^2 whereas
partial_(z2) g_(1,bar2)=0. Equivalently d theta_2=2 z1 dz1 wedge dz2.
This is a same-real-dimension exact falsifier; determinant, positivity,
polynomial coefficients and a flat Chern connection alone are insufficient.

### 4.2 Kahler, flat, constant determinant without polynomiality are false

The holomorphic map

    E(z,w)=(exp(z), w exp(-z))

has determinant one. Its pullback Euclidean metric is flat, Kahler, positive
and has determinant one on all C^2, with potential

    exp(z+bar z)+|w|^2 exp(-z-bar z).

The path z=-t,w=0,t>=0 escapes with length integral_0^infinity exp(-t)dt=1.
The map also identifies z and z+2 pi i. These metric coefficients are not
polynomials. Completeness cannot be deduced from Ricci-flatness, topology and
volume normalization while ignoring polynomiality.

### 4.3 Uniform Euclidean lower bounds fail on genuine complete examples

For any m>=2, F_m(z,w)=(z,w+z^m) is a polynomial automorphism. The metric

    ds^2=|dz|^2+|dw+m z^(m-1) dz|^2

is complete, polynomial, flat and has determinant one. Along z=t and the
tangent vector v=(1,-m t^(m-1)),

    g(v,v)/|v|_Euclidean^2 = 1/(1+m^2 t^(2m-2)) -> 0.

Therefore no uniform positive Euclidean lower bound is a necessary property
of valid inputs. Along the actual curve w=-t^m the metric speed is one, so
this small ratio does not imply an escaping path of finite metric length.
An integral length argument cannot be replaced by a pointwise eigenvalue test.

### 4.4 Real convex Monge-Ampere cannot be imported

Even phi=|z|^2+|w+z^2|^2 is not convex as a real function. On the real slice
z=x,w=y it equals x^2+(y+x^2)^2; at (x,y)=(0,-1) the Hessian on that slice is
diag(-2,2). The complex Hessian is still positive with determinant one.
The real convex Monge-Ampere rigidity theorem therefore does not apply.

### 4.5 Complex dimension cannot be dropped

The known three-variable polynomial control with constant Jacobian gives a
positive polynomial FLAT Kahler metric on C^3 with constant determinant. It
is incomplete: otherwise the local-isometry argument in Section 2 would make
the control injective, contradicting its exact collision. Its determinant
and collision remain the previously replayed input; no new high-dimensional
metric theorem is assumed. PCY2 specifically has complex dimension two.

Kulikov likewise prevents replacing the underlying standard C^2 by arbitrary
factorial simply-connected affine surfaces. Its etale developing map does not
supply global standard polynomial coordinates on its source.

## 5. What to attempt next, and what does not count

First search for or exclude nonflat polynomial potentials satisfying the FULL
positive complex Monge-Ampere equation. Polynomial metrics are a larger object
class than the flat pullbacks; a genuine failure there retires PCY2 but does
not by itself refute JC2. Exact positivity on all of C^2 must be established,
not sampled on a real line or on a bounded box.

The direct target is an intrinsic length/exhaustion theorem. One sufficient
output would be a proper exhaustion rho with bounded |d rho|_g, constructed
from the polynomial metric WITHOUT assuming phi proper. Integrating that
bound makes every escaping curve have infinite length and proves completeness.
Taking rho=|F|^2 and declaring it proper would assume the JC2 input to be proved.
Neither an a priori Euclidean comparison nor metric completeness itself is
available for invoking a complete Ricci-flat classification theorem.

Alternatively derive a polynomial Kahler/determinant identity incompatible
with a finite-length escaping curve. A reduction from arbitrary such curves
to Puiseux/semialgebraic arcs would itself require a theorem; it is not supplied
by ordinary curve selection applied to an unspecified nonalgebraic geodesic.
The non-Kahler and exponential examples above are mandatory exact tests.

This candidate is high risk and not a new sufficient criterion claimed as a
solution. It changes the tools to positive complex geometry and intrinsic
length while retaining the precise dimension/polynomial/integrability gates.
No complete PCY2 theorem or JC2 proof was obtained in this screen.

## 6. Sources and review boundary

K. Adjamagbo, The complete solution to Bass Generalized Jacobian Conjecture,
arXiv:1210.5281v1, Theorem 1 and Kulikov construction (HTML inspected):
https://arxiv.org/html/1210.5281v1 . This supplies the decisive FSR falsifier,
not a completeness theorem. The concurrent review is not credited to this lane.

Y. Wang, A Liouville Theorem for the Complex Monge-Ampere Equation,
arXiv:1303.2403 (primary abstract inspected):
https://arxiv.org/abs/1303.2403 . Its explicit asymptotically quadratic hypothesis
is not present here, and already fails on the complete polynomial shears.
No theorem from an unavailable full paper is imported. No novelty or exhaustive
literature claim is made for the metric reformulation.

The developing-map and complete-local-isometry arguments are written out above
using elementary flat parallel transport, polynomial growth/Cauchy estimates,
and Hopf-Rinow. The finite checker only verifies displayed controls; it is not
an independent audit of these general arguments or of the conjectural PCY2.

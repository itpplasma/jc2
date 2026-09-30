# A complete source shear on every positive-coordinate reciprocal chart

30 September 2026. Controller discovery; independent review pending.
Consumer: the existing W16_GLOBAL/algebra/global-obstruction-descent U3 job.
This constructs an extra structure of actual R-type charts. It is not an
integrality producer or a JC2 exclusion. The B-type complement stays open.

## Claim and source contract

Let S=C[x,y], L=C(x,y), and let V=X union M be an ACTUAL affine normal
partial normalizer, with X=Spec(S), M=A1 and at most one singular point,
as in the reviewed chart adapter. Embed L in the chart field E=C(u,c),
retaining the actual whole-chart morphism and its generic domination of M.
Write

    x=u^(-q), y=phi(u)+u^n c, n=q+e,
    q>=1, e>=1, phi=sum_(j=r)^(n-1) a_j u^j, a_r!=0, r>=1.

Here e is the CHART exponent. No equality to the original prime's index
is inferred. The positive r condition is the positive-coordinate R-type
sector, not an entrance theorem for B-type primes with both coordinates
polar. A linear shift of y is allowed only when actually supplied by the
source reduction. All source functions and the target R remain fixed.

Let T=C[u,c] and I=S intersect T inside E, using the given embedding.
Then I=O(V). Indeed a regular V-function pulls back to T. Conversely an
element of S intersect T has no pole on X or at the generic point of M,
since the chart dominates M. These are all prime divisors of V; normality
gives regularity everywhere, including an isolated singular point. This
uses the ACTUAL chart map, not a claim about an arbitrary gluing.

For any integer a>=0 satisfying

    (a+1)r>=e,                                    (F)

the source derivation delta=y^a partial_x preserves I and is locally
nilpotent on I, with kernel C[y]. Its additive-group action is exactly the
extension of (x,y)->(x+t*y^a,y) on the unchanged source. It preserves the
rational source volume dx wedge dy. Thus an actual positive-coordinate
chart supplies a complete source flow, rather than merely an abstract
ruling or a rational vector field.

The least a making the derivation regular on the WHOLE chart ring T is

    a_min=max(0,ceil(e/r)-1).                       (MIN)

This minimum is also sharp for I when q=1. No sharpness for I is claimed
when q>1, where c need not belong to the original source field.

## Proof: the actual lifted field and polynomial termination

Differentiate x=u^(-q) and y=phi(u)+u^n c while holding y fixed:

    delta(u)=-(1/q)*y^a*u^(q+1),
    delta(c)=(1/q)*y^a*(u^(1-e)*phi'(u)+n*u^q*c).    (L)

These are identities in E for the extension of the ORIGINAL derivation,
not a renamed cover derivation. Each coefficient is polynomial if (F)
holds: y^a has u-order ar, and the first term in delta(c) has lowest
order ar+r-e. The other terms have nonnegative order. Thus delta(T)
is contained in T; also delta(S) is contained in S. Their intersection
is stable. For f in I, delta^k(f)=y^(ak)*partial_x^k(f), so it vanishes
for k>deg_x(f). This proves local nilpotence directly without assuming
the lifted field is locally nilpotent on all of T. In fact it usually is
NOT locally nilpotent there. Its kernel in S is C[y], and y is in I.
Exponentiation is a finite sum on each f in I and gives the asserted
source shear and its regular extension to V. Divergence in source
coordinates is partial_x(y^a)=0, proving volume preservation.

For sharpness on T, the coefficient of u^(ar+r-e) in delta(c) is

    (r/q)*a_r^(a+1),                              (LEAD)

which is nonzero and independent of c. The term n*y^a*u^q*c has
strictly higher order because r<n=q+e. A negative exponent cannot cancel.
For q=1, c=x^n*y-x^n*phi(1/x) is in S because every phi exponent lies
between 1 and n-1; c is consequently in I. A pole in delta(c) then
also refutes preservation of I. This last argument is not transferred
to q>1.

## Boundary action and isolated singularities

For k=(a+1)r-e>=0, the lifted field has

    delta(c)=C*u^k+higher terms, C=(r/q)*a_r^(a+1)!=0,
    delta(u) has order ar+q+1>k.

Thus it preserves u=0. If k>0 it is zero on that cover line, so the
induced source action fixes M pointwise. If k=0 it induces a nonzero
derivation on the function field of M: pullback to the dominant cover
line is C partial_c, and a nonconstant rational function in characteristic
zero cannot have zero c-derivative. The regular additive action on M=A1
is then a translation. To see this without a classification input, any
locally nilpotent derivation f(z)partial_z on C[z] has f constant: if
deg f>=1, repeated application to z never terminates by leading degree.
The constant is nonzero here.

Consequently, when k=0, V is smooth: its singular locus is empty on X
and has at most one point on M. Every automorphism preserves that finite
singular locus, while translations of M have no invariant singleton.
For the permitted replicas k=0 occurs exactly when r divides e and
a=e/r-1>=0. When r>e, or r does not divide e, the minimal permitted
replica fixes M. This statement uses chart r,e together as in (L); it
does not equate either with an original ramification or pole index.

If phi=0, which is outside the nonzero-prefix statement above, (L) with
the phi term omitted is already regular for a=0 and fixes M. It does
not give the nonzero coefficient (LEAD) or a moving-boundary conclusion.

## What this adds and what it cannot produce alone

Before: arbitrary positive-coordinate R-chart membership plus the source
Jacobian system. After: the SAME system has an explicit regular complete
source shear, its original invariant coordinate, an all-degree termination
formula, and a sharp cover extension threshold. No output degree, delay,
number of other primes or Kummer degree is bounded. No universal chart is
selected. The fixed-boundary and B-type complements are explicit.

This does not make delta preserve C[P,Q], nor make the target derivations
preserve I. Either such assertion needs a separate new theorem; the
construction supplies no target-ring descent or monic equation for u.

The existing selected non-Keller period/jet control passes this extra
structure too. In its source convention S=C[s,t], u=1/s,
t=u^3*c-u^2, take delta=partial_s. On the full intersection

    I=C[t,h,j,c], h=s*t, j=s^2*t, c=s^3*t+s,

the explicit action is

    delta(t)=0, delta(h)=t, delta(j)=2h, delta(c)=3j+1.

On the chart it is -u^2 partial_u+(-2+3u*c)partial_c; the boundary
action is translation. For m>=1 the already reviewed control

    k=s^2*t+1, v=k^2*(k-1), a0=-4/27,
    P_m=s*k*(3k-2),
    Q_m=t*(3k+1)/4*sum_(i=0)^(m-1)(v/a0)^i

lies in this same I, has all target polynomial periods zero, and its
source Jacobian is 1-(m+1)*(v/a0)^m. That Jacobian is NONconstant.
The finite exact oracle recomputes membership, derivation action, complete
Jacobian, moment endpoints and deliberately incorrect replicas. The
unbounded period statement is the existing frozen proof, not a numerical
integration inference.

Hence membership, this complete flow, its moving-boundary smoothness,
all those moments and arbitrary fixed jets cannot by themselves force
literal-R integrality. The unchanged retained-line valuation of 1/s is
negative while all polynomials in P_m,Q_m have nonnegative valuation.

The first unresolved implication is whether the FULL constant-Jacobian
condition together with this source-native Ga-module structure supplies
an obstruction or a finite target-ring object. The control violates that
full condition and gives no answer to it. This is a new uniform structural
lemma at a proper sector, not a completed U3 producer or a breakthrough
making JC2 mechanical.

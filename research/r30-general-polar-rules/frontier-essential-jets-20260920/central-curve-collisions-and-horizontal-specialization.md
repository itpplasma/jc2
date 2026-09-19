# Actual source-curve collisions constrain exceptional horizontal degrees

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial read: main@65d72fbee826e6194e1c718748af529f281f1f57. Concurrent main
through ab0a22d55352567acd1c2b8efafe8005ad32e67b was read before integration.
This note preserves the new Euler-budget and monic-key material. It does
not promote the root-normalizer theorem, change an existing review, or
claim an unrestricted JC2 proof.

## 1. Exact input and what is different

Assume the actual polynomial source B=C[x,y], a Keller pair F=(P,Q) with
J(P,Q)=1, and the boundary packet's normal form at its stated scope:

    R(z,w)=(z^(-m), phi(z)+z^M w),  M=m+e,
    m,e>=1,  phi=sum_(r<M) c_r z^r a finite Laurent polynomial,
    c_m=0,  phi has a positive coefficient,
    G=F composed with R in C[z,w]^2,
    J(G1,G2)=-m z^(e-1).                                  (1)

The Laurent substitution is not a polynomial source automorphism. The
application of this note to arbitrary actual missing divisors still uses
the author normal-form/polynomialization adapter from note02. All results
below can instead be read with (1) as an explicit hypothesis.

Write Jset={r:c_r!=0} and g=gcd(m,Jset). Note03 controls the GENERIC
horizontal degree n and gives a power-law normalization of the central
image with degree n0, where g|n0<=e. It deliberately did not identify
n0 with n.

The new input here is finite self-intersection of the actual polynomial
source curve R(z,0), away from z=0. Its branches must remain distinct
under F because F is a local biholomorphism at every point of A2. This
uses more than the monomial Jacobian of G on the auxiliary plane.

## 2. Power-law normalization on every horizontal slice

For s in C define

    phi_s(z)=phi(z)+s z^M,
    gamma_s(z)=(z^(-m),phi_s(z)),  z in C*,
    G_s(z)=G(z,s),
    n_s=[C(z):C(G1(z,s),G2(z,s))].                         (2)

The map G_s is nonconstant for EVERY s. Otherwise both G1_z(z,s) and
G2_z(z,s) would vanish identically, contradicting (1).

**Lemma 1.** For every s there is a polynomial normalization parameter

    h_s(z)=a_s z^(n_s)+b_s,  a_s!=0,  1<=n_s<=e,          (3)

such that G_s=(A_s(h_s),B_s(h_s)), with A_s,B_s polynomials and
C(A_s(t),B_s(t))=C(t).

Proof. The polynomial form of one-variable normalization gives a
polynomial h_s generating the image function field. This follows by
normalizing the projective rational image: the only preimage of its point
at infinity is z=infinity, so its normalized affine curve is A1 and h_s
has no finite pole. Both image coordinates are polynomials in h_s.
Its derivative divides G1_z(z,s) and G2_z(z,s), hence divides

    G1_z(z,s) G2_w(z,s)-G1_w(z,s) G2_z(z,s)
       =-m z^(e-1).

Thus h_s'=c z^(n_s-1), and integration in characteristic zero gives
(3), including n_s<=e. This argument treats a fixed s and does not assume
that the generic degree is preserved by specialization. QED.

Let

    g_s=gcd(m,support(phi_s)).

The function field of the reduced source curve C_s=closure(gamma_s(C*))
is C(z^(g_s)). Indeed it contains C(z^m); in the cyclic extension
C(z)/C(z^m), the subgroup fixing phi_s consists exactly of those roots
of unity fixing every supported power. Hence g_s|n_s. The normalization
of C_s is C*, because gamma_s has a pole at each end: x at z=0 and the
positive Laurent term of phi_s at z=infinity. The map C* -> C_s is finite:
z^(-1) is integral using x, and the largest positive term of phi_s makes
z integral over the ring after adjoining z^(-1). The normalization
parameter can be taken to be xi=z^(g_s).

## 3. Collision obstruction from the ORIGINAL polynomial source

**Theorem 2.** Fix s and a root of unity zeta satisfying

    zeta^m=zeta^(n_s)=1.

Then the Laurent polynomial

    Delta_(zeta,s)(z)=phi_s(z)-phi_s(zeta z)               (4)

is either identically zero or a nonzero Laurent monomial.
Equivalently, at most ONE supported exponent of phi_s is not divisible
by the order of zeta.

Proof. Suppose Delta is nonzero and has a root a in C*. Then

    gamma_s(a)=gamma_s(zeta a)=p0 in the ORIGINAL A2.

Since Delta is not identically zero, zeta does not belong to the subgroup
mu_(g_s) fixing gamma_s. The two parameters a and zeta a thus give
DISTINCT points of the normalization of C_s, hence distinct analytic
branches of C_s at p0.

But h_s(a)=h_s(zeta a), by (3). Moreover h_s has nonzero derivative at
both points because a!=0. The two image branches consequently determine
the SAME point of the normalization of the reduced target curve
closure(G_s(A1)), and therefore the same analytic branch there.
The polynomial Keller map F is a local analytic isomorphism at p0. Such
an isomorphism cannot send two different reduced curve germs to the same
germ. Contradiction.

Thus the nonzero Laurent polynomial Delta has no root in C*. Multiplying
it by its lowest power of z gives a polynomial with nonzero constant
term. If it had positive degree it would have a nonzero complex root.
Therefore it is constant, which proves the monomial assertion. QED.

This does NOT assert that F is globally injective, and it does not
identify a target double point with two equal original source points.
The equality of the two SOURCE points is explicitly provided by (4).
It is also not the invalid claim that a local biholomorphism forbids two
different target branches from meeting.

## 4. Arithmetic restriction for the central positive jet

Set s=0 and h=gcd(m,n0). Theorem 2 for a primitive h-th root gives

    #{r in Jset : h does not divide r} <= 1.             (5)

Since g divides m and n0, g divides h. If h>g, there must be exactly one
exceptional exponent r0 in (5), and gcd(h,r0)=g. If the support contains
at least two exponents not divisible by each candidate h>g, then

    gcd(m,n0)=g,
    gcd(m/g,n0/g)=1.                                    (6)

Equation (6) is a CONDITIONAL SUPPORT CONSEQUENCE. It is not asserted for
one-term jets, which can have no finite self-collision on their source
curve. It extends the generic coprimality test of note03 to particular
exceptional central slices when the finite-source collisions supply the
extra premise.

For a nonzero s, formula (5) must use support(phi) UNION {M}; the M-term
has coefficient s and was absent at s=0. In particular, when g=1 and
s!=0, h_s^*=gcd(m,n_s) must divide e. If it did not, a primitive h_s^* root
would move both the nonzero M-term and at least one term of phi, violating
Theorem 2. Even when h_s^* divides e, the one-exception condition on the
remaining support still applies. This last statement is about h_s^*, not
about n_s dividing e; the latter is NOT proved for special slices.

## 5. Exact application to the surviving nonmonic example

The monic-key note's example is

    m=2, e=4, M=6, phi=z^(-3)+z.

Its central source curve has

    x=z^(-2),  y=z^(-3)+z,
    x y^2=(x^2+1)^2.                                    (7)

There are actual source double points at (x,y)=(i,0),(-i,0). Their
normalization preimages are paired z,-z with z^4=-1. Both source
branches are smooth and distinct: x'=-2z^(-3) never vanishes on C*, and
the quadratic tangent forms at those two plane points have two distinct
linear factors.

If n0 were even, h0(z)=a z^(n0)+b would identify each pair in the
normalization of the target curve. This is prohibited by local
injectivity of F at the finite SOURCE double points. Thus

    n0 in {1,3},                                        (8)

not {1,2,3,4}. This does not eliminate n0=1 or 3.

The same exclusion holds for EVERY horizontal slice s in this example:
M=6 is even, so phi_s(z)-phi_s(-z)=2z^(-3)+2z has the same nonzero
roots. Thus every n_s is odd and at most four, hence n_s in {1,3}.
The actual double points move with s, but remain equal original source
points and the proof is unchanged.

This example demonstrates a constraint on positive/negative coefficients
of ONE jet which is not obtained from generic valuation orders alone.
No claim is made that the central curve in (7) is the retained divisor
selected by the Y2 endpoint. It is a separate, explicit polynomial curve
inside the SAME original source and is used only as such.

## 6. A finite specialization test once G is supplied

Write G_i(z,w)=sum_j a_(i,j)(w) z^j. Lemma 1 implies

    n_s=gcd{j>0 : a_(1,j)(s)!=0 or a_(2,j)(s)!=0}.        (9)

To justify equality, factor through z^(n_s) by (3). If all remaining
positive exponents had a common factor d>1, the generated image field
would be contained in C(z^(d*n_s)), contradicting the definition of n_s.
Conversely the gcd of the exponents itself supplies a factorization.

If n is the generic horizontal degree from note03, n divides every n_s.
There are only finitely many s for which n_s!=n: for any possible larger
gcd, every coefficient at an exponent not divisible by it must vanish.
There are finitely many exponents and at least one such coefficient is a
nonzero polynomial. These simultaneous zero sets are finite. The Jacobian
precludes a slice on which all positive coefficients vanish.

For each such s, (4)--(5) supply a new exact collision test. This is a
finite test on a GIVEN polynomial pair G, not a degree bound or an
exhaustive search through unknown Keller pairs. No coefficient data for a
hypothetical actual G have been fabricated.

## 7. Controls and limits

- The localized Jacobian-one family has m=1 in its displayed coordinates.
  Its root-of-unity collision test is vacuous; this note does not exclude
  it or replace its localized source by A2.
- The positive monomial central curve x^r y^m=c with coprime exponents has
  no finite normalization collision. Its one-term Laurent difference is
  exactly the allowed case, so (6) cannot be imposed on it.
- The polynomial non-Keller endpoint control in note03 has a one-term
  positive central jet. It is not excluded by this collision test; its
  failure is still the GLOBAL constant Jacobian.
- An automorphism is locally injective and respects the elementary
  distinct-branch argument. It has no actual missing divisor, so no
  endpoint-existence assertion is applied to it.
- Distinct branches of a TARGET curve meeting at a node do not by
  themselves satisfy the SOURCE equality used in (4).

The remaining generic g=n=1 realization problem is OPEN. This theorem
filters exceptional degrees and a nonmonic two-term example, not all
positive jets. In particular n_s=1 passes it identically. The next useful
application is to combine (9) and the actual retained-prime equations in
one supplied source record; no automatic contradiction is asserted.

## 8. Evidence, provenance and review

The power-law normalization input was already developed in note03; its
specialization argument is written explicitly here to keep n and n_s
separate. The new implication is the distinct-source-branches test and
its support consequence. Historical novelty is not asserted.

No CAS, repository-wide gate, or fresh independent review was executed
for this author note. The container could not resolve GitHub's download
host, so a full checkout/gate was unavailable; this is not a PASS receipt.
Luna should review the finite normalization of C_s, the distinction
between z and xi=z^(g_s), and the local-injectivity step before promotion.
No existing canonical status or reviewer record is changed.

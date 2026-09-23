# Transporting E1 through the NQ contraction and excluding h_N=19

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: row8c_nq_e1_transport_h19_astra_low. Reader: an independent referee
checking the original-source adapter. No authoritative state is changed.

## Carrier and theorem

Use the exact same-morphism NQ/TD carrier of the independently reviewed
E2 adapter: the original polynomial plane X=Spec C[f,u0], its marked
twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, and the NQ contraction

    contract Mbar; blow up a free point of E1 to create H;
    contract E1; contract E2.

The resulting surface S has the image L' of H and the SAME birational
morphism pi:S -> P2 satisfying pi^*(infinity)=L'. In its affine coordinates
x',y', the same original source has

    x'=f,  y'=c f^5 u0+beta(f),  c in C*, beta in C[f].

The E2 adapter already identifies the actual marked E2 with the first
ordinary blow-up of Gamma intersect infinity, Gamma={x'=0}, and gives
ord_E2(R)=-deg_u0 R for R in the original polynomial ring. Keep the
reviewed TD pole data p1=2, q1=3, and p_D:q_D=2:3.

**Theorem E1.** There is a polynomial shear u=u0+h(f), preserving this
original plane and every marked valuation, such that every nonzero
R in C[f,u] satisfies

    deg_(f,u) R <= p + 4 deg_u R whenever ord_E1(R)>=-p, p>=0.

The actual E1 is the ordinary blow-up of H intersect E2 after the first
inverse blow-up. Its generic residue parameter is lambda=y'/f^2, not in
general f^3u. Thus the same NQ/TD carrier supplies the degree-transfer
hypothesis used in the reviewed numerical Theorem T. In particular, for a
noninvertible Keller pair on this carrier,

    d=deg_u P, n=deg_u Q=3d/2, g=gcd(d,n)=d/2 >= 4.

**Corollary H19.** There is no noninvertible Keller realization with
h_N=19 on this exact carrier. The three reviewed triples give d=2,4,6,
all contradicting d>=8. In particular the two triples left after the
reviewed quadratic exclusion are now excluded at author-proof level.

The removed hypothesis is separate admission of the E1 degree transfer
within the already reviewed NQ reconstruction. No construction of NQ from
arbitrary row-8c cable data is claimed. The consumer is the h19 residual;
the first checkpoint is the marked inverse E1 centre, followed by the
hostile beta=f^4 control.

## The marked inverse blow-up

After contracting Mbar, E1 is a zero-curve. The free blow-up producing H
makes E1 a (-1)-curve meeting H and E2 at distinct transverse points.
Contract E1. Its images H and E2 now intersect transversely at the
contraction point. On this surface E2 is a (-1)-curve meeting H and E3 at
distinct transverse points. Its contraction is exactly the last step of
the displayed NQ construction.

Reverse that last step. The E2 adapter recovers the same E2 by blowing up
p=L' intersect Gamma on S. The next reversed contraction therefore recovers
the marked E1 by blowing up the point H intersect E2. This is an ordinary
point blow-up, since the contraction just reversed was a (-1)-curve
meeting its two neighbours once and at distinct points. There is no
choice of another point on E2 or an additional infinitely near centre.
Reversing the earlier creation of H and contraction of Mbar changes neither
the function field nor the generic valuation of E1.

The E2 adapter proves pi is an isomorphism near L': every pi-exceptional
curve has intersection zero with pi^*(infinity)=L', so misses L'. We can
therefore compute these two actual inverse blow-ups in P2. In coordinates

    a=X/Y=x'/y', t=Z/Y=1/y'

at p=[0:1:0], the first blow-up chart is a=s, t=s v0. Here E2 is s=0
and the strict transform H of infinity is v0=0. Their intersection is
(s,v0)=(0,0). The second blow-up chart is v0=s v, giving

    a=s, t=s^2 v, f=1/(s v), y'=1/(s^2 v).

The new exceptional curve s=0 is the actual E1, and v is its
transcendental residue coordinate. Put z=s v=1/f. At the generic point,
v is a unit, and the same chart becomes

    f=z^(-1), y'=v z^(-2), lambda=y'/f^2=v.

This verifies both ord_E1(f)=-1 and ord_E1(lambda)=0 with transcendental
residue. No monomial valuation for (f,u0) has been assumed.

## Polynomial normalization and degree transfer

Divide beta uniquely as beta=f^5 h0+b with deg b<=4. Set
u=u0+h0/c. This is a global polynomial automorphism of the source,
fixing f and preserving every deg_u0 R as deg_u R. It leaves the same
functions P,Q, the same rational maps, and the same marked valuations;
only their polynomial expressions change. The exact relation is now

    y'=c f^5 u+b(f),
    lambda=c f^3u+f^(-2)b(f),
    u=c^(-1)(f^(-3)lambda-f^(-5)b(f)).

For R=sum_(j=0)^d a_j(f)u^j, substitute the last identity and collect:

    R=sum_(j=0)^d B_j(f) lambda^j, B_j in C[f,f^(-1)].

For each f exponent i, its coefficient is a polynomial in lambda. A
nonzero such coefficient has nonzero residue because lambda has
transcendental residue. Hence no cancellation can hide the largest
f exponent across the B_j. Since f=z^(-1), ord_E1(R)>=-p implies
that every exponent in every B_j is at most p.

Give Laurent monomials f^i u^k the weight i+k, allowing negative i.
Each term of lambda=c f^3u+f^(-2)b(f) has weight at most four: the first
has weight four and the remaining terms have weight at most two.
Substitution back in a term f^i lambda^j therefore produces only weights
at most i+4j<=p+4d. The final R is polynomial in the original global
coordinates f,u; its surviving weights are exactly its ordinary total
degrees. Cancellation cannot increase this maximum. This proves E1.

This calculation also supplies the full E1 pole inequality, without
using the short-stub theorem to identify a potentially different pencil
coordinate with f. It is compatible with that theorem: the same generic
chart gives ord_E1(df wedge du)=1. Our construction explicitly keeps the
NQ coordinate f and preserves the E2 degrees needed below.

## The reviewed numerical consumer

The E2 identity survives the shear because a polynomial translation in u
preserves its degree. TD gives n=3d/2, hence d is even and d does not divide
n. Thus Q already has least u-degree among Q-E(P), E in C[t]: a term of
E(P) has highest positive u-degree kd, which cannot equal n; subtracting
it cannot lower n. The pair is still polynomial Keller after the source
shear, and invertibility is unchanged.

The reviewed Theorem T proof uses only this global polynomial Keller
carrier, noninvertibility, the degree transfer, its degree-similarity
lemma, and the quoted Heitmann gcd bound. Its degree-similarity conclusion
gives total degrees (deg P,deg Q)=(2G,3G), where G is their integer gcd.
The quoted bound gives G>=16. Applying E1 with p=p1=2 yields

    32 <= 2G = deg P <= 2+4d.

Thus d>=8. Equivalently the same T arithmetic gives g=d/2>=4. This
application supplies exactly the previously conditional chart input;
it uses no additional two-output box or higher common-chart exclusion.

At h_N=19, the reviewed H19 classification leaves the triples
(0,4,0), (1,2,1), (2,0,2). The reviewed E2 adapter identifies their
original u-degree pairs as (2,3), (4,6), (6,9). The shear preserves all six
degrees. Each violates d>=8, proving Corollary H19. Their contradictions
are respectively 32<=10, 32<=18 and 32<=26.

## Hostile controls and scope

For beta=f^4 and c=1, no shear is needed. The transported chart gives
u=-z+lambda z^3 and lambda=f^3u+f^2. Thus ord_E1(u)=1; the raw proposed
ray (-1,3) fails, while every step of the degree transfer remains valid.
The polynomial R=f^2(f^3u+f^2)^d has E1 pole exactly two and degree
2+4d, showing that the transfer accommodates the hostile coefficient and
can be sharp. No zero-corner-defect identity is used.

The Morrow dependent-output pair has zero Jacobian, so it cannot use T's
Keller degree similarity and Heitmann consumer. The formal h19 pair lies
in C[[f]][u], lacks this admitted E1 pole bound and is not a polynomial
Keller pair. Its finite truncations have nonconstant Jacobian. The graded
C times C-star control lacks the complete polynomial source. These
controls do not meet the consumer's hypotheses.

The dimension-two step is the marked sequence of ordinary point blow-ups
on a smooth surface, followed by the plane degree-similarity/gcd theorem.
The three-dimensional normalization control has none of this marked
surface geometry and is not declared invertible.

No first failed bridge remains in the displayed author proof. Independent
review is owed on the exact inverse E1 centre, normalization preserving
E2 degrees, and use of T with only its explicit numerical inputs. General
row-8c NQ production and unrestricted JC2 remain OPEN. Stronger numerical
consequences on this admitted carrier are not asserted in this packet.

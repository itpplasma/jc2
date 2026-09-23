# Generic (4,6), I=1: exclusion of the first residual e=5 cell

STATUS: AUTHOR-PROOF; fresh independent Luna review required.

CLAIM. No actual plane Keller source has complete irreducible nonproper
divisor with birational polynomial normalization of degrees (4,6), generic
infinity, intrinsic finite excess I=1, a finite multibranch point, and
missing normal index e=5. The reviewed source entrance makes its field
degree mu=10. This is one residual R6 cell, not unrestricted JC2.

Original carrier: R=C[P,Q] inside S=C[x,y], Y the normalization of Spec R
in Frac S, and the actual open X=Spec S inside Y. Lowercase p,q below
parametrize the target divisor and are not the Keller coordinates P,Q.

The new obstruction is topological: neither possible distinguished cable
piece can sit inside the actual source S3. It does not require a transverse
knot inequality, a framing formula for an unknot, or a degree-ten cover
census. The exact base revision and dependency hashes are in freeze.json.

## 1. Actual source entrance and the literal generic end

Use the independently passed sections 1--3 of
`research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`
and its `review-luna-full-8037da93/review.md`, at the same scope reconstructed
in the reviewed special-(4,6) packet. Their source identities are

    c=e-J>=1, mu-1=e+IJ-L, L>=0,
    n_y=mu-b_y e-Delta_y, Delta_y>=0.

For I=1 and a multibranch point they force mu=2e, c=1, L=0;
the same finite normalizer Y is smooth, its only omitted prime M is A1,
its residue degree is one, and its normal index is e. No condition at
infinity is used in that implication. At e=5 this gives mu=10, with one
missing five-cycle and five retained sheets at the target meridian.

Generic infinity means 2 p4 q5 - 3 p3 q6 != 0. In the actual corner
u=q^(-1/6), the first odd term of u^4 p occurs at j=1: its coefficient
is a nonzero scalar times p3-2 p4 q5/(3 q6). Thus the reviewed CAP-SI
adapter (despite its historical title) applies with m=2, (r,s)=(2,3),
gcd(m,j)=1. Its literal end recognition, valid also at j=1, gives

    J_infinity=C_(2,11)(T(2,3)), a=mrs-j=11.

Specifically use `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md`
sections 1--3 and its `review-opus/review.md`. Its hypotheses are SP1/SP3
and the actual plane; neither its contract nor Lemma A' assumes j>1.
The end is positive since a=11 explicitly, so no general positivity import
is needed. All retained tubes, the omitted tube and the original source
S3 are kept in this same compactification.

The Luna-reviewed Bridge B reduction at
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`
sections 0--3 (review in `review-luna-20260922/review.md`) now gives

    c_infinity=m(r-1)(s-1)+(m-1)(a-1)=14,
    B=ma-c_infinity=8,
    pi_*(lambda)=-ell_1-14 m_1,
    pi_*(m_M)=5 m_1,
    N_*=5/gcd(5,8)=5, A_*=8,
    h_*=8 m_M-5 lambda.

Here lambda is the actual source cap meridian, not m_M; m_1,ell_1 are
the positive meridian and preferred longitude of the target cable. Thus
the missing filling introduces a Seifert exceptional fibre of order 8.
This fixes the exact peripheral data before using topology.

## 2. Two elementary embedding facts

If a compact connected orientable 3-manifold W is embedded in S3 and has
exactly one torus as boundary, then

    H1(W;Z)=Z.

Indeed the torus separates S3 and its other side W' is connected.
Mayer--Vietoris gives H1(T2;Z) isomorphic to H1(W;Z) direct sum
H1(W';Z), so both groups are torsion-free. The fundamental class map
H3(S3) -> H2(T2) is an isomorphism, whence H2(W)=H2(W')=0.
Since chi(W)=chi(boundary W)/2=0, its first Betti number is one.
This is an obstruction for the actual submanifold in the completely filled
S3, not an assertion that torsion survives arbitrary gluing.

For an orientable Seifert manifold with one boundary torus, base genus g,
and exceptional orders alpha_i, its abelianization has free generators
from the 2g base handles, plus h,q_i with relations

    alpha_i q_i+beta_i h=0, gcd(alpha_i,beta_i)=1.

There is no extra relation on h,q_i because the boundary generator can be
eliminated from the surface relation. Thus its first Betti number is 2g+1.
If two or more alpha_i share a prime p, reduction modulo p shows an
extra dimension beyond this rational rank: each corresponding relation
forces h=0, while their q_i remain free. In particular H1 has p-torsion.
Consequently a one-boundary Seifert submanifold of S3 has genus zero and
cannot have two cone orders divisible by the same prime.

## 3. Exhaust the distinguished cable piece

Let C_* be the connected lift of the cable space containing the missing
five-cycle. This is the orbit of the cable-space group, not of the entire
knot group. Let k_* be the number of its retained boundary tori, and
restore every one of those retained tubes. Bridge B section 3 gives

    D_*=5(1+k_*), d_*=5k_*,
    1-2g_b-t-sum(1-1/alpha_i)=(k_*-1)/2,
    t>=1, d_*<=5.

Here t is the number of outer boundary tori over the companion/cable
splice. Every genuine alpha_i is 2, since this is a cover of the annulus
with one order-two cone. Therefore k_* is either zero or one.

If k_*=0, the displayed equation is

    2g_b+(t-1)+v/2=1/2,

where v counts the genuine order-two cones. Hence g_b=0,t=1,v=1.
Fill its missing boundary by the actual lambda. The result has exactly
one boundary torus (the outer splice), with base disk and cone orders
2 and 8. This actual filled cable submanifold is embedded in the complete
source S3. Section 2 gives a contradiction, since its H1 has 2-torsion.
Other retained cable components and companion pieces lie on the other
side of that torus; none has been omitted from the source filling.

If k_*=1, the equation forces g_b=0,t=1,v=0. After its retained filling,
C_* is T2 times an interval, with one missing and one outer boundary.
Before fillings its degree is D_*=10=mu: every sheet belongs to C_*.
There is exactly one degree-ten lift of the splice torus. Thus the whole
inverse image Q of the trefoil exterior is connected, is an unbranched
degree-ten cover, and has exactly one boundary torus. The actual source
S3 contains Q unchanged; filling the other side of its boundary consists
of this cable collar and the missing cap. Section 4 excludes Q itself.

## 4. No connected-boundary degree-ten trefoil cover embeds in S3

The trefoil exterior group is <x,y | x^2=y^3>, with central regular
Seifert fibre h=x^2=y^3. In a connected degree-ten cover its monodromy
acts transitively on ten sheets. Centrality makes all cycles of rho(h)
have the same length k: a power fixing one sheet fixes its entire orbit.
Thus k divides 10 and k is one of 1,2,5,10. The base orbifold cover has
degree d=10/k and Euler characteristic -d/6, since the trefoil base is
a disk with cone orders 2 and 3. Its boundary is connected, its base is
orientable, and its exceptional orders can only be 2 or 3.

If k=2 or 10, rho(h) consists of an odd number 10/k of even-length
k-cycles. This permutation has no square root: squaring an odd-length
cycle keeps it odd, while squaring an even-length cycle produces two
cycles of equal length. But rho(x)^2=rho(h), a contradiction.

For k=5, d=2. If the base has genus g, a2 order-two cones and a3
order-three cones, orbifold Euler characteristic reads

    1-2g-a2/2-2a3/3=-1/3,
    12g+3a2+4a3=8.

The only nonnegative integer solution is (g,a2,a3)=(0,0,2).
This gives two order-three cones, hence H1(Q) has 3-torsion.

For k=1, d=10 and the same equation reads

    12g+3a2+4a3=16.

Its only solutions are (0,0,4), (0,4,1), and (1,0,1).
The first gives 3-torsion; the second gives 2-torsion; the third gives
first Betti number three. All contradict H1(Q)=Z from Section 2.
This excludes every possible degree-ten connected-boundary cover Q,
and therefore excludes the last cable case. The claim follows.

## 5. Scope and controls

The generic end adapter transfers, but the special-infinity cusp cutoff
does not. The already reviewed exact control

    p=t^2+t^3+t^4, q=t^4+2t^5+(7/3)t^6

is birational, has infinity defect -3 and a cusp (2,9). It prevents
concluding e<=4 from curve degrees alone at generic infinity. We have
instead excluded its hypothetical actual-source marked end at e=5.
The ordinary generic nonprimitive cyclic-complement theorem also does
not cover this nonordinary (2,9) cusp.

No enumeration or CAS output is used as proof. All finite possibilities
in Sections 3--4 are explicitly exhausted by the displayed equations.
The genuinely new consumer is the degree-ten trefoil-cover embedding
obstruction together with the two cable alternatives. Its applicability
uses the original plane's source S3 and the reviewed one-prime entrance.
The dimension-three normalization control has neither this source sphere
nor a plane-curve cable end and is unaffected.

No claim is made for e>=6, generic infinity at other degree types, I>=2,
reducible support, several missing primes or singular Y. The no-multibranch
case is already covered by the separate reviewed node-free theorem and
is not re-proved here. A failed review of the source adapter would leave
Sections 2--4 as an explicit conditional marked-end exclusion.

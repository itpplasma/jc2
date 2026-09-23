# The actual special (4,10), I=1, j=9 sector is empty

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: Astra Low cap worker. No authority edits or self-promotion.

## Claim, carrier, and reviewed inputs

No actual plane polynomial Keller map over C has complete nonempty
irreducible nonproper divisor D with birational polynomial normalization
of exact coordinate degrees (4,10), intrinsic finite excess I=1, and
literal first odd infinity index j=9. No normal-index bound is assumed.
Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, original
plane X=Spec S, full missing support, all retained labels, and the same
connector frame throughout. The curve polynomials p(t),q(t) are not the
Keller pair; birationality means C(p,q)=C(t).

The exact paths and source hashes are in inputs.json. The inputs are:

1. The reviewed slack-one `01-source-extension.md`, sections 0--3,
   with its full Luna review: at a finite multibranch point the actual
   I=1 source gives smooth Y, sole residue-one missing M=A1 of index
   e>=2, mu=2e, and an isolated finite cusp (2,2e-1).
2. CAP-SI with its scoped Opus review, and the reviewed actual (4,10)
   application in `bb3-r6b-lemma-w-all-types/review-opus/review.md`,
   section 3 including repair R1: a=20-j and exclusion of e<=4 for
   all odd a=1,...,19. Author-level Lemma W is not used.
3. Bridge B sections 0--4 and its Luna review: signed cap lattice,
   retained fillings and full actual-source star.
4. `r6-c25-a17-e5/proof.md`, sections 1--4, and its extension sections
   1--2, with their Luna reviews: integral homology of submanifolds of
   S3, companion Euler accounting, ordinary companion obstruction.
   These statements concern the same T(2,5); the changed edge slope is
   derived here, not imported from the a=17 calculation.
5. C410 and its independent review: for the same birational polynomial
   (4,10) curve, j>=5 bounds any finite cusp (2,n) by n<=11.
6. Node-free exclusion and its review: a complete nonempty irreducible
   A1-normalized actual nonproper divisor cannot be everywhere finite
   unibranch.

The j7 and j13 proofs/reviews are pinned comparison inputs. Their
conclusions at other levels are not used in place of this calculation.

## Signed cap and full source sheets

Here a=11, c_inf=2(2-1)(5-1)+(11-1)=18, B=2a-c_inf=4.
Write G=gcd(e,4), N=e/G, A=4/G. Bridge B gives the primitive fibre

    h_*=A m_M-N lambda.

Let C_* contain the missing peripheral orbit. It has k retained tori,
each of degree N, with 0<=k<=G; its degree is N(G+k). After retained
fillings the base has genus b, one missing and t>=1 outer boundaries,
and v inherited order-two cones. Its Euler equation is

    4b+2(t-1)+v=G-k.                                  (1)

For e=5 and6, A is respectively 4 and2. The missing filling therefore
adds a genuine even-order cone in both cases. The filled C_* embeds in
the actual S3. Its H1 is torsion-free of rank t; the Seifert homology
presentation forces b=0 and v=0, since two even cone orders would
produce 2-torsion. No regular or zero-distance filling is used here.

Keep every lifted splice torus. By the reviewed source-star argument,
each raw companion has one edge to C_* and r_i retained solid-torus
leaves. After those leaves are filled it is a one-boundary Seifert
submanifold Q_i of S3. Let L_i be its edge degree, n_i its fibre degree,
and q_i=L_i/n_i. Every leaf has degree n_i and fills regularly, since
m0 is trivial on it and h0=10m0+ell0 acts as its longitude. Thus

    D_i=n_i(q_i+r_i), sum_i L_i=N(G+k), sum_i D_i=2e.   (2)

The genus of Q_i is zero, with cone indicators a2,a5 in {0,1}. Comparing
its orbifold Euler characteristic with that of the raw cover gives

    1-a2/2-4a5/5=-3(q_i+r_i)/10+r_i,
    7r_i=3q_i+10-5a2-8a5.                            (3)

For q_i=1 only r_i=0,a2=a5=1 is possible: the four right sides are
13,8,5,0. An ordinary one-boundary degree-D companion has no retained
leaves. Its negative base Euler characteristic forces base degree one,
so h0 acts as one full D-cycle. In the torus-knot group x^2=y^5=h0,
a square root of a full even cycle cannot exist: it commutes with that
cycle, hence is a power, and 2u=1 modulo even D is insoluble. This is
the reviewed ordinary even-degree companion obstruction.

## e=5

Here (G,N,A)=(1,5,4). With b=v=0, (1) forces k=1,t=1.
Then sum L_i=10=sum D_i. Equation (2) forces r_i=0, and the sole
companion is an ordinary degree-ten one-boundary cover, impossible.

## e=6: all outer orbits and arbitrary twists

Here (G,N,A)=(2,3,2), and (1) gives exactly

    (k,t)=(0,2) or (2,1).                             (4)

On the actual splice torus the positive meridian and preferred longitude
satisfy hC=11m0+2ell0, h0=10m0+ell0. Choose d=6m0+ell0.
The determinant of (d,hC) is 12-11=1, and direct substitution yields

    m0=2d-hC, ell0=6hC-11d, h0=9d-4hC.              (5)

Let H and T be the commuting actions of hC and d on any outer orbit.
H has only cycles of length 3, because its cycle length on the entire
connected cable component is N=3. The pair (T,H) is transitive on that
outer orbit. Consequently L=3l and T permutes its l H-cycles as a single
l-cycle. There is an arbitrary twist s modulo3 with T^l=H^s; this
follows by following a point around the l quotient cycles and commuting
with H. No choice s=0 is assumed.

In the first case of (4), total L=6 on two nonempty orbits forces
L_1=L_2=3, hence l=1. In the second case, its sole orbit has L=12,
hence l=4. These exhaust all outer orbits allowed by the source cap.

On either orbit the actual companion fibre is Z=T^9 H^(-4).
Since gcd(9,l)=1 for l=1,4, Z is transitive on the l H-cycles.
Moreover

    Z^l=H^(9s-4l),

whose exponent modulo3 is -l, nonzero for both l=1 and4. Thus Z^l
is a full 3-cycle on each H-orbit. Therefore Z itself is a full 3l-cycle,
for every s modulo3. It follows that n_i=L_i and q_i=1 for every edge.
Centrality of the companion fibre on its connected raw companion
propagates this same n_i to all its retained leaves.

Equation (3) now forces every r_i=0, hence every D_i=L_i. If (k,t)=(0,2),
there are two companions with (L_i,n_i,q_i,r_i,D_i)=(3,3,1,0,3),
so sum D_i=6 contradicts the actual mu=12. If (k,t)=(2,1), the sole
companion has (12,12,1,0,12), an impossible ordinary even-degree cover.
This excludes e=6 without dropping a retained leaf or assigning twists.

## Entire-sector composition and controls

In the literal parameter u=q^(-1/10), write p=u^(-4) sum a_i u^i.
The same j=9 in CAP-SI and C410 says a1=a3=a5=a7=0 and a9!=0.
Thus a=20-j=11 and C410's j>=5 hypothesis applies to this same curve.
If a finite multibranch point exists, input 1 gives its isolated cusp
(2,2e-1); C410 gives 2e-1<=11, hence 2<=e<=6. Input 2 excludes e<=4,
and the new calculation excludes e=5,6. If there is no finite multibranch
point, input 6 excludes the divisor directly. This exhausts the claim.

The closest hostile local Euler record q=3,r=2,a2=1,a5=0 satisfies (3).
It is not excluded by Euler arithmetic alone. For this literal slope,
an abstract outer torus orbit with N=3,l=3 has q=3 for every twist;
such L=9 is excluded here by (4) and the complete sheet totals, not by
a false universal assertion that q=1. This is a torus/Euler control,
not a compatible complete cover or actual Keller source.

The decisive information beyond that control is the actual S3 cap
shape, literal edge word and full source sheet budget together. These
are dimension-two data; the three-dimensional control in
`docs/control-normalization.md` has no source S3 or rational plane-curve
cusp contract. No claim for other j, other degree types, I>=2, reducible
support, or unrestricted JC2 is made. The executable corroborates only
finite torus actions and rational Euler arithmetic; topology and source
admission rest on the written proof and scoped reviewed inputs.

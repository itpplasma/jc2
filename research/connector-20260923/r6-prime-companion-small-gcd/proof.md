# Signed small-gcd cap obstruction and the remaining (4,10), I=1 levels

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Owner: connector contribution. No authoritative graph status is promoted.
Initial source revision: `9a1d5c937df1c6ef7fab93ac37c5d21e8663d9d5`.
Pre-publication refresh: `8405747c9dff3006d04e67b096a7469248a11717`.
The intervening commits add a separately reviewed j=9 exclusion and an NQ/E2
adapter; none changes the inputs below. The j=9 proof was read: its literal
slope argument is preserved, and j=9 is not claimed as a new closure here.

## 0. Results and precise scope

**Theorem SG.** Keep an actual plane Keller source at the reviewed smooth,
one-missing-prime, residue-one marked-cap contract, with normal index e>=2,
field degree mu=2e, and literal target end C_(2,a)(T(2,p)), where a>0 is odd
and p>=5 is prime. Put

    c_inf=a+2p-3, B_cap=2a-c_inf=a-2p+3.

If B_cap is nonzero and gcd(e,B_cap)<=2, this source is impossible.
The sign of B_cap is unrestricted. In particular signed cap orders +1
and -1 are REGULAR fillings, not exceptional cones.

**Theorem R410.** No actual plane Keller source has a complete nonempty
irreducible nonproper divisor D with birational polynomial normalization
of exact coordinate degrees (4,10), intrinsic finite excess I=1, and
literal first odd infinity exponent j in {11,15,17,19}. Together with the
separately reviewed j=1,3,5,7,9,13 sectors, this excludes the entire (4,10),
I=1 source profile. This is a source-class exclusion, not unrestricted JC2.

The new mechanisms are (i) an integral companion inequality for every
prime companion T(2,p), (ii) a small-gcd argument that includes the
previously omitted regular-cap case, and (iii) the j=19 outer slope.
Theorem SG gives all-index exclusions at j=11 and15 without a cusp
ceiling; C410 is used for the full j=17 and19 compositions.

Carrier throughout: R=C[P,Q] inside S=C[x,y], K=Frac(R), L=Frac(S),
mu=[L:K], A the integral closure of R in L, X=Spec(S) inside Y=Spec(A).
The original X, all retained and missing markings, the full source S^3,
and one connector frame are retained. Lowercase p_curve(t),q_curve(t)
parametrize D; they are not P,Q. Birationality means
C(p_curve,q_curve)=C(t). I is the sum of mult(beta)-1 over finite analytic
branches, not a contact count. B_cap below is the signed cap number, not
the Keller-lift image called B in the immutable target.

## 1. Frozen imports and actual-source admission

All repository inputs in this section are read at the initial revision
above. Reuse their unchanged scoped reviews; this paper is not a review
of its own new claims.

1. `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`,
   sections 0--4, with `review-luna-20260922/review.md`: actual signed
   peripheral image, distinguished cable lift, regular retained fillings,
   and the complete source-star decomposition. Its formula (3.3)
   explicitly retains negative B_cap; B_cap=0 is a separate fibre filling.
2. `research/connector-20260923/r6-c25-a17-e5/proof.md`, sections 1--3,
   and `extension.md`, sections 1--2, with their Luna reviews: integral
   homology in the same source S^3 and complete companion accounting.
   For general prime p these elementary companion statements are
   re-derived below, rather than silently importing the p=5 formula.
3. `research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`,
   sections 0--3, with `review-luna-full-8037da93/review.md`: for an
   actual complete irreducible A1-normalized divisor with I=1 and a
   finite multibranch point, the source has mu=2e, smooth Y, a sole
   missing M=A1 of residue degree one and index e, and an isolated
   finite cusp (2,2e-1). The entrance has no coprime-degree restriction.
   Only its reviewed 01 statement is imported, not a rejected later
   composition.
4. `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md` and
   `review-opus/review.md`; the actual (4,10) application and repair R1
   in `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`,
   section 3: the literal end is C_(2,20-j)(T(2,5)), j is odd with
   1<=j<=19, and e=2,3,4 are already excluded at every such end.
   R1 uses the nonzero polynomial approximate square root to prove
   20-j>=1. No unproved uniform bound on j is inserted here.
5. `research/coord-20260922/bl2-r6b-410-cusp-ceiling/proof.md` with
   `research/coord-20260922/bl3-review-c410-cusp-ceiling/review.md`:
   the same birational (4,10) polynomial curve has cusp exponent
   n<=11 when its first odd literal infinity exponent j>=5.
6. `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/node-free-exclusion.md`
   with `review-node-free-694ae756/review.md`: the complementary
   complete irreducible A1-normalized everywhere-finite-unibranch
   source is excluded, with no end or degree restriction.

The j=7 and j=5 cap packets and their reviews were read as comparison
inputs. Their restriction to a positive even exceptional cap is not
assumed for the new G=2 regular-cap case.

Primary convention receipt: Klaff--Shalen, *The diameter of the set of
boundary slopes of a knot*, AGT 6 (2006), pp.1095--1112, sections 2.1--2.2,
printed p.1105, establishes the annulus/one-cone cable-space convention.
The publisher PDF page was read and visually checked in this session:
https://msp.org/agt/2006/6-3/agt-v6-n3-p04-p.pdf . No stronger source
admission theorem is imported from this reference. The signed slopes
used below come from the actual Bridge-B markings and are re-computed.

## 2. The signed cable and every companion piece

Set G=gcd(e,B_cap)>0, N=e/G, and A_cap=B_cap/G. Bridge B gives

    h_*=A_cap m_M-N lambda.

N is the lifted cable-fibre degree, not a projection-puncture count.
The distinguished cable lift C_* contains the e-sheet missing orbit
and k retained peripheral orbits, each of degree N. Thus

    deg(C_*)=N(G+k), 0<=k<=G.

After restoring those k retained tubes, let b be its base genus,
t>=1 its outer boundary count, and v the number of inherited order-two
cones. The annulus with one order-two cone has characteristic -1/2.
The base-cover degree is G+k, so restoring the k disks gives

    4b+2(t-1)+v=G-k.                                  (2.1)

For B_cap!=0 the missing filling is Seifert: it adds a cone of order
|A_cap| when |A_cap|>1, and no cone when |A_cap|=1. A connected
submanifold of S^3 with t torus boundary components has torsion-free
H1 of rank t. Its Seifert homology presentation consequently forces
b=0 and at most one inherited order-two cone, v<=1. If |A_cap| is
even and greater than one, it also forces v=0: two even cone orders
would give 2-primary torsion. This argument uses |A_cap|, not its sign.

Cut along ALL lifted cable/companion tori in the filled original S^3.
Their incidence graph is a tree, since a cycle would be a free quotient
of pi1(S^3). Every cable component other than C_* contains only retained
sheets; after their actual meridional fillings its cover extends
unbranched over a solid torus. It is therefore a solid-torus leaf.
Every companion component has exactly one edge to C_*: two would give
a graph cycle, and none would disconnect it from C_*.

There are t raw companion components. Fill the r_i purely retained
solid-torus leaves adjacent to the i-th one, to get Q_i with one torus
boundary in the SAME S^3. Write n_i for its companion-fibre degree and
L_i=n_i q_i for the edge degree toward C_*, where q_i>=1 is an integer.
Each retained leaf has degree n_i: on that orbit its meridian m0 is
trivial and h0=2p m0+ell0 acts as the transitive longitude. It fills
regularly in the lifted companion fibration. Consequently

    D_i=n_i(q_i+r_i),
    sum_i L_i=N(G+k),     sum_i D_i=2e.                (2.2)

No companion sheets or retained leaves are discarded in these equalities.

Because p is prime, the only genuine cone orders on the lifted
companion base are 2 and p. The same integral-homology argument gives
genus zero and at most one cone of each order. With a2,ap in {0,1},
compare its characteristic before and after the r_i regular fills:

    1-a2/2-ap(1-1/p)=(q_i+r_i)(2-p)/(2p)+r_i.

Equivalently,

    (p+2)r_i=(p-2)q_i+E_i,
    E_i in {2p,p,2,2-p}.                              (2.3)

The primality hypothesis is essential to this four-value cone list;
no extension to composite p is asserted.

## 3. Two integral companion lemmas

**Lemma 3.1 (strict ratio).** Every nonnegative integral record in (2.3)
with q>=1 satisfies r<q. In particular D<2L.

If r=q+z with z>=0, equation (2.3) becomes

    E=4q+(p+2)z.

For z=0, none of 2p,p,2,2-p is a positive multiple of four, since p
is odd. For z>=1, the right side is at least p+6, so only E=2p could
remain. If z>=2 it exceeds 2p. If z=1 it requires 4q=p-2, again
impossible since p is odd. This proves the strict inequality without
a q, r, degree, or normal-index bound.

**Lemma 3.2 (no 3:1 record).** No record in (2.3) has q=3r>0.
Indeed it would give E=-2(p-4)r<0, hence E=2-p and

    2(p-4)r=p-2.

For p=5 this is 2r=3. For p>=7 even the r=1 left side is greater
than the right side. There is no positive integral solution.

The p>=5 guard is real: the out-of-scope trefoil p=3 has q=3,r=1,
whose restored orbifold characteristic is 1/3. Omitting integrality
also fails: at p=5, q=9/2,r=3/2 is compatible with E=-3.

**Lemma 3.3 (ordinary even cover).** An ordinary connected one-boundary
cover of E(T(2,p)) of even degree D cannot embed as such a companion
piece in S^3. With r=0 the only negative characteristic among
1,1/2,1/p,(2-p)/(2p) is the last. Cover multiplicativity therefore
forces base degree one; h0 is one full D-cycle. The relation x^2=h0
in the torus-knot group is impossible for an even full cycle (a square
permutation has positive sign). This is the ordinary companion
obstruction, not an assertion about companions with retained leaves.

## 4. Proof of Theorem SG

If G=1, A_cap=B_cap is nonzero and even, so v=0. Equation (2.1)
forces k=1,t=1. The unique companion has L=2N=2e=D, hence r=0 by
(2.2), and Lemma 3.3 excludes it.

If G=2, retain v=0 OR 1 even when the cap is regular. After b=0,
the complete list allowed by (2.1) is

    (k,t,v)=(2,1,0), (0,2,0), (1,1,1).                (4.1)

The first case has one ordinary companion of degree 2e, excluded by
Lemma 3.3. In the second, sum L_i=2N=e whereas sum D_i=2e; Lemma
3.1 gives sum D_i<2 sum L_i=2e, a contradiction. In the third, one
companion has L=3N and D=4N. Thus n q=3N and n r=D-L=N, giving
q=3r>0, contradicted by Lemma 3.2.

This treats odd and even signed cap orders, in particular A_cap=+1
and -1, without changing their filling type. The proof uses no outer
slope, index bound, subgroup census or cusp ceiling. Theorem SG follows.

## 5. The remaining (4,10) indices and the j=19 slope

For the actual (4,10) source, CAP-SI gives

    a=20-j, c_inf=a+7, B_cap=a-7=13-j.

The following table states every residual e=5,6 checkpoint. j=9 now
has a separate reviewed proof and is listed only for comparison.

| j | B_cap | e=5: (G,A_cap) | e=6: (G,A_cap) |
|---|---:|---|---|
| 9  |  4 | (1,4)  | (2,2) |
| 11 |  2 | (1,2)  | (2,1) |
| 15 | -2 | (1,-2) | (2,-1) |
| 17 | -4 | (1,-4) | (2,-2) |
| 19 | -6 | (1,-6) | (6,-1) |

Theorem SG excludes every entry except j=19,e=6. It actually excludes
all indices at j=11 and15 because gcd(e,+/-2)<=2 for every e. At j=9
and17 it excludes every index not divisible by four, without a cutoff.

At j=19,e=6, a=1, B_cap=-6, G=6, N=1, A_cap=-1. This is a regular
missing filling; it creates NO cone. On the actual splice torus use
positive meridian m0 and preferred longitude ell0. Put

    hC=m0+2ell0, d=m0+ell0, h0=10m0+ell0=19d-9hC.

The determinant of (d,hC) is one. On every distinguished outer orbit,
hC has order N=1 and acts trivially; d must be a full L-cycle by
transitivity of that torus orbit. Its length is at most
sum L_i=6+k<=12. Hence h0=d^19 is also a full L-cycle, and q_i=1.
Lemma 3.1 forces r_i=0 for every companion. The full sheet count now
gives 12=sum D_i=sum L_i=6+k, so k=6. Equation (2.1) forces t=1,v=0.
The unique companion is ordinary of degree twelve, excluded by Lemma
3.3. Neither v=0 nor an exceptional cone was assumed before this count.

The sign of B_cap has not changed the outer slope. More generally the
actual basis d=((a+1)/2)m0+ell0 gives

    h0=j d-((j-1)/2)hC,  hC=a m0+2ell0,

which directly specializes to the word above.

## 6. Full source-class composition

If D has no finite multibranch point, frozen input 6 excludes it.
Otherwise input 3 supplies the actual source and its isolated finite
cusp (2,2e-1), and input 4 supplies its literal cap, range 1<=j<=19,
and the exclusions e<=4. For each newly treated j=11,15,17,19,
input 5 applies to that SAME normalization in the SAME literal
q_curve-root parameter, since j>=5. It gives 2e-1<=11, hence e<=6.
Section 5 excludes e=5,6. This proves Theorem R410.

All possible odd j in {1,3,...,19} are now accounted for as follows:

- j=1: `r6-generic-410-cap-low/composition/`, reviewed full source sector;
- j=3: `research/connector-20260923/r6-c25-a17-e5/extension.md` and Luna review;
- j=5: `r6-j5-cap-companion-low/composition/`, reviewed full sector;
- j=7: `r6-j7-cap-low/`, reviewed full sector;
- j=9: `r6-j9-cap-low/`, independently reviewed in the incoming refresh;
- j=13: `r6-j13-zero-b-low/`, reviewed zero-B fibre-filling argument;
- j=11,15,17,19: this NEW AUTHOR-PROOF, awaiting independent review.

Unprefixed directories in this list are under
`research/autonomous-20260923/`. The union becomes a reviewed full
(4,10), I=1 closure only after a fresh reviewer accepts this packet and
its composition. It must not currently be marked IPWS on this author's say-so.

## 7. Broader exact corollary and limits

At any separately admitted (4,2p), I=1 two-pair source with prime p>=5,
CAP-SI has a=4p-j and B_cap=2p+3-j. Thus the same SG theorem excludes
the literal levels j=2p+1 and 2p+5 at EVERY normal index, without a
curve-specific cusp bound. This is a conditional source adapter using
the same smooth one-prime mu=2e entrance; it is not a classification of
all (4,2p) infinity levels. For p=7 it addresses j=15 and19 only.

B_cap=0 is not treated by SG. Larger gcd, composite companion p,
multiple missing primes, I>=2, general R6/R7, arbitrary row-8c admission,
and unrestricted JC2 remain open. The dimension-two inputs are the
actual S^3 source boundary and, for the full R410 composition, the
birational plane-curve cusp/approximate-root theorems. The higher-dimensional
control in `docs/control-normalization.md` has no such source S^3 or
this plane-curve/cap contract. No dimension-free argument is claimed.

## 8. Computation and review handoff

An exact local Python/Fraction check reconstructed (2.3) from orbifold
characteristics for primes 5..101 and q<=100,r<=150: 362400 trials,
339 admitted records, all satisfying Lemmas 3.1--3.2. A separate literal
torus-translation enumeration imposed the real signed splice word,
companion Euler characteristics, all sheet sums, and the ordinary-cover
test in each of the ten j/e checkpoints in Section 5; every checkpoint
had zero surviving records. Positive Euler records, the p=3 control and
a nonintegral p=5 control were retained. These are diagnostics only.
The all-index statements are proved above, not inferred from the grid.
The executable and exact output will be published as a companion packet.

Fresh independent review should reconstruct the signed regular-cap case
in (4.1), the primality restriction in (2.3), every retained-leaf degree,
the strict-ratio arithmetic, the j=19 literal slope, and the exact
C410/entrance/node-free composition. No independent review is claimed by
the author. No pre-existing proof or coordinator file was overwritten.

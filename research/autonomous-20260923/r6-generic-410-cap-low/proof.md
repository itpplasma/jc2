# Generic (4,10), I=1: marked-cap exclusion at e=5,...,9

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Owner: independent Astra Low generic-(4,10) cap worker.

## Claim and exact carrier

No actual plane Keller source with complete irreducible A1-normalized
nonproper curve of degree frame (4,10), intrinsic finite excess I=1,
a finite multibranch point, and first odd literal infinity exponent j=1
has normal index e in {5,6,7,8,9}. Its literal marked end is
C_(2,19)(T(2,5)). This packet proves this finite index interval without
using a cusp ceiling. Composition with a separately reviewed ceiling
and the earlier e<=4 and node-free theorems is left to the coordinator.

The original carrier is R=C[P,Q] inside S=C[x,y], its actual finite
normalizer Y, and X=Spec S inside Y. The reviewed I=1 source entrance
gives mu=2e, smooth Y and one missing M=A1 with residue degree one.
The cap and every retained filling lie in the original source S3.
No source is inferred from an abstract monodromy record.

Unchanged dependencies, with their existing scoped reviews:

* `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`,
  section 3: degree-independent I=1 source entrance, actual (4,10)
  CAP-SI application, and all-level e<=4 exclusion. Lemma W itself is
  not an input.
* `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md` and
  `review-opus/review.md`: the literal marked cable at first odd j.
* `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`
  and `review-luna-20260922/review.md`: signed Bridge B peripheral data.
* `research/connector-20260923/r6-c25-a17-e5/proof.md`, sections 1--3,
  with `review-luna/review.md`: full source star and integral homology.
* That directory's `extension.md`, sections 1--2, with
  `review-luna/extension-review.md`: companion Euler equation, degree
  bound and ordinary-cover root obstruction. The companion remains
  T(2,5); its changed outer slope is recomputed below.

New information beyond the closest surviving arithmetic control is
the fibre-shift character of the entire degree-15 companion action.
It prevents the last e=9 record from being a local cover, before any
simultaneous-filling analysis. The consumer is generic R6(b), j=1.
The first checkpoint is h0=d below; the j=3 factor-three formula must
not be reused at this end.

## 1. Source star and changed peripheral lattice

Here a=20-j=19 and

    c_inf=2(2-1)(5-1)+(19-1)=26, B=2*19-26=12.

Put G=gcd(e,12), N=e/G, A=12/G. The distinguished cable C_* has
fibre degree N and lifted fibre h_*=A*m_M-N*lambda. If k counts its
retained boundaries, D_*=N(G+k), 0<=k<=G. After retained fillings its
base genus b, outer boundary count t and order-two cone count v satisfy

    4b+2(t-1)+v=G-k.                                  (1)

The missing filling adds a cone of order A if A>1. Since the filled
piece embeds in S3, integral homology gives b=0, v<=1, and v=0 if A
is even and greater than one. These are exactly the reviewed homology
arguments; none depends on a=17 rather than 19.

Cut at every lifted companion torus. Every non-distinguished cable
component becomes a solid torus leaf after its retained fillings.
The incidence graph in S3 is a tree, so each companion has one edge
to C_*. Fill all its retained leaves and call it Q_i. Write L_i for
its degree at that edge, n_i for its fibre degree, q_i=L_i/n_i, and
r_i for its retained leaf count. The companion equations are

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e,
    7r_i=3q_i+E_i, E_i in {10,5,2,-3}.                 (2)

Indeed Q_i embeds with one boundary in S3, so its base is genus zero
with at most one cone of each order 2 and 5. Its Euler characteristic
is 1-a2/2-4a5/5=-3(q_i+r_i)/10+r_i. Retained fillings are regular,
since h0=10m0+ell0 and each retained meridian m0 is trivial.
When r_i=0 an ordinary one-boundary degree-D_i companion cover
requires gcd(D_i,10)=1, by the reviewed full-cycle square/fifth-root
argument. More generally even n_i requires q_i+r_i even.

On the target splice torus,

    hC=19m0+2ell0, d=10m0+ell0=h0, m0=2d-hC.

The determinant of (d,hC) is one. Each actual outer covering lattice
has Hermite form <(ell,beta),(0,N)> in this basis, with 0<=beta<N.
The order of d is ell*N/gcd(N,beta), giving

    L=N*ell, n=ell*N/gcd(N,beta), q=gcd(N,beta).        (3)

This follows directly by asking for the least positive multiple of
(1,0) in the lattice. In particular q divides N.

## 2. e=5,6,7,8

At e=5 or 7, G=1 and A=12. Thus v=0 and (1) gives k=1,t=1.
All sheets lie in C_*, so its sole companion is an ordinary
one-boundary cover of even degree 2e, impossible.

At e=6, G=6,N=1,A=2, hence (3) gives q_i=1 for every companion.
Equation (2) then forces r_i=0. At e=8, G=4,N=2,A=3, so q_i is
1 or 2. The q_i=2 equation 7r_i=6+E_i has no nonnegative integral
solution for any allowed E_i. Again every q_i=1 and r_i=0.
In either case sum D_i=sum L_i, so 2e=N(G+k), forcing k=G.
Equation (1) now forces t=1,v=0. The sole companion again has even
ordinary degree 2e, a contradiction.

## 3. The unique arithmetic e=9 candidate

Here G=3,N=3,A=4. Thus v=0 and (1) permits only (k,t)=(1,2)
or (3,1). The second has all sheets in C_* and is excluded by the
ordinary even-degree obstruction. For (k,t)=(1,2),

    sum L_i=12, sum D_i=18.

Equation (3) gives q=1 or 3. For q=1, (2) gives r=0 and D=L=n.
Since L is a positive multiple of 3, L<12, and gcd(D,10)=1, the
possibilities are (L,D,n,q,r)=(3,3,3,1,0),(9,9,9,1,0).
For q=3, (2) gives r=2 and D=5n,L=3n. There are five n-cycles of
h0, so the square-root condition forces n odd; D<=18 leaves n=1,3.
Thus (L,D,n,q,r)=(3,5,1,3,2),(9,15,3,3,2).

The only pair with totals (12,18) is

    (9,15,3,3,2) and (3,3,3,1,0).                   (4)

These are necessary arithmetic records, not covers. The first is
impossible, as the following independent monodromy argument shows.

## 4. Fibre-shift character kills the degree-15 record

Suppose the raw connected degree-15 T(2,5) cover in (4) existed.
Use the positive torus-knot presentation

    <x,y | x^2=y^5=h>, m0=x*y^(-2), h=h0.

The meridian convention has abelianization 5-2*2=1 and h has
abelianization 10, consistent with h0=10m0+ell0. This is the same
convention as the independent local companion oracle in the parent
e=5 proof. Inverting the meridian would not affect the contradiction.

The central permutation h has five cycles of length three. Its
centralizer is C3 wr S5. Label each cycle by a coordinate in Z/3
so that h adds one. Any commuting permutation maps a fibre cycle
to another and adds some a_j in Z/3. Define tau to be sum_j a_j.
Composition adds these sums, so tau is a homomorphism to Z/3,
independent of choices of starting points. In particular

    tau(h)=5=2, 2tau(x)=2, 5tau(y)=2,
    tau(x)=tau(y)=1, tau(m0)=1-2=2.                 (5)

On the two retained boundary orbits, m0 is the identity: retained
meridian cycles have length one, and each such boundary has three
sheets solely from longitude/fibre motion. Thus these two fibre
cycles contribute zero to tau(m0).

The outer boundary has nine sheets and three h-fibre cycles. Its
q=3 peripheral quotient is transitive under m0, since h0 and m0
generate the peripheral lattice. Hence m0 permutes these three
fibre cycles cyclically. On these nine sheets, h0 and hC both have
order three (their actual fibre degrees are n=N=3); they commute,
and m0=2h0-hC, so m0^3=1. For a cyclic permutation of three fibre
cycles, its cube translates each by the sum of its three shifts.
That sum is therefore zero. The outer contribution to tau(m0) is
zero as well. Thus tau(m0)=0, contradicting (5).

This proves nonexistence of the raw companion itself. No conjecture
about simultaneous fillings, solid-torus uniqueness, or realizability
of arithmetic records is needed. All e=5,...,9 are excluded.

## 5. Independent oracle and exact boundaries

`check_monodromy.py` enumerates actual permutations in degree 15,
independently of the scalar tau argument. The degree-15 record has
no order-five cone, so y is a full 15-cycle and can be conjugated to
the standard one; h=y^5. The single order-two cone makes x induce
an involution of cycle type (2,2,1) on the five h-orbits. Every square
root x of h with that quotient is enumerated. There are 135. None
has the required meridian cycle type (3,3,3,1,1,1,1,1,1). As a
positive control, five have type (9,1,1,1,1,1,1): the retained sheets
alone are possible, but hC then has order nine at the outer boundary,
violating the actual N=3 cable marking. The script verifies the
group relation, transitivity, and this changed marking directly.
It also verifies (3) by literal translations in finite torus quotients.
These finite checks corroborate, rather than replace, the symbolic proof.

The input uses the actual S3 boundary of a complex plane source.
The three-dimensional hostile control in docs/control-normalization.md
has a five-dimensional boundary and supplies none of these embedded
3-manifold homology constraints. No dimension-free conclusion is made.
No e>=10 cap theorem, other infinity level, I>=2, reducible support,
or unrestricted JC2 theorem is asserted. The surviving conditional
consumer is: once a reviewed actual-source bound gives e<=9, combine
this result with the existing e<=4 and node-free exclusions.

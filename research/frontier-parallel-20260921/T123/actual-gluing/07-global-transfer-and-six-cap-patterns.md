# Global transfer couples the actual cap slopes: six possible Seifert patterns

21 September 2026. Independent T123 author work; fresh independent review
pending. Initial main c197f231a19bc6fd164c80aa492cc6a3024b991a; refreshed
487a6145d2f83cac04a7e4c7b38f574ca194646b. The five actual-gluing proof
packets were unchanged. No geometry-sector theorem is re-proved here.

## Contract and status

The preceding packets derive individual missing-cap slopes. Here their
SIMULTANEOUS filling is constrained by a transfer identity. The result is a
complete six-case necessary list for the stated whole-Seifert, coprime,
actual-cap category, and bounds on both cap count and finite-tail lengths.
It is not a finite list of all JC2 cases, a degree bound, or a proof that all
six cases fail. The source producers in packets 02,04,05 remain author
premises; this file does not independently certify them.

Supply precisely the actual data of those packets:

* The COMPLETE irreducible target divisor has coprime normalization degrees
  2<=p<q. Put L=p+q. Its actual infinity exterior is the positive (p,q)
  torus-knot exterior E, oriented as in packet 05.
* The connected exterior cover M->E has degree mu and fibre degree N=1,
  supplied by the retained-deck/source-Euler argument. Its regular fibre h
  maps to the positive target regular fibre. A positive target meridian m
  satisfies [h]=p*q*[m] in H_1(E;Z).
* There are d retained boundary cycles, each of length one, and c>=1
  missing boundary cycles of lengths e_j>=1. Thus b=d+c and
  sum e_j=mu-d. All these are ACTUAL boundary tori, not selected passports.
* Every actual complementary piece is the solid cap established under
  packet 02's minimal-source/relative-collar premises. Retained caps have
  meridian m_j. Missing caps have primitive slope

      lambda_j=a_j*m_j-alpha_j*h,
      a_j>0, alpha_j>=1, gcd(a_j,alpha_j)=1,
      e_j*a_j=alpha_j*L-1.                              (C)

  Here m_j is the primitive lift of m^(e_j). Both its target meridian
  marking and the source cap identification are necessary inputs.

Assume the ACTUAL completed boundary Z is S^3. Let A_1,...,A_t>=2 be the
existing cone orders of M. Let u be the number of missing caps with a_j>1,
and v the number with a_j=1. Thus c=u+v. Products over empty sets are one.

## 1. Fixing the sign by the actual target marking

For the positive weighted orbit (P,Q)=(A exp(ip theta),B exp(iq theta)),
a nearby parallel weighted orbit links it p*q times. One direct check uses
the two complex curves P^q-c Q^p=0 with different nonzero c: their local
intersection at zero has length p*q. The complex orientations give positive
linking. The actual tube isotopy in packet 05 transports this convention.
Consequently [h]=p*q*[m], with m the positive complex normal meridian.
Using the opposite base-boundary convention without changing cap slopes
would reverse a term below and is not an admissible calculation.

## 2. The transfer identity on the covered exterior

Let tr:H_1(E;Q)->H_1(M;Q) be the homological transfer. Subdivide any loop
until its lifts are individual arcs, add all lifted arcs, and close them
cycle by cycle; this defines the usual chain map, so it respects homology.
The target meridian decomposes into the boundary cycles of its sheet action:

      tr([m])=sum over all b boundary components [m_j].

Because N=1, its regular fibre has mu lifts, all homologous to h. Hence

      tr([h])=mu*[h].

Transferring the target relation gives the EXACT rational relation

      sum_j [m_j] = mu/(p*q) * [h].                     (T)

No cap slope or Euler characteristic of the source was used in this
homology calculation. The source Euler input was used earlier to give N=1.
In particular, no global integer Seifert obstruction is discarded: (T)
determines its rational value in the specified meridian framing.

## 3. The simultaneous filling determinant

S^3 forces the base genus of M to be zero. Every cap is non-fibre by (C),
so the filled manifold is Seifert over S^2 with the t existing cones and
u new cones. A triangle-orbifold quotient excludes t+u>=3. Thus

      t+u<=2.                                           (S)

In an orientable Seifert presentation the abelian relations for cone
loops are A_i*q_i+B_i*h=0, and the one base relation has coefficient one
on each boundary section. Each m_j is such a primitive section in M,
since its image has one turn along that boundary circle of the base cover.
It may differ from a chosen section by an integral fibre multiple; (T)
keeps all those multiples.

Add the retained relations m_j=0 and the missing relations (C). Eliminating
cone and cap variables over Q leaves the coefficient

      E_fill = mu/(p*q)-sum_missing alpha_j/a_j.          (F)

The unreduced INTEGRAL presentation determinant therefore has absolute value

      |H_1(Z;Z)|=Qcap*|E_fill|,
      Qcap=(product_i A_i)*(product_missing a_j),         (D)

when this coefficient is nonzero. This is the Schur-complement determinant
of that integral presentation, not an inference from rational homology
alone. If E_fill=0, a rational h-class survives and Z is not S^3.
For the sphere one must consequently have Qcap*E_fill=+1 or -1.
At genus zero with at most two genuine cones this homology condition is
also sufficient for the abstract Seifert filling to be S^3: the closed
manifold is a genus-one union of two solid tori, and its determinant has
absolute value one. That sufficiency does NOT construct a Keller source.

## 4. Eliminate mu and every tail numerator

The base-orbifold covering identity is

      2-b-t+sum_i 1/A_i = mu*(1/p+1/q-1).

It follows by a cell decomposition including the cone points, or by
ordinary Riemann-Hurwitz with their stabilizer orders. Using b=d+c and
sum e_j=mu-d, rearrange it to

      mu*L/(p*q)=sum e_j-c+2-t+sum_i 1/A_i.              (R)

From (C), L*alpha_j/a_j=e_j+1/a_j. Substitute into (F) and use (R):

      L*E_fill = 2-t+sum_i 1/A_i-c-sum_missing 1/a_j
               = 2-t-u-2v+sum_i 1/A_i
                               -sum_nonregular 1/a_j.  (G)

Therefore all actual sphere candidates satisfy the degree-free equation

      |Qcap*(2-t-u-2v+sum_i 1/A_i
                         -sum_nonregular 1/a_j)|=L.     (U)

This is a joint covering/canonical/actual-filling constraint. It no longer
contains mu, the ramification indices e_j, or the unbounded alpha_j.

## 5. The complete six-case list

Write A,B for existing cone orders and a,b for new ones. An existing order
always divides p or q, in particular it is strictly less than L. The six
possibilities below are exhaustive under (S) and c=u+v>=1.

| existing t | new u | exact remaining equation |
| --- | --- | --- |
| 0 | 0 | L=2v-2; v>=1 |
| 1 | 0 | L=(2v-1)A-1; v>=1 |
| 2 | 0 | L=2vAB-A-B; v>=1 |
| 0 | 1 | v=0: a=L+1; v>=1: L=(2v-1)a+1 |
| 1 | 1 | v=0: a=A+L; v>=1: L=(2vA-1)a+A |
| 0 | 2 | L=2vab+a+b; v>=0 |

For example the alternative A-a=L in the fifth row with v=0 is impossible
because A<L and a>0. The signs in the other rows follow directly from
A,B,a,b>=2 and v's stated range. If there are two total genuine cone
orders, they must be coprime; this follows either from (D) or the capped-base
quotient. Keep their actual Seifert residues as well as this order condition.

Immediate uniform conclusions are

      c <= floor((L+2)/2),
      a_j <= L+max(p,q) < 2L.                           (B)

For the first row the bound on c is equality and requires L even. For
one existing cone use L+1=(2v-1)A. For two use the third row and A,B>=2.
For the last three rows use a,b>=2; their bounds on v are respectively
(L+1)/4, L/8, and (L-4)/8 when v>0. The v=0 rows give c<=2.
These inequalities also give the asserted bound on a_j; the only large
positive-difference row is a=A+L.

Thus there is a FINITE list of these cap-order/count patterns for fixed
p,q. This does not bound all ramification, tail weights, or mu.

## 6. Tail length is bounded by the actual new cone order

For a nonempty minimal finite tail with weights -b_1,...,-b_s, all b_i>=2,
let alpha/beta=[b_1,...,b_s]^-, so 0<beta<alpha. The previous adjunction
identity gives alpha|(beta*e+1). In combination with (C),

      beta=a (mod alpha).

Indeed e*a=-1 modulo alpha, so gcd(e,alpha)=1. As beta is the positive
remainder, beta<=a. The continuant for b_2,...,b_s is at least s: for a
string of s-1 entries all >=2 its determinant is at least s, by induction
on the recurrence (or monotonicity in each diagonal entry). Consequently

      s<=beta<=a <2(p+q).                                (LENGTH)

This extends the earlier regular-cap conclusion s<=1 to EVERY missing
cap. Tail weights remain unbounded; length is not determinant. Empty tails
have alpha=1,beta=0 and satisfy the same length bound separately.

## 7. What is still not proved

All six rows must still pass genuine target-cone cycle counts, actual
retained labels, the finite-singularity source Euler formula and T1. Neither
(U) nor (B) forces mu=1. To emphasize the boundary, the companion control
will give an actual finite exterior cover satisfying (C), (D) and the
sphere test; its extension to a complete polynomial Keller source is NOT
asserted. Finite source germs and their global gluing are not specified
by these cap patterns.

Special m'>1 infinity and reducible nongraph links need a multi-piece
version: the single central fibre, N=1, unit longitudinal winding, and
(T)'s one relation are not available for arbitrary Seifert subpieces.
No unproved member/classification statement from another lane is consumed.

## Source checks and coordinator handoff

Borisov's primary `ampleramification.pdf` was re-read in this session,
including the main theorem on printed p.3 and Definition 2.4/Propositions
2.10--2.11 on printed p.8 (both pages visually checked). Its finite-arm
shape is classical; the relative cap and corner applicability remain
exactly the author obligations of packets 02 and 05. The transfer and
integer-presentation calculation above are derived, not an unlocated import.
Novelty remains unresolved.

PLAN's T123 actual-gluing task and the universal OPEN parent are unchanged.
Proposed new author evidence: T123_GLOBAL_TRANSFER_SIX_CAP_PATTERNS, depending
on actual-gluing/02--05 and the retained-deck N=1 interface. Do not promote
its effective source applicability or the universal parent without fresh
review. Code execution and remote-byte verification will be reported in a
separate receipt; no such run is claimed by this mathematical packet.

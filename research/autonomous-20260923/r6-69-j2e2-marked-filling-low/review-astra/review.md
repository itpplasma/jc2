# Independent review: (6,9), I=1, j=2,e=2 marked filling

24 September 2026. Fresh reviewer, not the author. Proof-audit skill applied.

VERDICT: PASS
STATUS: INDEPENDENT-PASS-WITH-SCOPE
FIRST BAD BRIDGE: none within the claimed scope.

REVIEWED SCOPE: the complete irreducible actual plane Keller source admitted
by the reviewed (6,9), I=1 shared-edge theorem, with j=2 and e=2. Its
prescribed simultaneous filling has H1(-;F2)=F2 and cannot be the original
source S3. This excludes precisely that cell. The all-twist conclusion means
all Seifert residues, Euler twists and boundary section choices consistent
with the supplied marked cover; it does not allow changing the cap or the
companion's actual meridian.

## Frozen evidence and dependency scope

Base `0ca981ca5228eb4310b478a2107fa0f99d3c490f`, candidate patch SHA256
`d8c2a1bde018b88572b61c5ec002e1977d42f781b050df9bb6092b33cca71eb4`.
All candidate and dependency hashes and the patch digest matched the frozen
manifest. Read: frontier, live PLAN, atlas/registry entries, scoped context
tree, mathematical contract, the shared-edge and j2e3 proofs and reviews,
and Bridge B with its marked-cap review. The three-dimensional normalization
control lacks the actual source S3 premise used here. Checkout state was
inspected and origin fetched; no index or authoritative status was edited.

The unchanged shared-edge actual-source adapter is an imported reviewed
premise. Bridge B alone is conditional; its required source/cap conditions
are supplied by that adapter. This review does not purport to independently
reprove the entire historical source geometry. The imported j2e3 companion
calculation concerns a marked degree-three trefoil cover and its singleton
restoration; it does not require that the unrelated missing prime have e=3.
Using that calculation at e=2 is therefore legitimate.

## Reconstruction of the necessary star and markings

At e=2,j=2, the shared-edge data are G=2,N=1,A=6,mu=4. Divisibility
3|A excludes every inherited order-three cone on the distinguished cable
piece. The edge condition gives q|2. For q=1 the companion Euler equation
forces r=0, and n|16 together with gcd(n,6)=1 forces n=1. For q=2 the
only Euler choice is r=1 with an inherited order-two cone; D=3n<=4 then
forces n=1. Thus a0+3b0=4 and a0+2b0=2+k imply b0=2-k and a0=3k-2.
Only k=1,2 survive nonnegativity. At k=2, t=4 violates 3(t-1)=4-k.
At k=1 the unique star has t=2: one genuine degree-one trefoil exterior,
and one degree-three companion with its singleton restored. No free
solid-torus choice has been substituted for the degree-one exterior.

In the positive trefoil frame m0=xy^-1, h0=x^2 and ell0=h0 m0^-6.
The abelianizations [x]=3[m0],[y]=2[m0] fix the positive sign. For
x=(01),y=(012) in right-action order, the retained singleton is 0 and the
remaining orbit is {1,2}. With tree edges x_0,y_1, the lifted relators
reduce to a d^-1 c^-1, a c^-1 d^-1, b^2 c^-1 d^-1, while the singleton
meridian gives c^-1. Thus c=1 and a=d=b^2. The double meridian lift is
U=a d^-1 b=b; the central fibre is b^2; V=lift(ell0)=b^2 U^-3=b^-1.
The restored disk/one-cone Seifert space is a solid torus, so the primitive
kernel U+V is its meridian. It has distance five from 8U+3V, the actual
primitive lifted cable fibre in the same index-two lattice.

The distinguished degree is three and its restored base is a pair of pants
with no inherited cones. Bridge B gives h*=6m_M-lambda, whose target image
is 12m1+ell1+36m1=48m1+ell1. The actual cap lambda therefore adds order
six. Filling the other boundary with the actual degree-three companion
adds order five. The remaining piece W has disk base and cone orders 6,5;
it meets the degree-one trefoil exterior E0 along the actual common torus.
Every retained restoration is accounted for in this one source.

## The universal mod-two step

For any admissible Seifert residues, beta6 is odd. The order-six relation
therefore kills h over F2; the order-five relation then kills q5. The
boundary product relation leaves d=q6, with no further relation on q6.
Hence H1(W;F2)=F2, its fibre maps to zero, and every complementary section
maps to its nonzero generator. This remains true for all integer Euler
twists, either section orientation and all changes d -> d+kh.

On the degree-one boundary, h=16m0+3ell0 and d0=5m0+ell0 form an integral
basis of determinant one. Thus d0 is such a complementary section. In E0,
ell0 is zero in H1 and m0 generates, so h maps to zero modulo two and d0
maps to the nonzero generator. The Mayer–Vietoris boundary map has images
(0,0) and (1,1), hence rank one. The next H0 map is injective since both
pieces and their intersection are connected. Its cokernel is exactly F2.
This is a proof for every admissible twist, not a finite twist search.

## Computation and hostile controls

The target normalization in the previous packet gives d=5m0+ell0 and
h=16m0+3ell0, hence m0=h d^-3, ell0=d^16 h^-5 and h0=h d^-2.
Together with c^3h=1 and m1=(cd)^-1 these give precisely the author's six
relators. The actual cap is m1^12 h^-1 because ell1=h m1^-48 and
lambda=-ell1-36m1. On the index-two peripheral lattice it is primitive.
Changing its exponent to ten remains a primitive slope but changes the
source cap; exponent eleven does not lift closed on the double orbit.

The two choices of c are the two three-cycles on the ordinary sheet and
the two-sheet companion edge. They exhaust the normalized attachments:
no inherited cone permits a fixed c sheet in the distinguished degree-three
orbit, and the other singleton is the retained cable leaf. Both actions
are connected and have meridian profile (2,1,1).

The author oracle was replayed from a copy here, preserving all frozen
files. It gives Z/38 for both actual fillings, Z/45 for both counterfeit
exponent-ten fillings, rejects exponent eleven, and returns trivial H1 for
the degree-one positive meridian calibration. The integral result is
corroboration, not needed for exclusion.

The reviewer script `independent.py` separately constructs F2 edge cochains
on the uncontracted covering graph. It computes cocycle dimension from all
lifted relations and filling loops and subtracts the rank of the vertex
coboundary map, without the author's spanning-tree contraction or integral
Smith form. Both actual attachments have H1 dimension one and both
counterfeit caps have dimension zero. It also counts all characters of the
glued Seifert/trefoil presentation for all 16 residue, Euler, section-twist
and sign parity cases, obtaining exactly two characters each time. These
are exact finite calibrations of the hand universal argument.

The closest hostile companion control is preserved: that companion exists.
Its counterfeit slope 3U+V has cable distance one but maps to b^2 and cannot
bound a disk in Q. The exponent-ten cap shows concretely that an unmarked
cap argument would be unsound; the actual signed cap is essential.

REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: the marked component covers and two global
cover attachments exist, but their prescribed simultaneous fillings are not
S3. They do not provide algebraic Keller sources.
UNNECESSARY DEPENDENCIES: the exact integral Z/38 value and the previous
j2e3 exclusion are unnecessary; only its separately reconstructed marked
companion calculation is used.
NON-CLAIMS: no exclusion of other j,e, no full (6,9) closure, no new general
source/cap admission, no Keller counterexample and no resolution of JC2.
REOPENING CONDITION: changed source adapter, cap, preferred-longitude sign,
companion boundary map or decisive frozen proof bytes.

# Deep special infinity: no collapsed affine fibre, but local generation still excludes the source

21 September 2026. DISCOVER / AUTHOR-PROOF. Fresh independent review needed.
Scratch only; no repository, PLAN or Git operation. Consumer: the open
special-infinity/nonprimitive head and the reviewed C267 local-action test.

## 1. Exact result and falsified implication

For every a in C*, consider the actual polynomial curve C_a with normalization

    p_a(t)=t^4+a t,
    q_a(t)=t^6+(3/2)a t^3.                               (1)

The map is finite and birational. Its degree type is (4,6), with
(m',r,s)=(2,2,3), and it lies at the DEEPEST positive-coefficient level of
torsion/35's literal infinity-series definition. Nevertheless, for NO affine
target coordinate L=alpha x+beta y+gamma does any finite L-fibre on C_a
consist of a single image point. Thus

    deepest special infinity + finite birational normalization
        => a collapsed fibre after an affine target change

is FALSE as a target-geometric statement. This is not a counterexample to
a statement already assuming a Keller source: no such source is realized.

In fact these C_a are excluded as COMPLETE irreducible nonproper divisors
of a Keller map of degree mu>1 by a different, actual source-visible fact:

    the local complement at their ordinary triple point surjects onto
    the whole affine complement group.                    (2)

The proof of (2) uses a genuinely based smooth-tangency corridor that absorbs
the one remaining vertical puncture into the local image. Section 5 states
this as an all-projection-degree local-generation criterion. It is not a
universal member-surjection, a fixed-b argument, or an infinity deformation.

All nonzero a are affinely equivalent; this is deliberately one exact
mechanism control, not a census or a claim of new moduli. The universal
special-infinity source theorem remains open beyond the stated criterion.

## 2. Deepest level, finite normalization and exact finite singularities

At infinity take z=p_a(t)^(1/4), with leading term t. The formal binomial
identity gives

    p_a(t)^(3/2)=t^6+(3/2)a t^3+(3/8)a^2
                            -(1/16)a^3 t^-3+O(t^-6),
    q_a=z^6-(3/8)a^2+(1/16)a^3 z^-3+O(z^-6).             (3)

The forbidden positive exponents at type (4,6), m'=2, are 5,3,1. All their
coefficients vanish. Thus (1) is at the deepest of the three positive
levels. Its first later non-even exponent is -3, with nonzero coefficient;
no nonbirationality is being inferred from vanishing of the positive ones.
Only this exact series definition is consumed from the AUTHOR torsion/35;
none of its joint-linearity or member-group claims is imported.

Put u=t^3. Direct polynomial identities are

    p_a=t(u+a),  q_a=u^2+(3/2)a u,
    p_a^3=q_a^2+(3/4)a^2 q_a-(1/8)a^3 u,
    u=(8q_a^2+6a^2q_a-8p_a^3)/a^3.                      (4)

For u!=-a the further identity t=p_a/(u+a) is a rational inverse. Hence
C(p_a,q_a)=C(t). Monicity of p_a makes t integral over C[p_a], so the map
to its image is finite; (1) is the actual birational normalization.

If two parameters have the same image, (4) makes their u-values equal.
For u!=-a the parameters coincide. For u=-a all three distinct roots map to

    y_*=(0,-a^2/2).                                      (5)

There are no other multiple-image points. Furthermore

    p_a'=4t^3+a,  q_a'=(3/2)t^2(4t^3+3a)

have no common zero when a!=0. The normalization is immersive everywhere.
At the three parameters above (5), p_a'=-3a and q_a'=-(3/2)a t^2, so the
three tangent slopes are t^2/2 and are distinct. Thus (5) is an ordinary
triple point, and every other finite image point is smooth. This conclusion
uses the exact inverse and immersion, not a genus-budget guess.

For reference, a monic degree-four equation in the vertical variable is

    V=8y^2+6a^2y-8x^3,
    H_a(x,y)=(2V^2+3a^4 V-2a^6 y)/128=0.                (6)

It vanishes on (1). Birationality gives [C(t):C(p_a)]=4, so q_a has minimal
degree four over C(p_a); hence (6) is the reduced irreducible image equation.
Its leading y-coefficient is 1. No power of a reduced image equation is
mistaken for the normalization degree.

## 3. No affine-coordinate projection fibre collapses

The affine flex Wronskian is exactly

    W=p_a' q_a''-q_a' p_a''
      =3t(16t^6+4a t^3+3a^2).                            (7)

All its zeros are simple: the two roots of 16u^2+4a u+3a^2 are nonzero
and distinct (discriminant -176a^2), and u=t^3 is unramified there; t=0
is also a simple zero of W. On the triple branches u=-a, (7) is
45a^2 t, nonzero.

For an immersed parametrized branch, a tangent line has order at least
three exactly when W=0. At such a point its third derivative is a nonzero
scalar multiple of W'=p_a' q_a'''-q_a' p_a'''; hence a simple W-zero has
contact exactly three. Therefore every smooth-point line contact is at
most three. At (5) none of the three branches is flexed and their tangents
are distinct, so a line has total intersection multiplicity at most
2+1+1=4 there.

Now let alpha,beta be not both zero, and set L(t)=alpha p_a(t)+beta q_a(t).
If beta!=0, its degree is six. Every finite root of L-c is a normalization
preimage of the corresponding image point, counted with its line-contact
multiplicity. At a smooth image point this total is <=3; at (5) it is <=4.
Neither can account for all six roots. Thus no L-fibre is one image point.

If beta=0, the degree is four. The derivative p_a'=4t^3+a has simple roots,
so a smooth vertical contact has multiplicity at most two. At (5) all three
vertical contacts have multiplicity one, because p_a'=-3a. Their total is
three, not four. Again a fibre cannot collapse to one image point.

An invertible affine target change selects precisely such a first coordinate
and an independent second coordinate. Its fibre image is a singleton iff
the corresponding affine line meets C_a in one point. All directions and
all finite values have been handled, not merely the original p_a projection.
No assertion about arbitrary NONLINEAR polynomial target automorphisms is
made by this affine countercontrol.

## 4. A real corridor, not an unmarked braid fingerprint

Choose c with c^3=a, replace t by c z, and scale the target by
(x,y)->(x/c^4,y/c^6). These are invertible parameter and affine target
changes, reducing every a!=0 to a=1. Thus it suffices to construct (2) there.

Let b=4^(-1/3)>0 and x_c=-(3/4)b. The only real critical point of
p(t)=t^4+t is t=-b, a nondegenerate minimum with value x_c. For each
x in (x_c,0), p(t)=x has exactly two real roots

    t_-(x) in (-1,-b),   t_+(x) in (-b,0),

and two nonreal conjugate roots. Their real q-values y_-(x),y_+(x) satisfy
y_-<y_+: equality would be a second multiple-image point, forbidden by (4).
As x tends to 0 from below they tend respectively to -1/2 and 0. The other
two q-values are NONREAL: if a nonreal root had real q, its conjugate would
give the same image, again contradicting (4) because x!=0.

Consequently the real interval I_x=[y_-(x),y_+(x)] in the vertical y-line
joins just these two punctures and misses the other two for the entire
open corridor (x_c,0). At x_c its endpoints coalesce. There q'(-b)=3b^2
is nonzero and p''(-b)=12b^2 is nonzero, so this is a simple smooth vertical
tangency. Its genuine vanishing arc transported along the real corridor
is I_x; it has not crossed any other puncture or acquired a guessed whisker.

Take a sufficiently small fixed x_0<0. In its vertical line a disk D
inside a small local ball about y_*=(0,-1/2) contains exactly the three
punctures approaching the triple point. The fourth puncture y_+(x_0)
approaches 0 and lies outside D. Choose a thin disk E about I_(x_0), so
E contains its two real endpoint punctures and misses the nonreal pair.
Choose the thickness so D intersect E is a disk containing ONLY y_-(x_0).
There is a common basepoint in (D intersect E) minus the curve. D union E
is a disk containing all four punctures.

As the interval moves to the simple tangency, take the based meridians in
E compatible with this interval. The local simple-tangency relation in the
ACTUAL complement identifies these two positive meridians. One is already
a meridian in D. Section 5 makes the resulting generation assertion precise;
no additional critical fibres or their full braid factorization are needed.

## 5. One remaining puncture: a uniform local-generation lemma

Let an irreducible reduced affine curve be finite under x-projection, with
monic equation of degree n>=2 in y. Choose a regular vertical fibre. Suppose
there are disks D,E in that fibre with the following ACTUAL marked geometry:

* D is inside one fixed local ball at a point y_0 of the curve and contains
  n-1 of the fibre punctures, with their chosen local connectors.
* E contains the remaining puncture and one puncture of D; D intersect E
  is a disk containing just that common puncture. D union E is a disk.
* E is a regular neighbourhood of a genuine transported simple-tangency
  vanishing arc joining its two punctures. Use the associated two positive
  meridians and the same basepoint in the overlap.

Then the actual local inclusion L_(y_0)->pi_1(C^2 minus C) is surjective.
The statement is uniform in n and in the local singularity type. It does
not assert that arbitrary combinatorial arcs are vanishing arcs.

Proof. Write F_D for pi_1(D minus its n-1 punctures). Its image belongs to
the local group image. The two-puncture group of E has meridians alpha,beta,
with alpha the meridian already in D. Van Kampen on the TWO DISKS gives

    pi_1((D union E) minus C)=F_D *_(<alpha>) <alpha,beta>,

which is the free rank-n fibre group, generated by F_D and beta. This is a
literal common-basepoint assertion; connectors in the overlap identify the
same alpha on both sides.

The simple-tangency chart has x-x_c=z^2 with the curve smooth and z a local
parameter. Its positive local braid is a half twist on the specified arc.
The affine complement relation is alpha=beta in the corresponding adapted
two-meridian basis. One can see it directly in the smooth local complement,
where both positive normal meridians represent the same generator, or from
the two-strand braid coinvariant relation. Transport this chart back along
the ACTUAL vanishing path; the selected E and connectors were defined by
that transport, so no independently guessed conjugating word is suppressed.
The image of the full rank-n fibre group is consequently the image of F_D.

Finally, the fixed curve's monic affine fibre-surjection lemma makes that
rank-n image the whole global group. This is the direct one-polynomial
Zariski--van Kampen argument in C267: over a compact base disk the monic
root bound supplies a section outside all punctures; restoring exceptional
base fibres makes their base lifts fibre words. It is NOT a comparison with
a universal coefficient space. The claimed local surjection follows.

Section 4 supplies every hypothesis for C_1 with n=4, and lawful affine
scaling supplies them for all C_a, a!=0. Hence (2) is proved. This local
generation property is strictly more flexible than a collapsed affine
projection fibre: section 3 proves the latter unavailable in every affine
direction on these same curves.

## 6. Source consequence, scope boundaries and the next genuine gap

Assume C_a is the COMPLETE irreducible nonproper divisor of a polynomial
Keller map F of degree mu>1. The actual finite complement cover is connected,
so its global group acts transitively on the original mu sheets. By (2)
the triple-point local group would act transitively also.

C267 forbids this on the actual source. At the triple point its proof uses
the ORBITWISE C126 missing-branch assertion: a transitive local action would
give one missing normal-fibre point carrying all mu sheets. All target
branches except one would then be fully retained. Since the complete
irreducible nonproper component has retained degree d<mu, that is impossible.
Pairwise disjoint moved supports alone would not justify this contradiction.
Thus these deepest-level curves are excluded for every mu>1, despite having
no collapsed affine projection fibre. Degree one is the separate reviewed
birational-Keller case, not a hypothesis supplied by this geometry.

At a=0, (1) becomes (t^4,t^6), a degree-two parametrization of the reduced
cusp. Equations (4), the immersion and the four-distinct-puncture argument
all change there. It is explicitly excluded from this packet and must not
be passed to a member-surjection theorem using unreduced degree four.
The reduced r=1 wall of C145/C146 is likewise untouched: the present reduced
degrees are r=2,s=3. No claim is made for a component inside a larger divisor.

This proof does not restore any of the C119--125 failed transfers. There is
no deletion of a nonbirational locus, codimension claim in a fixed-p slice,
joint-linearity claim for infinity levels, or transport from a universal
group to this special member. C145/C146's generic-infinity ordinary theorem
does not cover this triple-point, deepest-level control and is not applied.

FIRST EXACT GAP for the broader source head: deepest positive-coefficient
vanishing does not force the proposed affine collapsed fibre. A stronger
geometric producer must instead supply actual local-group generation (for
example the one-remaining-puncture corridor above), another C267 input, or
a different source obstruction for each remaining curve. This packet does
not classify which general deepest-level members admit such corridors.
It is an exact falsifier plus one reusable, source-faithful replacement,
not a universal special-infinity theorem or a Keller counterexample.

## 7. Algebra certificate and frozen source pins

The companion script uses exact polynomial arithmetic over Q(a), not a
parameter grid. It checks the inverse identity, resultant equation,
immersion and squarefree Wronskian, the triple's nonflex condition and the
formal infinity expansion. For a=1 it additionally obtains exactly

    disc_y H_1=-x^6(256x^3+27)/4096,

consistent with the one triple fibre and three simple smooth tangencies.
The source proof above does not infer the corridor from this discriminant.
The wrong 3/2 coefficient and the a=0 wall are deliberate negative controls.
Executed `python3 astra-deep-special-infinity-control-check.py`: exit 0.
This certifies the stated algebra, not the based geometric surjection or an
independent mathematical review. No gate, finite-group enumeration or source
simulation was run. Fresh review should separately reconstruct the all-line
contact bound and the disk/vanishing-arc same-basepoint generation argument.

Frozen dependencies (research paths under /home/ert/proj/jc2):

    research/unblock-round-20260920/torsion/
    35-special-infinity-levels-theorem.md [SERIES DEFINITION ONLY]
      892a710565f9a6963238d83ed0c42e0a076ffd84f148b8f666564ff01c33f2bb
    research/frontier-global-20260920/C/
    one-fibre-r2-source-exclusion-20260921.md
      c3dcf4c6bccf9b8009afce4b21ffdede1a9a9212810737573563037cae436b1f
    267-luna-review-one-fibre-r2-source-exclusion.md
      7a9ba962565d6cf1e995f9f1ea9766ca0326a34eca7676aaea6df7b425bd0c79
    251-unibranch-local-saturation-euler.md
      f7144910a60e6990cdf05723b988bc4602f47fb31f15dffc52f308da5c551cbf
    252-luna-review-unibranch-local-saturation.md
      765b30fae0595f2f066436375896cdd878bbf28a0d47bfec9df8da0e751f555c
    126-luna-review-t123-branch-separation.md
      6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
    201-actual-keller-source-interface.md
      1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    202-luna-review-actual-keller-source.md
      ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
    124-universal-affine-cusp-groups.md [DIRECT MONIC FIBRE LEMMA ONLY]
      766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9
    Scratch /home/ert/proj/jc2-scratch.WuqWEE/
    astra-deep-special-infinity-control-check.py
      4c219fb7c643386170237780d8addbb9c3d53aba72707ddb810f8cdeaed840f9

The C119--125 repairs and C145--146 were read as scope controls, not as
member-group dependencies. This packet follows math-frontier's instruction
to blacklist the false implication and preserve a stronger valid suffix.
Novelty is unresolved; authoritative integration remains with the coordinator.

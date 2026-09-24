# Split-face distinct images require a third active component

2026-09-24. AUTHOR-PROOF, new source application of reviewed results.
Independent application review required. Owner: row8c_actual_adapter.
This does not construct a Q54 adapter or exclude general row 8c.

## Exact statement

Let F=(P,Q):A2->A2 be an actual polynomial Keller source satisfying
Sections 1 and 3 of the reviewed split-first-free application:

- the actual E chart is t=xy, B=x^3y^2=1+ts;
- exact E poles are (2,3), with P-leading coefficient [s(s-1)]^2;
- every active image component has P-projection degree at least two
  in these same output coordinates.

Let M0,M1 be the two first-exceptional primes supplied at s=0,1.
If their image curves C0,C1 are distinct, there must be an additional
active image component different from both. Arbitrary inactive components
are allowed. Equivalently, distinct split images cannot be the complete
active support of any such source. No nodality assumption is required.

The added information beyond the linking and correction controls is the
original A2 source plus the complete-active-support exclusion for literal
shared-end cubic pairs. This is a carrier filter before Q54 placement,
not an inference about a local analytic normalizer or a permutation action.

## Source-to-curve proof, including singularities

The reviewed split theorem gives two distinct actual missing primes with
(e,f)=(3,1), and, writing X=P,Y=Q, entire restrictions

    X_i(w)=w^2+a_i w+b_i,
    Y_i(w)=L_i w^3+c_i w^2+d_i w+e_i,
    L_0=-lambda, L_1=lambda, lambda != 0.

In particular both image curves are active: a positive generic meridian
has a length-three cycle from its corresponding prime. The theorem does
not say the two image curves are distinct or exhaust active support.

Shift the normalization parameter to v=w+a_i/2. Rename coefficients to
write

    X=v^2+B_i,
    Y=L_i v^3+C_i v^2+D_i v+E_i.

For either curve separately, an affine target change sends this to
(v^2,v^3+delta_i v), where delta_i=D_i/L_i. Its function field is C(v):
v=(Y-C_i(X-B_i)-E_i)/(L_i(X-B_i)+D_i). The denominator is nonzero.
The image has reduced irreducible cubic equation

    g_i=(Y-C_i(X-B_i)-E_i)^2
        -lambda^2 (X-B_i)(X-B_i+delta_i)^2.

Irreducibility follows because X-B_i is not a square in C(X).
The degree-three term in ordinary projective coordinates forces the unique
infinity point [0:1:0]; the homogenized equation has nonzero Z derivative
there (equal to 1 in the Y=1 chart). The infinity branch is smooth and has
contact three with the line at infinity.

There are no unaccounted finite singularities. In normalized coordinates,
the derivative (2v,3v^2+delta_i) vanishes only at v=0, delta_i=0,
giving the ordinary cusp (v^2,v^3). Distinct parameters mapping to the same
point must be v,-v with v!=0, and equality of the second coordinates says
v^2=-delta_i. If delta_i!=0 these form one pair, and their two tangents
(2v,-2delta_i),(-2v,-2delta_i) are distinct. This is one ordinary node.
If delta_i=0 there is no distinct identified pair. Thus each image is
exactly a literal rational (2,3) polynomial cubic of the reviewed class.
Both have the same infinity point in the ORIGINAL common output frame.
Their weighted degree-six initial equations also agree:
Y^2-lambda^2 X^3.

Suppose now C0!=C1 and no other active component exists. The complete
active support is exactly two distinct literal shared-end (2,3) cubics.
Apply the independently reviewed complete cubic-pair composition cited
below, with its arbitrary inactive decorations. It excludes this actual
Keller source at every nontrivial degree. The primes' index three already
forces nontrivial degree. This contradiction proves the statement.

This application does not assume a generic pair position: nodal, cuspidal,
mutual tangency and the exceptional III* strata are covered by the cited
composition at its complete-active-support scope.

## What this removes, and what it leaves

This removes a proposed adapter whose complete active target consists of
these TWO DISTINCT split images. It does not remove a Q54 configuration
where both primes map to one target component, or one with additional
active components. Two actual primes are not two actual image components.
Nor does the D0 contribution (4,6) count primes centered elsewhere or
force complete active support. Therefore no unconditional row-8c or Q54
exclusion follows.

For a surviving distinct-image case, the full-link calculation must retain
at least a third active meridian. Filling that meridian before computing
the restricted action is not justified merely by inactivity on one local
cluster. The reviewed normal-closure control forbids that shortcut.

The Q54 witness provides only one P2 piece, marked lattices, and its inner
caps. It supplies no embedding of its x,y,t words into this actual full
complement. In particular nothing here identifies x^2 y^3 with a component
fibre or with the common weighted loop. The missing cap placement cannot
be repaired by the third-component conclusion.

## First surviving bridge and a falsifiable next experiment

Before asking for a correction word, resolve which target component each
prime maps to. The finite algebraic coincidence test is especially cheap.
Put F_i=E_i-C_i B_i. Since g_i is monic in Y, C0=C1 if and only if

    B_0=B_1, C_0=C_1, F_0=F_1, delta_0=delta_1.

Here the subscripts on coefficients do not denote curve equality. To prove
the criterion, equality of reduced monic equations gives equality of the
Y coefficients, hence C and F. The remaining polynomial is
(X-B)(X-B+delta)^2. If delta!=0 its simple and double roots determine B and
delta; if delta=0 its triple root determines B and delta=0. The converse
is direct. This criterion does not claim that full J forces coincidence.

A next original-source experiment should extract these eight coefficients
from the ENTIRE regular restrictions on the two first exceptionals of one
original-polynomial ansatz, and test the four differences together with
the full Jacobian identity. A nonzero difference routes the candidate to
at least three active components; all four zero routes it to two distinct
3-cycles of ONE meridian. A finite truncated-J solution is only a jet
control and cannot establish a Keller source or refute an all-orders
identity. The meaningful proof checkpoint is either an all-orders identity
forcing the four differences, or a full polynomial coefficient constraint
showing one of them cannot vanish on the stated original chart.

After that, the still-open Q54 bridge is a based inclusion of the marked
cable group into pi1(A2 minus the COMPLETE divisor), with actual transported
prime clusters and cap markings. For every correction factor a b a^-1,
one needs b to fix rho(a)^-1(S_i) pointwise. Neither link winding nor normal
generation supplies that certificate. The known nodal transport uses its
own exact tube connectors and remains valid with other target components
through the node; node isolation is not the open checkpoint.

## Pinned inputs and controls

- Split producer: research/autonomous-20260923/row8c-index-placement-max/
  application.md and review-astra/review.md, Sections 1 and 3.
- Complete pair consumer: research/autonomous-20260924/
  r7-cubic-pair-omega-transport-low/composition.md and
  review-astra/review.md, addendum-v2.md; registered as
  C_20260924_R7_SHARED_END_CUBIC_PAIR_FULL_EXCLUSION.
- Its normal form: research/coord-20260922/bb6-shared-end-cubic-pairs/
  proof.md, Section 1.
- Q54: research/autonomous-20260923/row8c-two-level-transport-low/proof.md.
- Closest source-qualified loop control: research/coord-20260922/
  bp1-row8c-fibre-adapter/proof.md and review-luna-low/review.md.
- Based correction control: research/coord-20260922/
  bp1-row8c-correction-word/result.md and review-luna-low/review.md.
- Same-normalizer control: research/coord-20260922/
  bp1-row8c-joint-prime/m-node-isolation.md. Its etale local J=1 charts
  are not an original polynomial A2 source; the present consumer therefore
  does not contradict that model.

The decisive original-plane input is the previously reviewed pair exclusion,
which uses original-source branch separation and plane curve complements.
This application has no dimension-free invertibility conclusion. No new
literature or bounded computation is needed; the algebra above is exact.

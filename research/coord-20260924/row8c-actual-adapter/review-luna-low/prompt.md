You are a fresh independent Luna mathematical reviewer. Review ONLY the new theorem in the first proof file. Do not trust its title or status. Reconstruct the source-to-curve algebra, exact singularity/infinity classification, and applicability of the imported complete cubic-pair theorem to the SAME actual Keller source. Check that inactive decorations are allowed, no other active components is an assumption of the contradiction, and no Q54/JC2 conclusion is claimed. Identify the first invalid bridge, or PASS WITH SCOPE and exact hypotheses. Distinguish reused reviewed inputs from newly proved steps. If a proof uses an imported statement outside its exact scope, fail. No repository tools are available; all inputs follow. Return a compact review with proof validity, source applicability, and status recommendation. Do not edit authoritative state.


===== research/coord-20260924/row8c-actual-adapter/freeze.json =====
{
  "base": "356f339fa3d8b03c48f4e94ffa21b0cd3f82a15c",
  "patch_sha256": "606c345b44142381b071b49d2598fda33bdd2045d79060212a9e389d4d7e393a",
  "files": {
    "research/coord-20260924/row8c-actual-adapter/proof.md": "b73bff236fad6c62a93b28368d78ee54ba7eb2a7c21c1582d0e7aed609e7a87e",
    "research/autonomous-20260923/row8c-index-placement-max/application.md": "97b0d5a1cd44ed1f49b8e9a5e5b3269c9516c217fa0a4458851af82f388e67fe",
    "research/autonomous-20260923/row8c-index-placement-max/review-astra/review.md": "c205c13595965f79f01a1900b01d6bf2b8996348b98ad07d503527137a94d13d",
    "research/autonomous-20260924/r7-cubic-pair-omega-transport-low/composition.md": "d199b52a9937c58ebe2ab6bad73cb74b8f7c8f4722f70b1805de25cf28cea31a",
    "research/autonomous-20260924/r7-cubic-pair-omega-transport-low/review-astra/review.md": "b4a3470d32547a601a640efa4fa8007f16e038c87c85361e9049d0cb8131d97b",
    "research/autonomous-20260924/r7-cubic-pair-omega-transport-low/review-astra/addendum-v2.md": "699d8beaec169089405a5e299e5555d273a69cd28498852d39541ae3d11f71ab",
    "research/coord-20260922/bb6-shared-end-cubic-pairs/proof.md": "853f6311aa09376506a35ab137321a7bbc18ad2ba55bab3f647968713f852704"
  }
}


===== research/coord-20260924/row8c-actual-adapter/proof.md =====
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


===== research/autonomous-20260923/row8c-index-placement-max/application.md =====
# The repaired first-free face forces a second index-at-least-three prime

23 September 2026. AUTHOR-PROOF; independent review required.
Consumes Theorem RM in `proof.md`. This application does not admit an
arbitrary row-8c source to the displayed carrier and does not exclude
the Q54 control or the unrestricted row-8c sector.

## 1. Exact split carrier, without a missing-prime-count assumption

Work with one original polynomial Keller pair and its actual Y. In the
reviewed first-free coordinates use

    t=xy, B=x^3 y^2, E: B=1+ts.

The source two-form in the E-chart is

    dx wedge dy=-t/(1+ts) dt wedge ds.                        (1)

Assume P,Q have exact E poles 2,3 and

    P=t^-2 [s(s-1)]^2+O(t^-1).                               (2)

The coefficients in this expansion are regular near finite s; no
bound is imposed on subsequent original-polynomial terms or mate
degree. The most polar coefficient of the full Keller identity forces

    Q=t^-3 lambda [s(s-1)]^3+O(t^-2), lambda!=0.              (3)

Indeed its coefficient equation is 3 A' D-2 A D'=0, for
A=[s(s-1)]^2 and D the Q-leading coefficient. Thus D^2/A^3 is
constant; in C(s) this gives (3), with nonzero lambda.

Both p0=(t=0,s=0) and p1=(t=0,s=1) therefore have leading-root
multiplicity vector (2,3). Theorem RM applies with k=1 and gives

    (2,3)=sum_(Z centered at pi) a_Z f_Z
                           (n_P(W_Z),n_Q(W_Z)), i=0,1.       (4)

Each set in (4) is nonempty, every index is at least 3, and the sets
are disjoint. Hence this split face forces AT LEAST TWO distinct
actual ramified missing primes of index at least three. No assumption
on the total missing-prime count, their target components, or their
residue degrees is used for this conclusion.

This applies to the reviewed corrected GI carrier. Its first three
D0 layers have a=B^6(B-1)^4, b=B^3(B-1)^3 h(B),
c=B^2(B-1)^2 j(B), with h(1)=-2, j(1)=1; their E principal part is
s^4-2s^3+s^2. The named GI4-GI10 repairs preserve that part. The
D0 polynomial has just ONE nonzero root, but the next boundary level
has two roots. The earlier distinct-D0-root count cannot see this split.

In the marked subcase M:s=tw with regular restrictions
(P,Q)|M=(w^2,-w^3-w), M is the first exceptional over p0. Formula
(1) gives form order two there, so its actual index is 3; the
coprime restriction degrees 2,3 give residue degree one. The prime
from p1 is distinct from this marked M. For the full repaired D0
carrier, also retain its stated Q pole nine and leading coefficient
proportional to B^9(B-1)^6. At the original D0 point B=1, (VRM) reads

    (4,6)=sum_(Z centered at (t=0,B=1)) a_Z f_Z
                            (n_P(W_Z),n_Q(W_Z)).             (5)

Marked M contributes (2,3), leaving (2,3). This agrees with the
positive production at p1; it is not a count of hypothetical primes
on an unrelated P-pencil. Equations (4) and (5) also exhaust all
actual primes centered at this D0 point: any further prime would
have a positive contribution in at least one coordinate. This is
a derived local count, not an assumption on all missing primes of Y.

## 2. Precise complete-prime-budget consumers

The split carrier (2), with the exact E poles and full Keller identity,
is impossible whenever the COMPLETE finite normalizer has at most one
ramified missing prime with e>=3. Arbitrary index-one companions and
index-two primes do not change this conclusion.

In particular it is incompatible with the reviewed R4 mu=11, f=2,
r=4 budget E(3,2), E'(2,1), where the ordered data are (e,f). This is
an exclusion of this split face on that carrier, not a new exclusion
of the residual R4 source. It uses no nodal-M/residue-one hypothesis;
the stronger marked subcase would already conflict with some of the
R4 residue markings.

For a sole-active R7 source, the generic meridian contribution of a
prime is f_Z cycles of length e_Z. Hence the split face is impossible
if there is at most one meridian cycle of length >=3. This includes
single-cycle sectors and the (3)(2) sector, with any number of fixed
sheets or unramified missing companions. No residual R7 source is
automatically put into (2). This is a source-coordinate entrance
filter, not a claim that the entire (3)(2) sector is closed.

There is also a projection-degree filter directly from (RM): if the
sole active W has n_P(W)=3 in the SAME output P used for (2), the
root multiplicity 2 in (4) cannot occur. Again, an arbitrary change
of target frame does not preserve this premise automatically.

## 3. A positive exact-index producer at p1

Add the global hypothesis that every active target component W of
this actual map has n_P(W)>=2 in the SAME output coordinates. This
holds for the literal projection menu (2,3),(3,2); topology of a
two-cubic link alone is not an assertion of this algebraic menu.

At p1 the P equality in (4) is 2=sum a_Z f_Z n_P(W_Z). Every
summand is at least two. There is therefore exactly one prime Z1
centered there, with

    a_Z1=f_Z1=1, n_P(W_Z1)=2.                              (6)

There are no uncounted vertical-image primes: the added complete
active-support hypothesis excludes them, and every prime above p1
is ramified by (RB). In fact the proof below constructs the prime
and then uses (4) to exclude any further one.

Put u=s-1. Near p1 write the ENTIRE negative P part as

    P=t^-2 u^2(1+u)^2+t^-1 C(u)+D(t,u),                    (7)

with C,D regular. For the actual prime supplied by (6), v(t)=1 and
v(u)>=1. The first and last terms in (7) have nonnegative valuation.
If C(0)!=0 the middle term has valuation -1 and cannot cancel with
them, contradicting regularity of P on the finite normalizer.
Thus C(0)=0. No assumed leading-multiplicity ratio or finite jet is
being used in place of this same-prime regularity argument.

On the ordinary FIRST blowup u=tw, P is consequently regular and

    P|N=w^2+C'(0)w+D(0,0).                               (8)

This polynomial is nonconstant; its quadratic coefficient is one and
cannot cancel with lower Laurent layers. Formula (1) becomes

    dx wedge dy=-t^2/(1+t+t^2w) dt wedge dw.               (9)

If Q had any pole of order b>0 at the generic point of N, the
nonconstant restriction (8) would make dP wedge dQ have order
-b-1, by the explicit calculation in Theorem RM. Equation (9) and
the FULL Keller identity give order two instead. Therefore Q is
regular on N as well. This treats every possible cancellation among
its negative Laurent layers: whichever pole survives would give the
same contradiction.

The cubic leading term in (3) contributes lambda w^3 to Q|N; lower
negative layers contribute degree at most two. Hence Q|N is cubic.
The degrees (2,3) imply C(P|N,Q|N)=C(w): the extension degree divides
both 2 and 3. N therefore maps birationally to its affine image and
is an actual missing prime of Y. Its form order is two, so its normal
ramification index is EXACTLY

    e_N=3.                                               (10)

It is the unique prime in (6), and the full vector budget (4) is
exhausted. In particular this is a positive FIRST producer at the
SECOND boundary level; it yields index three, not index two on D0.
The same argument works at p0 under the added projection hypothesis.
For the literal target menu (2,3),(3,2), N is over the (2,3)
component; it cannot be assigned to the swapped component.

## 4. Q54 placement: the valid conditional suffix and the remaining gap

The reviewed Q54 witness is a genuine cover of one P2 cable piece,
with fibre degree nine, inner menu R9,R9,M36 and outer lattices

    Lambda_T=<(9,0),(3,1)>,
    Lambda_2=<(18,0),(14,1)>,
    Lambda_3=<(9,0),(1,3)>.

Its adjacent P1 fibre degrees are respectively 3,18,27. Under the
literal smooth-Y, residue-one (2,3) cap contract, a missing cap of index e has
fibre degree o=e/gcd(e,4). Thus a newly produced e=3 prime has o=3:
it cannot lie on the Q54 piece, nor on its P1 neighbours at boundaries
2 and 3. The neighbour at T is the distinguished degree-nine V1
leaf; its COMPLETE menu is R3,R3,M3.

Consequently, IF the algebraic marked M above p0 is identified with
that distinguished M3 cap in one actual complete extension of the
literal Q54 cover, the distinct prime N above p1 cannot lie in that
leaf either. It must attach to a deeper piece, at graph distance at
least two from Q54. The conditional statement keeps the same source,
same prime, actual cap marking, and complete leaf menu.

Two adapters remain open for applying this to arbitrary row8c:

1. The actual source must supply (2) and the same-coordinate active
   projection bound used for (6). The Q54 topological witness supplies
   neither original polynomial leading forms nor that degree bound.
2. The marked algebraic M must be identified with the distinguished
   M3 leaf cap of the same complete cover. The common label M or the
   common index alone does not identify a prime or a JSJ piece.

Even with both adapters, deeper complementary covering regions are
not excluded here. Q54 does not claim they are empty and does not
construct them. Its existing M36 is consistent with Theorem RM but
cannot be relabeled as the new M3. There is no Q54 contradiction or
complete-cover realization in this packet.

## 5. Controls, evidence, and non-claims

The sharp rational local family in `check.py` has arbitrary e with
the exact local volume order k; it satisfies (RM). It still prevents
an upper index bound from volume alone. The additional target
projection input in Section 3 is what supplies v(t)=1 and FIRST.
At k=1 its first-blowup control has e=3, so replacing (10) by e=2
would already fail the cheapest local test.

The independent generic-fibre/intersection calibration and direct
blowup checks are recorded in `check-results.json`. The Q54 check
reads its permutation witness to obtain fibre orders; the cap menus
are separately computed from exact gcd arithmetic. No synthetic
global Keller pair is assembled from these different controls.

The new conclusion is a positive same-normalizer multiplicity and
index producer, with a stronger exact face exclusion under complete
prime budgets. No all-order GI obstruction, pole-one coordinate,
NQ/TD admission, universal row-8c exclusion, or JC2 solution follows.


===== research/autonomous-20260923/row8c-index-placement-max/review-astra/review.md =====
# Independent review: leading-root multiplicity and split first-free face

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE, separately for Theorem RM and the conditional application.

FIRST BAD BRIDGE: none within the stated hypotheses. Arbitrary row-8c chart admission, the same-coordinate projection menu, and identification of the marked M with the distinguished Q54 leaf cap are not proved and are correctly retained as open adapters.

## Frozen inputs and checks

Reviewed base `4da77022870789282966614411f775bd970e53a6`, combined candidate patch SHA-256 `d007cecfe637a9c1a680fe9bd46f867c45604a50a7108c5bfae840a01b64405f`. Every candidate file hash and every source hash listed in `freeze.json` matched on review. The frozen files were not modified. The author checker was replayed with only its output destination redirected to `review-astra/replayed-check-results.json`; it passed. The separately written `independent_oracle.py` passed under `timeout 120`, exit 0. Hash matching is provenance, not a mathematical test.

I read the current frontier/queue, atlas/registry matches, frontier dependency index, the source-transfer/computation contract, the exact candidate, the actual-source interface review, root-to-prime and extraction-budget reviews, GI3–GI7 and GI8–GI10 reviews, R4/R7 budget reviews, Q54 proof/review and the marked-cap source, and the three-dimensional normalization control. Existing scoped reviews are consumed at their stated scope, not replaced by this review.

## General theorem: PASS

Resolve both maps to P1, not merely the map to P2. Above the smooth point p the original volume has effective order k>=0. Every exceptional divisor created above p therefore has strictly positive volume order, including satellite blowups. For a P-dicritical C, write P=p0(w)+O(z), Q=z^(-b)q(z,w). If b>0, the coefficient of order -b-1 in dP wedge dQ is b q(0,w)p0'(w), nonzero in the residue field in characteristic zero. Terms involving P_z Q_w have larger order and cannot cancel it. Thus Q is finite on C.

Stein factorization over P1 x P1 gives the normalization in the original field, whose affine-target restriction is precisely Y. C has a curve image there, so cannot be contracted in the birational factor. A proper birational map to a normal surface is an isomorphism at each generic divisor point; valuations and residue fields agree. Since the map agrees with the original open immersion on X, and is an isomorphism over X, the divisor is missing. Conversely each Y-prime centered at p with nonconstant P has its exceptional strict transform in this resolution. Further blowups at points on a resolved dicritical add P-constant curves; they do not change the dictionary or multiplicity sum. Primes with constant P remain in Y and contribute zero.

For generic lambda, the curve H-lambda t^r has intersection h with t=0 at p. Its normalized branches contribute ord_gamma(t). After resolving the pencil, choose lambda away from the finitely many component constants, crossing values, and critical values of restrictions. The fibre meets each P-dicritical transversely in deg(P|C) distinct points. At each such point its contact with t is a_Z, because no other divisor of t passes through a general point. Hence h=sum a_Z deg(P|C). The field-degree tower gives deg(P|C)=f_Z n_P(W_Z); no residue-degree-one or globally smooth image assumption is used. Choosing generic lambda also avoids missing points of the affine portion of C. This proves RM; repeating for Q proves VRM on the same collection of Y-primes.

At a prime centered at p, normalized contacts a,b are positive integers. Differentiation gives ord(dt wedge du)>=a+b-1 even if the lowest terms cancel. Multiplying by t^k gives order >=(k+1)a+b-1. At the generic finite image curve, a separating tangential target function and a local equation for that curve give pullback volume order exactly e-1. This proves RB and e>=k+2. Residue degree does not multiply this differential order. A finite map cannot contract any Y-prime to a point, so at least one of its two coordinate degrees is positive.

The curve-pencil intersection argument is surface-specific. No claimed inversion or higher-dimensional normalization assertion conflicts with the C3 control. The older root-to-prime existence proof is unnecessary as a separate lemma for RM: the generic fibre itself supplies existence.

## Application: PASS at its literal scope

Direct substitution x=(1+ts)/t^2, y=t^3/(1+ts) gives -t/(1+ts) dt wedge ds. The leading Jacobian coefficient is 3A'D-2AD', so A=s^2(s-1)^2 and exact Q pole three force D=lambda s^3(s-1)^3. Consequently each of the two roots has multiplicity vector (2,3) and form order one. RM gives two disjoint nonempty prime sets, all with e>=3, without any assumed complete prime count.

The reviewed GI2 repair h(1)=-2 and GI3 value j(1)=1 produce s^4-2s^3+s^2. The GI4–GI7 corrections have E orders -1,0,0 and GI8–GI10 repairs have positive E order, so none changes this principal coefficient. This is a conditional carrier of a putative Keller pair, not a Keller realization of the repaired polynomial.

For the marked M, its restriction degrees (2,3) force residue degree one by the tower divisibility argument, and its form order two forces e=3. The D0 vector (4,6) equals the sum of the two E-root vectors because t is the unchanged function. Thus those two sets exhaust the D0-centered primes: any prime outside them contributes positively to at least one coordinate. This does NOT say that the second set contains just one prime before Section 3's extra hypothesis. The phrase “any further prime” must retain this setwise reading.

The complete R4 budget has only one prime of index at least three, E(3,2); E'(2,1) cannot absorb the other root. For sole-active R7, a prime contributes f cycles of length e, so two such primes require at least two cycles of length at least three. Index-one and index-two companions do not repair either contradiction. If n_P(W)=3 in the same output frame, the scalar multiplicity two is already impossible. These exclude the split face in those budgets, not every source in those sectors.

Under the complete active-support hypothesis n_P(W)>=2, every prime over p1 is ramified and its P contribution is at least two. Thus the P sum forces exactly one prime and a=f=1, n_P=2. Vertical-image primes are genuinely excluded by this hypothesis, rather than lost from the sum. With u=s-1, valuation of (7) then forces C(0)=0: the only possible negative term otherwise has order -1. On u=tw the restriction of P is the quadratic (8), so the Q-pole argument proves Q regular on the FIRST exceptional. The leading Q layer contributes lambda w^3, while its lower negative layers contribute polynomials of degree at most two after regularity; regular layers contribute constants. Consequently its restriction is cubic. The degree-(2,3) restrictions force residue degree one and make this exceptional a genuine Y-prime. Its volume order is exactly two, hence e=3. This proves FIRST; v(t)=1 alone would not have proved FIRST without the displayed Laurent calculation.

## Q54 conditional placement: PASS, not an exclusion

The independent oracle computes orders by membership in the three lattices, independently of the author checker's permutation iteration. The P1 fibre degrees are 3,18,27 and the P2 degrees are all nine. Under the literal smooth-Y, residue-one marked-cap contract, e=3 gives fibre order e/gcd(e,4)=3. It cannot cap Q54 or its neighbours at boundaries 2 and 3. The reviewed distinguished V1 leaf has the complete menu R3,R3,M3. If the actual algebraic M is that M3 cap in the same complete extension, the distinct N cannot occupy the already exhausted leaf menu and lies at distance at least two from Q54. This conclusion uses the complete marked leaf, not just a lattice with fibre degree three. It does not construct or exclude deeper regions.

The cap formula and smooth-Y hypothesis must not be dropped merely because the algebraic normalizer is normal, or because the prime has residue degree one. The application explicitly retains the literal contract. Likewise the projection-degree hypothesis does not follow from a two-cubic link. The two open adapters in the application are real requirements.

## Independent behavioral evidence and limits

The separate oracle differentiates the original chart; obtains e=3 from the order of an implicit nodal target equation, independently of the Jacobian order; tests five Q-pole mutations; calibrates a single cusp branch with contact multiplicity two to distinguish contacts from branch counts; computes Q54 fibre orders from lattices; and brute-forces the small cap-index menus independently of the author's divisor-of-four enumeration. These are exact local calibrations, not existence evidence for an original Keller source. The author's rational controls also retain arbitrary extraction length and index; no upper index bound follows from volume positivity alone.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: all stated application conclusions, preserving the exact face, same-coordinate complete projection hypothesis, and literal marked Q54 extension hypotheses.

UNNECESSARY DEPENDENCIES: GI exactness is not used to prove RM or the split-face implication; it establishes the relevance and preservation of this named carrier. R4/R7 and cable data are separate consumers, not inputs to RM.

NON-CLAIMS: no arbitrary row-8c admission, Q54 contradiction, complete covering realization, all-order GI exclusion, global Keller example, or unrestricted JC2 proof/counterexample. No authority, shared index, commit, or push was changed.

REOPENING CONDITION: a changed decisive map or a proposed application dropping any of the identified source/coordinate/complete-support/marked-cap conditions requires fresh review.


===== research/autonomous-20260924/r7-cubic-pair-omega-transport-low/composition.md =====
# Separate composition: complete literal shared-end cubic-pair class

Status: AUTHOR-PROOF composition, independently reviewable from Theorem Ω.
Theorem source snapshot: `0ca981ca5228eb4310b478a2107fa0f99d3c490f`.
Exact patch/freeze base: `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`.
This file is not a premise of proof.md. Its conclusion requires Theorem Ω
and the exact reviewed exclusions named below. Complete active support and
arbitrary inactive decorations are retained throughout.

## Disjoint partition of the displayed two-parameter family

Write D={ABT=0}. The entire parameter plane is the disjoint union of:

1. D, with no further restriction. The corrected reviewed Delta theorem
   (research/autonomous-20260923/campaign-r7-delta/proof.md and
   review-astra/{review.md,addendum-v2.md}) excludes every such point.
   This includes all intersections with e=0 and b=-2/3, and all pairwise
   A/B/T intersections. At (0,0) the curves coincide; the theorem explicitly
   handles the single nodal active support there.
2. Ω: e≠0, b≠-2/3, ABT≠0. The new Theorem Ω applies.
3. e=0, ABT≠0, b≠-2/3. On e=0, D consists exactly of
   b∈{0,-1,-2,-4/3}. Thus this cell is exactly reviewed U5:
   b∉{0,-1,-2,-4/3,-2/3}. Use N3 plus its certified-topology replacement
   and their Luna reviews, as pinned in proof.md.
4. b=-2/3, e≠0, ABT≠0. Substitution gives
   A=4(e²+1/27), B=8(e²+2/27), T=108(e²+2/27).
   Consequently 27e²∉{-1,-2}. This is exactly the nonexceptional scope
   of reviewed Theorem M in
   research/coord-20260922/bl3-r7-iii-star-mixed-line-b23/proof.md and
   review-opus/review.md. Its central nodal meridian and Lemma N exclude it.
5. b=-2/3,e=0 (outside D). Translate X=x+2/3. The cusp becomes y²=X³;
   the nodal cubic becomes y²=(X-2/3)(X+1/3)²
   =X³-X/3-2/27. This is reviewed (L) with a=2/3 in
   research/coord-20260922/bl1-r7-L-deck-budget-lemma/proof.md and
   review-opus/review.md plus review-luna/review.md, at every degree.

For explicit boundary accounting, D∩{e=0} is the four b-values in item 3;
D∩{b=-2/3} is 27e²∈{-1,-2}; e=0 and b=-2/3 meet at item 5, not D.
Within D, A∩B is (0,0); A∩T has b=-8/9,e²=-16/729;
B∩T has b=-8/3,e²=16/27 or b=-2/3,e²=-2/27.
The reviewed Delta packet explicitly covers these via its LG/M* consumers;
none is silently assigned an abelian complement group. Thus no parameter
stratum of this normalized family remains.

## From the displayed family to literal shared-end cubic pairs

The literal class here means two distinct (2,3) rational polynomial plane
cubics with one place at infinity each and the same infinity point, exactly
as defined in the reviewed bb6 normal form. It does not mean all degree-three
plane curves, other singular partners, or a subset of a larger active support.

The reviewed normal form and Theorem SE application in
research/coord-20260922/bb6-shared-end-cubic-pairs/proof.md and
review-luna/review.md already exclude this class outside III*. In III*,
if either component is nodal, label it C1. Its normalization is
(t²,t³+αt) with α≠0; rescaling t and x,y over C makes α=1. The III*
condition on the partner then gives exactly c1=1+3b/2 and the displayed
family. The five-cell partition above excludes it, including a cuspidal
partner at b=-2/3.

If both components are cuspidal, take α=0. The III* condition is c1=3b/2;
cuspidality of C2 says c1=0, hence b=0. Distinctness leaves e≠0, so the
pair is y²=x³, (y-e)²=x³, precisely (V). The all-degree reviewed Theorem V
in research/coord-20260922/bb7-iii-v-nodal-commutation/proof.md and
review-opus/review.md excludes it by its three mutual-node source rule.
This completes the literal shared-end two-(2,3)-cubic class conditional only
on independent acceptance of the new Ω theorem and this scope composition.
There is no additional discriminant stratum in this class. Separated ends
are not asserted here; they require their separately scoped existing theorem.
No arbitrary R7 admission, larger active support, or JC2 conclusion follows.


===== research/autonomous-20260924/r7-cubic-pair-omega-transport-low/review-astra/review.md =====
# Independent review of Ω transport and separate cubic-pair composition

VERDICT: **INDEPENDENT-PASS-WITH-SCOPE** for Theorem Ω and, separately,
for the complete literal shared-end two-(2,3)-cubic composition.
FIRST BAD BRIDGE: none load-bearing.

## Frozen inputs and evidence

The requested base and both proof headers name
`0ca981ca5228eb4310b478a2107fa0f99d3c490f`. The actual manifests are named
`omega-freeze.json` and `composition-freeze.json`, and instead record
`008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`. This is a provenance-label
inconsistency, not an unreviewable proof: the exact patch hashes requested
and supplied agree:

- omega.patch: `2f35d53a4d7d0d2d46653b45bc9a9bb33fb150c699d5d381e9ad4c93e2374912`;
- composition.patch: `f7ab49bdfc899fdfe8f89ae808e46f85f1ec289739cabf48e144f8ac093c2bb1`.

The independent `oracle.py` verifies both patch digests and every file digest
in both manifests. This verdict pins those exact contents. Frozen author
files were not changed. The author checker replay passed. The independent
oracle and author replay each ran under `timeout 120`, exit 0.

The oracle uses the original plane equations and their tangent determinant:
at the rational anchor and three projection-artifact points, the ideal
(f1,f2,det df) is the unit ideal. It therefore checks actual transverse
intersection behavior rather than repeating the author's normalization
formula. Removing the discriminant guard admits the exact A4 point, where
that ideal is nonunit and contains the node (-1,0). Independently solving
the homogeneous implicit equations coefficient by coefficient recovers both
infinity jets; deleting e!=0 changes contact from six to seven at (2,0).
These are scoped exact corroborations and sensitive mutations, not finite
substitutes for the uniform argument.

## Reconstruction of Ω

The normalization of C1 is immersive everywhere; its only identification is
the pair w=±i. The cubic h has leading coefficient -2e. Its discriminant
-B²T/64 and its resultant with w²+1, A²/16, establish three simple roots
away from the identification. Evaluating f1 at the C2 node gives B/8.
Thus both own nodes are free and all three mutual intersections are smooth
transverse crossings. The plane resultant discriminant
-e²A²B²T/256 agrees. No critical-value ordering is needed.

At infinity both local equations have nonzero v derivative. Their branches
have contact three with v=0 and their difference starts at 2e u^6.
The contact tree is therefore (3,3,6). Successive blowups of the shared
infinity sections resolve this tree uniformly; its last separating
coefficient stays nonzero. At finite nodes, locally labeled branch sections
and the three distinct intersection sections give the same relative
resolution construction. This provides a proper smooth family with a
relative normal-crossing divisor over each sufficiently small parameter
neighborhood. Component labels and complex meridian orientations persist.
A compact path needs only finitely many such neighborhoods; monodromy may
permute mutual points but cannot exchange the labeled curve components.

For precision, one need not claim that an arbitrary isotopy upstairs
literally descends through blowdown. The complements upstairs and downstairs
are canonically isomorphic since all blowup centers lie in the divisor.
Relative isotopy upstairs therefore supplies precisely the full affine
complement isomorphism and marked meridian conjugacy classes used here.
This is also the formulation justified in the corrected Delta review.
The stronger embedded equisingular-pair formulation follows from the same
local smooth-branch resolution construction, but is unnecessary to the
consumer. No bounded-cylinder group is substituted for the full group.

Any complex line through two points of Ω is not contained in the excluded
hypersurface and meets it in finitely many points. Its punctured complement
connects those points. The rational anchor belongs to Ω, so Ω is nonempty
and path-connected. Full marked complement transport is now valid across
all the old projection artifacts.

## Exact anchor and actual-source adapter

I read and reconstructed the certified analytic N3 proof and its Luna review,
the original N3 Lemma N and review, and corrected Delta Section 1 with its
review and v2 addendum. At the deck point (2,0), the three quotient graphs
have contacts at -2,-8/5,-1,0,2. The successive simple crossings force
[a,b], [a,c], [b,c]; the intermediate order-two transport conjugates both
members simultaneously. The quotient complement is exactly Z³. Taking
the parity double cover and filling the lifted zero section kills the
first basis element e_E² and gives Z². Compact nodal isotopy gives a nearby
bounded-base Z²; generic-fibre generation surjects it onto the full group,
whose independent two winding numbers surject onto Z². These surjections
are isomorphisms. The reviewed projection-regular transport then reaches
(1/3,2/5). Thus the anchor does not depend on the older guarded numerical
braids or on the new Ω theorem: there is no circularity.

S6 kills all inactive meridians and factors the full actual sheet action
through the two-component complement. The two local meridians at C1's free
node are conjugate component meridians and hence equal in Z². The original
plane source OB rule gives disjoint supports along their common local
path. Equality and disjointness force the common permutation to be trivial,
contradicting activity. All sheets are retained in this argument; no fixed
sheet is declared to lie in the original source. Extra inactive decorations
are allowed precisely at the reviewed S6/OB scope.

## Separate composition audit

The five cells are disjoint and exhaustive by first testing ABT=0, then
the two equations e=0 and 3b+2=0. On e=0 the discriminant vanishes exactly
at b=0,-1,-2,-4/3, leaving precisely U5 after the cusp value is removed.
On b=-2/3 the three substitutions in the proof give the two exceptional
nonzero squared values 27e²=-1,-2; the other nonzero values are exactly M.
At their intersection e=0, X=x+2/3 gives L at a=2/3, with a nonzero.
The pairwise A/B/T intersections agree with the corrected Delta exception
list; none needs to be assigned an abelian group. The origin is the single
nodal curve, as explicitly handled by Delta.

Consumers checked at their exact reviewed scopes:

- corrected Delta proof and Astra review/addendum: all ABT=0, including
  the exceptional intersections and coincident origin;
- analytic N3 proof/review and Lemma N: all U5, with inactive decorations;
- mixed-line M proof and Opus review: e!=0 and 27e² outside {-1,-2};
- L proof, Opus/Luna reviews: a!=0 at every degree, with inactive curves;
- bb6 normal form and Luna review: every literal shared-end pair outside
  III*, via its reviewed SE hypotheses;
- V theorem and Opus review: the two vertical cusp translates at every
  degree, using its three based mutual-node conditions and S6.

The normal-form reduction is faithful. A nodal component has α!=0 and
scaling over C makes α=1; the III* equation gives c1=1+3b/2, exactly the
five-cell family. If both components are cuspidal, α=c1=0 and III* forces
b=0. Distinctness leaves e!=0, exactly V. No remaining parameter case is
silently discarded. Neither the mixed-line exceptional points nor L are
being covered by a generic abelianity assertion.

## Scope and controls

This excludes the complete active support consisting of two distinct literal
shared-end (2,3) polynomial cubics, at every nontrivial Keller degree, with
arbitrary inactive decorations at the cited source scopes. Ω additionally
has the asserted Z² full complement. The A4 node-tangency point is outside
Ω and remains nonabelian; the composition excludes it through Delta's
reviewed exceptional-source argument. Tangencies cannot be added to Ω by
ignoring the simple-root test. The e=0 contact mutation likewise prevents
an unjustified constant-tree extension.

Unnecessary inputs for Ω: Euler budgets, finite permutation censuses, and
new braid calculations. The composition still uses the budgets where its
previously reviewed exceptional consumers require them. The argument is
plane-specific through curve complements and original-plane OB; it has no
application to the three-dimensional normalization control.

NON-CLAIMS: unrestricted JC2, arbitrary R7 admission, other singular
partners, separated ends, or three or more active components.
REOPENING CONDITION: a change to a decisive source interface, anchor,
contact tree, or cited consumer scope. No authority or git writes made.


===== research/autonomous-20260924/r7-cubic-pair-omega-transport-low/review-astra/addendum-v2.md =====
# Independent addendum: provenance-only correction

VERDICT: **INDEPENDENT-PASS-WITH-SCOPE retained** for both Theorem Ω and
the complete literal shared-end two-(2,3)-cubic composition.

I verified the saved original proof and composition against the exact
SHA256 hashes covered by review.md and inspected the complete old-to-new
diff, retained in provenance-v2.diff. The only changes distinguish the
theorem source snapshot `0ca981ca5228eb4310b478a2107fa0f99d3c490f` from the
exact patch/freeze base `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1` in the
two headers. No mathematical statement, dependency, computation, or scope
changed. The previously noted provenance discrepancy is resolved.

All entries of both new manifests and both patch digests verify:

- Ω patch: `fb583e27ea6ee6a5feb70fce2e0ee73cd554b8d5635885c1d54c33f8ebbcf6e0`;
- proof.md: `cbb802a363ea69683497a60921a19a7ac55c6d144a7d69f9d822a1c36a552c43`;
- composition patch: `ee2d95487e5ec36f48770c8a9b0b5b26aa7b275cb01d6c1c302207b311399e92`;
- composition.md: `d199b52a9937c58ebe2ab6bad73cb74b8f7c8f4722f70b1805de25cf28cea31a`.

The exact oracle/checker evidence in the original review remains applicable;
metadata-only edits require no new mathematical computation. Author files,
authority files, and Git state were not changed by this reviewer.

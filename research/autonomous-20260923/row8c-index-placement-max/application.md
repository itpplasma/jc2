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

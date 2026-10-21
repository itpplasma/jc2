# Transfer screen

VERIFIED — BEFORE/AFTER: the surviving hypothetical Keller counterexample
class is **unchanged** by this intake. The already recorded finite exclusion
is now replayed here. The following lemma explains a reusable intermediate
mechanism, and the controls reject overgeneralizations; no new source-forced
exclusion beyond the already recorded (72,108) case is proved.

## (a) Structural families: OPEN for exclusion; TRANSFERS for first-block rigidity

VERIFIED — Precise degree-independent lemma. Let k>=1, A,D in C[t],

    deg A=2k, deg D=3k, ord_0 A=1, ord_0 D=2,
    2AD'-3A'D=t².                                           (*)

Then A and D have no common root except0 and every nonzero root of either
is simple. Moreover f=A³/D² has degree N=6k-3 and only three branch values:
0, infinity and its nonzero finite value c=f(infinity). Its ramification
partitions over these values are

    0: 3^(2k-1); infinity: (2^(3k-2),1); c: (5k-3,1^k).       (**)

VERIFIED — Proof. At alpha!=0 a common root would make the left side of(*)
vanish. If A has a multiple root there, A and A' vanish, again impossible;
likewise for D. At0 the common t³ cancels in f, leaving a simple pole.
Thus numerator and denominator of reduced f have degree 6k-3; its finite
zeros and other poles have the orders in(**). Direct differentiation gives

    f' = -A² t²/D³.

Away from zeros/poles this never vanishes. At infinity its leading order
in t is t^(2-5k), with nonzero coefficient, so f-c has order5k-3 in1/t.
The branch contribution is(4k-2)+(3k-2)+(5k-4)=12k-8=2N-2; all remaining
points over c are unramified. This also checks completeness of the passport.
Characteristic zero is used for derivatives and the local ramification orders.

VERIFIED — With a1=a_(2k)=1 there are only finitely many solutions to(*)
for each k. To see this, scale f by1/c so its branch values are0,1,infinity.
A degree N cover of the thrice-punctured sphere is determined up to source
isomorphism by a transitive permutation triple in the finite group S_N;
there are finitely many triples. Extension over the punctures is unique by
local ramification. Marking the distinguished simple pole t=0 and the point
t=infinity leaves only finitely many choices per cover. Remaining source
isomorphisms fix0,infinity and are t↦lambda t. The normalized polynomial A
is t times its nonzero-root product with a1=1; a_(2k)=1 fixes lambda^(2k-1),
leaving finitely many lambda. Finally(*) at 0 fixes d2=1, and the divisor of
D fixes D. This is a finiteness argument using the standard classification
of finite coverings, not an algorithm enumerating them or a count uniform in k.
It explains why number fields are natural. It gives no bound on their degrees
as k grows and no inconsistency of the lower-band equations.

VERIFIED — For k=4 the passport is(3^7),(2^10,1),(17,1^4), degree 21;
the coefficient presentation actually has35 points. The residual scaling
A(t)↦lambda^-1 A(lambda t), D(t)↦lambda^-2 D(lambda t), lambda^7=1,
preserves(*) and the normalization. It sends u=a7 to lambda^6 u. Thus u^7
is invariant, explaining the observed35-to5 field descent. This symmetry
explains the field reduction; it does not replace either unit certificate.

VERIFIED — Cheapest falsifier of “this first-block shape is always
inconsistent”: k=1 has A=t+t², D=t²+(2/3)t³, satisfying(*) exactly. It even
gives a complete polynomial pair

    P0=x+x²y², Q0=x²y+(2/3)x³y³, J(P0,Q0)=x².

This is a non-Keller control with smaller supports, not a counterexample to
Helali's fixed polygons. Its f-c=9(3t+4)/(4t(2t+3)²) checks the passport.
For a control with the SAME upper degrees8,12, take A=t(1+t)^7,
D=t²(1+t)^10; its Wronskian is t²(1+t)^16, not t². Repeated roots and the
same endpoint degrees alone do not explain the exclusion: the exact forcing
term is indispensable. These computations are in `check.py`.

HYPOTHESIS — First unproved implication for a family exclusion: the
lower-band compatibility ideals are unit ideals for all first-block covers
of a specified, source-forced family of polygons. The passport lemma does
not force that, nor do the finite k=4 certificates. The general claim that all
(2,3) chains are impossible has not been proved or refuted here. It includes
many polygons that do not have(*) as their first equation.

## (b) Link to reviewed source-first constraints: OPEN; direct identification fails

VERIFIED — The shared zero-weight monomial is suggestive but insufficient.
Helali's t=xy² has weight0 for(2,-1), and z=y^-1 has weight1. Its top bands
have weights2 and3. Their bracket has weight 4 and is NONZERO:
2AD'-3A'D=t². The original constant-J source instead has bracket of weight0;
for top weights whose sum exceeds p-q, its top bracket must vanish. That is
the input giving common powers of a primitive h and then the cofactor row
T=XY R(Z) in `mixed-cofactor-polynomial-cost-20261007/result.md` §§1–3.
Thus these two equations cannot be identified by matching the symbol t with Z.
Helali's h is a shifted free coefficient parameter; it is not that primitive h.

VERIFIED — The transformed coordinates are Laurent, with a nonconstant
Jacobian, so neither the actual missing affine prime E nor target-infinity
prime W nor its e/f data has been transported here. In particular, s=±c is
an algebraic coefficient sign, not the sign of source valuations. The killed
configuration has not been identified as exactly a surviving mixed-sign
missing-prime profile. No e>1 assumption, synthetic source, or optimized
prime-dependent frame is introduced.

VERIFIED — Controls separate the hypotheses. Four genuine two-shear
polynomial automorphisms, including degrees from m=7,k=3, pass J=1 and all
four inverse identities in `check.py`. They have commuting weighted common
tops when the bracket weight is lower, so common powers alone cannot be
contradictory. They cannot test a theorem premised on an actual missing prime.
The reviewed non-Keller host G=X+X²Y, P=G²,Q=G³+Y has full normalizer
C[G,Y,w]/(w²+w-GY), actual missing E=(Y=0,w=-1), e=1, and balanced values
(-1,1). Its exact Jacobian is2G(1+2XY). Its normalization and prime proof are
reused, not inferred from matching a corner. It fails precisely the constant
Jacobian required by the balanced-prime theorem. The degree-(2,3) top powers
and mixed-sign geometry therefore do not replace that hypothesis.

HYPOTHESIS — First unproved implication: explicitly transport an actual
labelled E or W of the original full normalization through the GGHV charts,
retain the original polynomial mate and volume divisor, and prove that an
unavoidable surviving profile forces the incompatible coefficient core.
The current equation-level dictionary does not supply this. No prime-wise
source restriction follows merely from empty fixed-degree coefficient systems.

## (c) Above125: OPEN for application; TRANSFERS as a finite-system recipe

VERIFIED — A historical candidate table above 125 does exist. The primary
GGHV algorithms paper arXiv:1708.07936v1, §6 pp.27–28, was acquired only after
checking local literature. Read depth: abstract and those tables, not the
algorithms' correctness proofs. The first entries at/above 125 include:

| maximum degree | degree pair up to swap | historical corner data |
|---|---|---|
|125|75,125|family F2, multipliers3,5|
|126|84,126|A0=(7,35), A1=(19/7,5), multipliers2,3|
|126|84,126|A0=(12,30), A1=(16/3,10), A2=(11/6,3), multipliers3,2|
|128|96,128|family F24, multipliers3,4|

VERIFIED — These are historical candidates, not an audited present surviving
list. The tables correct the stronger suggestion that no literature list
exists above 125; they do not give Helali-style reduced polygons or settle
which have subsequently been discarded. The first strictly-above 125 degree
is126 with two distinct chains, not the arbitrary n=10 deformation below.
The first exactly125 candidate has ratio 3:5, so Helali's2:3 upper-band formulas
do not apply unchanged. Source: [GGHV algorithms v1](https://arxiv.org/pdf/1708.07936v1).

VERIFIED — The generic recipe works on any **supplied finite exact support**:
introduce its coefficients, expand the transformed Jacobian including its
actual RHS, normalize only proved units, solve linear slices, retain every
exceptional denominator stratum, then produce and multiply Nullstellensatz
or membership certificates. It need not yield a unit ideal; first-block
solutions may have positive dimension, extra branches, or larger fields.
A timeout at any construction stage proves nothing. None of these next
chains was searched here.

VERIFIED — Size can be quantified before falsely predicting an elimination.
The completely unstructured original polynomial coefficient system for degrees
a,b has binom(a+2,2)+binom(b+2,2) slots and at most binom(a+b,2) Jacobian
coefficient equations, all quadratic except the nonzero constant RHS. Thus
(75,125) gives 10927 slots/19900 equations and (84,126) gives 11783/21945.
These are raw upper counts, not Helali-reduced sizes or hardware estimates.

VERIFIED — For the explicit illustrative even-n deformation
P polygon=(0,0),(1,0),(n,2n-2),(n,2n) and Q polygon=(0,0),(2,1),
(3n/2,3n-3),(3n/2,3n), Case 2 slots are3n+1 and6n-1. Adding(0,n) and
(0,3n/2) for Case 1 adds n(n+1)/2 and(3n/2)(3n/2+1)/2. At n=8 these
are 25,47 and61,125; at n=10 they are31,59 and86,179. The first block would
have n-2 remaining A-variables after3n/2-1 integer-pivot D eliminations.
The counts were checked by exact lattice enumeration, without solving n=10.
No claim is made that this deformation comes from a GGHV standard pair.

VERIFIED — At multiplier degree B in p residual variables and generator
degrees d_i, a dense Macaulay ansatz has at most binom(p+B,p) rows and
sum_i binom(p+B-d_i,p) columns over its coefficient field. Expanding a field
of degree d multiplies both counts by d. Helali's concrete degrees and field
reductions make its small matrices possible. These formulas do not bound B,p,d
for the next chains, so polynomial raw support growth does not imply manageable
certificate growth or any uniform degree cutoff.

HYPOTHESIS — First unproved implication: derive faithful finite Laurent
supports and bracket normalization for the actual125/126 candidate chains,
with every branch and zero stratum. Only then is an exact system comparison
meaningful. A corner table plus a degree pair does not provide that adapter.
Recommended scope is one explicit chain if this is ever controller-authorized;
this intake neither launches nor recommends an automatic degree campaign.

## Dimension and nearby concurrent work

VERIFIED — Ideal identities and certificate checking are dimension-independent
algebra. The production of these particular ideals is plane-specific. The
supplied three-variable control was checked exactly: determinant-2 and the
three points(0,0,-1/4),(1,-3/2,13/2),(-1,3/2,13/2) have image(-1/4,0,0).
Consequently an attempted “constant determinant alone produces such an
inconsistent coefficient ideal in every dimension” is false. This control
does not refute the plane-only GGHV reduction or any claimed missing-prime
condition whose carrier is the literal two-variable source.

VERIFIED — The existing literature entries for Santibáñez-Leal v0.34 and
SuperMindAI were read at registry depth only. The former records slice/top
results, not a full-family(72,108) exclusion; the latter records bounded and
conditional papers with a degree 125 headline pending project audit. This
intake establishes no equivalence to their systems and imports no new theorem
from either. Our reusable lesson is full coefficient coupling and explicit
exceptional-stratum certificates, not the number of valuation states or a
claim that every slice result is a whole-source exclusion.

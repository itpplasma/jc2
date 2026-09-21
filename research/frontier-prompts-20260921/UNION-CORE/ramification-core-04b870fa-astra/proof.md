# The maximal etale source and the ramification-only core budget

21 September 2026. Author: GPT-6 Astra Pro.
AUTHOR-PROOF; independent reconstruction pending. Universal UNION-CORE OPEN.
Initial main: 04b870fafef02b513a6ff5a4a7407f8ec513b4d5.
Dependency/ownership refresh: 91c947bed16241ded858be2dbe95b8f45d2a7d34.
Write scope: this ramification-core-04b870fa-astra directory only.

## EXACT TARGET

For every ACTUAL polynomial plane Keller source F=(P,Q), construct, inside
its SAME finite normalization Y, the maximal open etale source Xsharp.
Compute its local fixed sets and Euler ledger exactly, then use only the
ramified target support to construct a budget-compatible generating core.
The construction and the sharpened consumer below are universal at this
source scope. The geometric producer is proved here for the stated
common-collapse/pure-power branch-support class, not for arbitrary support.

## FIRST UNSUPPORTED BRIDGE / WHAT CHANGES

A meridian-fixed missing one-cycle is not an original affine source point.
It can be used in a fixed-sheet argument only after proving exactly when
it is fixed by the ENTIRE local group. We prove that every missing prime
of generic normal index one is etale at every point and has residue
degree one. This uses actual missing-prime separation, not generic
unramifiedness alone. It gives a canonical algebraic enlargement of the
source, with Euler characteristic 1+u, where u is the actual number of
these primes. It does NOT give another plane source or remove primes
from the original source passport.

The resulting theorem replaces C/287's e_i by the actual moved-sheet
count s_i and contributes the rigorously derived extra credit u. It also
permits a geometric producer to use the COMPLETE BRANCH SUPPORT B of the
finite normalizer instead of requiring the whole nonproper divisor D to
have the producer's shape. Arbitrarily shaped inactive components of D
are retained in the original construction and ledger.

## 1. Same-source input and notation

Let X=A2_C, F:X->A2_T be polynomial Keller, and
mu=[C(x,y):C(P,Q)]>1. Write pi:Y->A2_T for the integral normalization
of the target in that field. C/201--202 gives the specified open immersion
X into Y, pi|X=F, and Y minus X=M=union_j M_j with no isolated omissions.
Let D=union_i C_i be the COMPLETE reduced nonproper divisor; each actual
normalization C_i^nu is A1. The original connected complement covering
has one carrier Omega of size mu, based outside D.

We use C/126 at its exact full-SNC plane-boundary scope:
* distinct M_j are disjoint at finite points;
* each M_j is analytically unibranch at every finite point and its
  normalization is A1;
* local cover orbits correspond to points of the normal fibre;
* a missing orbit has one distinguished target analytic branch; every
  other branch-normal subgroup is trivial on that orbit.

For a prime M_j let a_j>=1 be its normal ramification index and f_j>=1
its residue degree over C_i^nu, where i=i(j). These are not mu or a
projection degree. The original generic missing count is

    e_i=mu-d_i=sum_(j over i) a_j*f_j.

C/287--288 supplies, for a finite S containing all singular values and
selected core values, with b_(i,y) the ANALYTIC branch count,

    Delta_y=mu-sum_i b_(i,y)*e_i-n_y >=0,
    sum_i e_i+sum_(y in S) Delta_y=mu-1.                 (1)

Here n_y is the original source-point count. Added smooth points have
Delta=0. No new values are assigned independently of this source.

## 2. Index-one missing primes: every point is etale

Lemma 2.1. If a_j=1, pi is etale at EVERY point of M_j.

Proof. Fix z in M_j over y, and shrink a target ball. Its local orbit O_z
is connected. The finite local branch inertia permutations are obtained
by meridians about the analytic branches of D at y. All their cycle
lengths are the codimension-one indices of source primes in this local
normal germ. The only missing prime in the germ is the unique analytic
branch of M_j, whose index is one. Every other source prime has generic
point in X and has index one by Keller etaleness. Consequently every
branch meridian acts identically on O_z.

These meridians normally generate the local complement group: a bounding
disk in the ball, transverse to the smooth parts and avoiding the finite
singular locus, expresses each loop as a product of conjugate meridians.
All conjugates are identity on the invariant orbit O_z. Transitivity on
O_z therefore forces |O_z|=1. The associated normal finite extension is
the identity extension of the ball, by uniqueness of normalization.
Thus pi is a local analytic isomorphism at z, hence etale. This proves
the assertion also at singularities of the target divisor. QED.

The proof uses only meridians that have ALREADY been proved identity on
an invariant orbit. It is not the false normal-generation-to-ordinary-
generation inference for nontrivial local subgroups.

Lemma 2.2. For a_j=1, f_j=1. The normalization M_j^nu->M_j is bijective
on complex points, and M_j is homeomorphic to A1. Smoothness of M_j is
NOT asserted.

Proof. Normalize the finite map M_j->C_i. This gives a finite map
h_j:A1=M_j^nu->C_i^nu=A1. Finiteness follows algebraically: normalization
is finite, the target normalization embeds into the normal source ring,
and module generators over C[C_i] also generate over its intermediate
normalization ring. Lemma 2.1 identifies the local missing curve germ
with its single image branch, so the induced normalized-branch map h_j
is locally an isomorphism. In affine coordinates h_j is a nonconstant
polynomial with nowhere-zero derivative. Over C its derivative is a
nonzero constant, so h_j has degree one. Analytic unibranchness from
C/126 makes M_j^nu->M_j bijective; a finite bijective complex curve map
is a homeomorphism. This proves the claims, including chi(M_j)=1. QED.

In particular, one cannot charge an index-one missing prime with an
arbitrary residue degree. The conclusion f_j=1 here does NOT apply to
ramified missing primes.

## 3. The actual maximal etale enlargement and fixed-set identity

Put

    U={j:a_j=1},  u_i=#{j in U:i(j)=i},  u=#U,
    s_i=e_i-u_i=sum_(j over i, a_j>1) a_j*f_j,
    Xsharp=Y minus union_(j not in U) M_j.               (2)

The integer s_i is exactly the support size of a generic positive
component meridian: retained sheets and the u_i missing one-cycles are
fixed; every cycle of length a_j>1 moves all of its a_j sheets. Thus
s_i is either zero or at least two.

Theorem 3.1. Xsharp is the maximal etale locus of pi, is smooth and
connected, and

    chi(Xsharp)=1+u.

For every finite y and the SAME connector used for the actual local group,

    Fix(rho(K_y)) <-> pi^(-1)(y) intersect Xsharp,
    |Fix(rho(K_y))|=n_y+sum_i b_(i,y)*u_i.               (3)

Proof. Lemma 2.1 adds only etale points. Every point of a prime with
index >1 is non-etale: otherwise the open etale locus would meet its
generic point. All points of X were etale already. This proves the
maximal-locus assertion and smoothness. The open X is dense and connected.
The added M_j are disjoint constructible curves, each of Euler
characteristic one; additivity gives chi=1+u. No assertion of affineness,
factoriality, or isomorphism Xsharp=A2 is made.

A fixed sheet of the whole local group is a singleton local orbit.
Original source points and the index-one missing points have such orbits.
Conversely a point on a missing prime of index >1 has a nearby inertia
cycle of that length in its local orbit, so its orbit is not singleton.
This proves the bijection. Each added M_j maps isomorphically on
normalizations, so it has exactly one point over EACH normalization
branch of C_i at y. Unibranchness and disjointness prevent double counting.
This proves (3), at arbitrary contacts and intrinsic singularities. QED.

A meridian-fixed sheet inside a NONSINGLETON singular local orbit is not
added by this theorem. For example, the cubic cusp map (v,w)->(v,w^3+vw)
has a three-sheet local orbit with a meridian transposition and one fixed
sheet; the whole local group S3 fixes no sheet. Its critical prime has
index two, so that phantom cycle remains in Delta, not in u.

## 4. Delete only inactive target components

Let B=union_(s_i>0) C_i. This is exactly the reduced branch support of pi.
Indeed the non-etale locus is the union of the remaining ramified M_j,
whose images are precisely those C_i. Over A2 minus B the SAME Y is a
connected finite etale cover of degree mu, extending the original cover
over A2 minus D. Its carrier and original representation do not change.

Equivalently, pi1(A2 minus D)->pi1(A2 minus B) is onto, with kernel the
normal closure of meridians of erased components. Those meridians have
s_i=0, hence identity image. Thus the original representation factors
through pi1(A2 minus B), not through an arbitrarily chosen quotient.
The new representation remains transitive on the original mu sheets.
All selected K_y and their fixed sets are transported by the same paths.

The case B empty is impossible for mu>1: pi would be connected finite
etale over simply connected A2(C), so have degree one. This is not an
assumption that the nonproper and branch divisors always coincide.

Write A_y^sharp=Fix(rho_B(K_y)). The local images for B and D agree after
erasing identity meridians. Equations (1)--(3) give EXACTLY

    |Omega minus A_y^sharp|=sum_i b_(i,y)*s_i+Delta_y,
    sum_i s_i+sum_(y in S) Delta_y=mu-1-u.               (4)

Only active components contribute. A point of S outside B has trivial
local action and therefore Delta=0; it may harmlessly remain in the
original finite sum. These are the original defects, not Euler values
assigned to a new plane source.

## 5. Sharpened based core theorem

Choose distinct finite core points T in B, and any actual connector for
each. Put c_i=sum_(y in T)b_(i,y) for ACTIVE components. If their local
images jointly generate the original permutation image and

    sum_i (c_i-1)*s_i <= u+sum_(y in S minus T)Delta_y,   (5)

there is a contradiction to mu>1. More precisely,

    |intersection_(y in T) A_y^sharp|
       >=1+u+sum_(S minus T)Delta_y-sum_i(c_i-1)*s_i.     (6)

Proof. Sum the first identity in (4), use its second identity, and apply
the finite-set union bound. Every chosen group fixes its A_y^sharp
pointwise. Under (5) the right side of (6) is at least one; ordinary
joint generation then contradicts transitivity. QED.

This is C/288's finite-set consumer with a NEW, universally constructed
source input. No independent rewhiskering and no normal-generation
substitute is made. In an immersed zero-defect source, (5) becomes
sum_i(c_i-1)*s_i<=u. Credit u is not invented contact defect: it counts
actual index-one missing primes, and (3) proves precisely which extra
fixed sheets pay for it. If u=0 this gives no extra credit.

## 6. An actual producer, not only a conditional inequality

Theorem 6.1. Suppose the COMPLETE ramified support B has finite birational
component normalizations in one target coordinate frame

    (p_i(t),q_i(t)), p_i(t)=a+alpha_i(t-b_i)^r_i,
    alpha_i!=0, r_i>=1,                                  (7)

with common a. The other components of the COMPLETE nonproper divisor D
may be arbitrary; their primes are all index one by definition of B.
Then no such actual source of field degree mu>1 exists.

Proof. The equation of B is reduced and monic in the other target
coordinate. Above the common value a, each active component has one
normalization point. Group components with the same q_i(b_i) into one
local point. At a nearby regular fibre all punctures lie in these local
balls. Use stems in that very fibre to base the local groups. The affine
monic van Kampen argument of C/287 section 4.1, reviewed in C/288, makes
the fibre group surject onto pi1(A2 minus B), and the displayed local
groups contain all its puncture generators. Thus they jointly generate
with these SAME connectors. Each active component occurs exactly once:
c_i=1. Equation (5) holds since u and all unselected defects are
nonnegative. This proves the contradiction. QED.

In particular B may consist of only ONE such component while D has any
number of additional inertia-trivial components of unrelated shape.
The theorem does not silently invoke a complete-D theorem on a proper
subunion: sections 2--5 construct its exact source-to-B replacement.

The same adapter permits the separated asynchronous geometry of C/305
and the author's rational-ray two-core geometry to be used on B. Those
are distinct geometric inputs with their original hypotheses and review
statuses. It does not assert that arbitrary B has either shape, or that
an author topology claim is independently reviewed.

## 7. Decisive controls and limits

(1) Generic a=1 is NOT enough without missing-prime separation. The
finite map pi(v,w)=(v,w^2), with source X={vw!=0}, has missing axes
M_v and M_w meeting at the origin. M_v has a=1 and residue degree TWO,
and pi is not etale at their intersection. This is not a plane Keller
source; it fails C/126's separated actual boundary. It refutes precisely
the proposed shortcut that discards that hypothesis.

(2) The identity map of A2 with the cusp {w^2=v^3} removed has a singular,
unibranch, index-one missing curve. It illustrates why Lemma 2.2 does not
claim smoothness. Its open source is not A2 and has Euler characteristic
zero, so the plane ledger (1) cannot be assigned to this control.

(3) The cubic cusp in section 3 distinguishes a fixed MERIDIAN cycle
from a fixed LOCAL-GROUP orbit. Counting its phantom cycle in u is wrong.

(4) Replacing the right side of (5) by u+1+sum Delta can destroy the
conclusion at equality. A transitive cyclic permutation on two sheets
has no fixed point and a complement budget equal to mu, not mu-1.
Likewise changing connectors independently may destroy generation.

(5) Filling actual unramified primes does not make Xsharp another
factorial plane. One cannot transplant the CYCLE-LEAKAGE owner's
plane-factorization or signed-incidence arguments to Xsharp without a
new proof. Only the finite-set/Euler transport above is claimed.

The universal residual includes u=0 and arbitrary active support B,
and u>0 configurations for which no generating family meets (5).
No bound on mu, number of components, normal indices, or infinity
contact is assumed. Full JC2 and its unrestricted inverse identities
are NOT proved by this packet.

## Sources, status, and integration handoff

Logical inputs, at their stated original-source scopes:
C/126 review blob ee7313cd1d7a4da094d91d0278128519ec0edad7;
C/202 review blob e6c763738a67c59bb47d75887cf32fa24b9e2dea;
C/287 blob 0cdd83ccdd375743d361b5ec4d14ff4182b9513d;
C/288 review blob db6f86eafde5aef79f1e3ad05f3a415339578f3e.
The BP21 support packet b6e9c78259a917120b95c80307554899db695649
was read; its s_i<=e_i is not claimed as new. This proof strengthens it
to s_i=e_i-u_i by an actual global index-one-prime theorem and constructs
the larger source with its exact budget. The orbit-index packet counts
cycles for a different consumer; no result there is silently promoted.
Normal-meridian generation and finite-cover uniqueness are rederived
above; no uninspected external classification is used. Novelty unresolved.

Proposed coordinator delta: add AUTHOR-PROOF evidence for the index-one
normalizer lemma, maximal-etale fixed-sheet identity, ramification-only
budget, and Theorem 6.1. Keep the universal UNION-CORE parent OPEN and
all other authors' files unchanged. This is the lane's initial coherent
proof/handoff checkpoint. Exact checker and fresh review remain pending
at this revision; no execution or independent review is claimed here.

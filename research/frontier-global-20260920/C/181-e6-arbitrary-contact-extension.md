# Ordinary/first-E6 unions with arbitrary finite mutual contacts

21 September 2026. DISCOVER / AUTHOR COMPOSITION, fresh review required.
Scratch only; no repository or Git operation. File-content pins are in §7.
Consumer: extend C160--163 through C164--176 without changing the source.

## 1. Exact claim and imported scope

Let D be a reduced union of finitely many DISTINCT polynomial graph duals
D_(f_i), in their original common target coordinates. Each component is:

* ordinary of degree n_i>=4 in the exact C79--85 scope; or
* exact first-E6 of degree n_i>=5 in the reviewed C129--139 scope: f_i''
  has exactly one double zero and all remaining zeros simple, the dual has
  its corresponding one E6 and otherwise only the stated distinct
  ordinary cusps/nodes, with no additional intrinsic degeneration.

Allow arbitrary FINITE mutual tangencies, multiple intersections, and
collisions at those intrinsic singularities, including E6-on-E6 contacts
between different components. Then D cannot be the complete nonproper
divisor of a plane Keller source of generic degree mu>1, at the exact
actual-source C31/C126 interfaces and the cited reviewed component imports.

The main construction is written for monic f_i; §6 removes that coefficient
normalization using C175--176. It is not a classification of nonproper
components and does not cover higher or multiple E6 points on ONE component.

## 2. Perturbation geometry with fixed first-E6 germs

Use the fixed-shape vertical-shift family and its coincidence-free locus
T_0. C162--163 supplies a nonempty finite-good locus for mixtures of the
specified ordinary/first-E6 components: mutual intersections are transverse
smooth-point nodes, with no triples or intrinsic collisions. This open
locus meets every small neighborhood of the original tuple in T_0.

Choose a small generic shift. Extend the exact C171--172 construction by
including an original E6 in the finite-ball list wherever it occurs.
Its ONE analytic normalization branch has the chart (u^3,u^4), and its
moving chart is its literal target translate. Near that moving singular
point use the translation field; on its smooth part and boundary collar
use the prescribed horizontal fields. The same partition-of-unity and
compact-flow construction gives the individual branch-pair identification
matching the COMMON collar map. There are not three analytic E6 branches.
On a smaller neighborhood of the moving E6 point the identification is
literal translation. There the individual root maps satisfy
nu_epsilon(a,b)=nu_0(a,b-epsilon_i). Since this small germ complement
already generates the individual knot group, the induced knot-group
identification intertwines its B4 root epimorphism. Collar adjustments
outside that neighborhood do not discard this root marking.

The full link on each boundary sphere remains a disjoint union of smooth
knots throughout the small segment. Its common collar isotopy and the
individual deletion/peripheral diagrams are therefore exactly those of
C171. Mutual contacts inside the balls may change. Outside the balls,
the fixed-shape infinity resolution is the one imported by C162; its jets
depend on degrees and fixed polynomial differences, not on replacing two
cusps and one node by an intrinsic E6. The compatible exterior flow,
normal bundles, infinity boundary, and common connector paths follow as
in C171. This does not claim isotopy of the full singular unions.

At the generic perturbed union C162--163 supplies genuine jointly generating
marked B_(n_i) cores, their full own-centralizer loops, and the ENTIRE
marked local E6 image. This last contract includes a finite meridian
generating set for the local group and its image, not only three unrelated
half-twist coincidences. The C129--139 seed/root/peripheral dependencies
remain imports at their reviewed scopes.

## 3. Transport the knot-group action before using the E6 triple

Apply repaired C168--170 to the actual original source action and retained
sets, using §2's exterior/collar diagrams. Those results concern arbitrary
analytic branch knots, so they already include an E6 branch. They give

    rho_epsilon:G_epsilon -> Sym(Omega),
    rho_epsilon(G_epsilon)=rho_0(G_0),                   (1)

and matching retained local systems. The repaired longitude invariance in
C168 is retained: continuation preserves retained/missing prime status in
the actual finite normalization; meridian fixation alone is not enough.

At an original contact p write K_j for each INDIVIDUAL analytic branch
knot group. The marked deletion maps factor the actual local action as
bar_rho composed with the product of K_j. The perturbed local action uses
the SAME bar_rho on the SAME individually identified factors. Therefore
the actions of the individual E6 knot group agree BEFORE any root-image
or triple-test simplification is made.

This point is essential. The E6 knot group is T(3,4), not B4. In the
generic target its entire local image lies in the genuine marked component
core. The literal core root isomorphism and C106--107 identify that local
image with the standard B4 on the four colliding roots. Consequently the
generic knot-group action factors through its B4 root epimorphism. By the
preceding equality of knot-group actions, the original E6 factor action
also annihilates this root kernel. No such factorization was
assumed for the original action; no global tuple-root factorization follows.

Take one actual retained branch test S_E in the original local frame.
Choose actual local conjugator lifts for the three standard half twists
of the B4 chain, as in C106--107. This defines three transported retained
tests R_(E,1),R_(E,2),R_(E,3) on Omega and the component test set

    A_(i,p)=R_(E,1) intersect R_(E,2) intersect R_(E,3),
    t_(i,p)=|A_(i,p)|                                  (2)

when D_i has its E6 at p. All three are slice/conjugate views of ONE
analytic branch. The matched knot-group action and peripheral retention
make these sets equal to the generic core's corresponding equivariant
triple tests. Other deletion coordinates preserve S_E, as in C168, so they
do not alter this comparison.

If no other global component passes through p, C31/C67 and the local B4
image identify the ACTUAL fibre count n_p with t_(i,p): the triple is
fixed by the whole local image, and single-branch retention is constant
on a local fixed degree-one section. At a mutual point t_(i,p) remains a
component TEST count; it is not asserted equal to the full source fibre.
Smooth/cusp/node test sets retain their definitions from C164.

## 4. The exact mutual correction still has the same sign

Let k_p count distinct GLOBAL components through an original mutual point.
For every incident component use its smooth single test, cusp/node pair,
or E6 triple (2). The full original-source Euler correction is

    C_p=mu*(k_p-1)+n_p-sum_(i:p in D_i) t_(i,p).         (3)

Decompose Omega into actual local source orbits O_y. A retained point y
is a singleton retained by every test and contributes zero to (3).
At a missing point C126 gives a unique missing analytic source branch,
whose image is one target analytic branch belonging to one component o(y).
Every other analytic branch test retains all of O_y.

This includes an E6 belonging to a component i!=o(y): its branch test is
full on O_y, and each of its three conjugating paths is in the actual
local group, which preserves O_y. Hence all three tests, and their
intersection A_(i,p), retain the WHOLE orbit. The same is true for the
other component tests. For the owning component, whether smooth, cusp,
node or E6, put a_y=|A_(o(y),p) intersect O_y|>=0. Its contribution is

    (k_p-1)|O_y|-[(k_p-1)|O_y|+a_y]=-a_y.

Thus exactly

    C_p=-sum_(missing y over p) a_y<=0.                (4)

No assumption about independence of branch actions is made. An E6 adds
one normalization point and one analytic branch, not three. Formula (3)
uses k_p, while the intrinsic normalization ledger already accounts for
all cusps, nodes and E6 points of each component. Contact multiplicities
do not enter (3); no fibre count at the generic target is being used.

## 5. Intrinsic arithmetic and representation-level completion

Compose each G_epsilon core inclusion with rho_epsilon to obtain
alpha_i:B_(n_i)->Sym(Omega). Their images jointly generate the original
transitive image by (1). The transported retained systems and generic
full own-centralizers give equivariant test families R_(i,s), of original
retained degree d_i. No B_n subgroup of the original G_0 is assumed.

For a first-E6 component set r=n_i-1 and nu=binom(r-1,2). Its intrinsic
data are one E6, r-3 ordinary cusps, nu-1 ordinary nodes, and
beta=(r-1)^2-3 distinct normalization points over those singularities.
Using the original test sets, with pair cardinalities A (adjacent) and
B (disjoint) and triple cardinality C, its component ledger is

    E_i=mu*(nu-1)+(1-beta)*d_i+(r-3)*A+(nu-1)*B+C.

For the full standard chain let s_i(x) count failed retained tests and set

    W_i=sum_x (s_i(x)-1)(s_i(x)-2)/2
       =mu*nu-r*(r-2)*d_i+(r-1)*A+nu*B,
    C_E=mu-3*d_i+2*A+B-C.

C_E is the cardinality of the intersection of three consecutive MISSING
tests, by inclusion-exclusion. Exact subtraction gives

    E_i=W_i-C_E.                                       (5)

This is the reviewed C160--161 identity, now using the matched original
triple test (2). It is valid for an intransitive individual core and for
s_i=0; the latter contributes Q(0)=1.

There are nu-1>=2 ordinary intrinsic nodes since n_i>=5. At an original
such node C126 gives the union of its two actual branch retained sets as
Omega, even if additional components pass through it. Their transported
sets are a standard disjoint pair in alpha_i. Equivariance transports the
missing-set disjointness to all nonadjacent Artin tests. Thus s_i(x)<=2,
C_E=0, and

    E_i=|T_i|,  T_i=intersection_a R_(i,a)
              subset Fix(alpha_i(B_(n_i))).             (6)

For ordinary components the reviewed C149/C168 representation-level
calculation gives the identical result without subtracting C_E.

Use the full Euler stratification of the ORIGINAL source. Each component
is normalized by A1; its ordinary node count is the only normalization
identification affecting chi(D_i). An E6 is unibranch. Counting intrinsic
normalization points by beta_i, and mutual points by k_p, gives

    chi(X_0)=-mu*(h-1)+sum_i E_i+sum_(p original mutual) C_p
            =-mu*(h-1)+sum_i |T_i|-sum_(p,y missing) a_y. (7)

At an isolated intrinsic E6, §3 justifies n_p=t_(i,p); at a mutual one
its triple test is instead part of (3). This is the only new local-fibre
replacement needed for the source stratification.

A sheet in all T_i would be fixed by the jointly generating alpha_i images.
Transitivity with mu>1 excludes it. Hence sum_i |T_i|<=mu*(h-1), and
(7) gives chi(X_0)<=0. The actual plane has chi(X_0)=1, a contradiction.
No Euler characteristic or polynomial source is assigned to G_epsilon.

## 6. Nonmonic coefficients and exact boundary

For f_i=a_i*g_i with a_i!=0, the individual dilation
(a,b)->(a/a_i,b/a_i) identifies D_(f_i) with the monic model and leaves
the literal polynomial roots unchanged after division by a_i. It preserves
the first-E6 stratum, its knot-group/root-image marking, and all triple
retained tests. This transfers INDIVIDUAL finite core witnesses only;
different component dilations are not applied simultaneously to the union.

The C175--176 common-coordinate infinity ledger and separation proof use
degree, nonzero leading coefficient, fixed polynomial differences and
translated intrinsic germs. The first-E6 germ satisfies these same inputs,
as C162 already checks in the monic case. Add its literal translated E6
chart to the individual-branch construction in §2. The same nonmonic
good-locus, relative infinity, compact-core and common-fibre arguments
therefore apply. This proves the same extension for nonzero leading
coefficients, without adding a new coordinate change to the actual source.

The result covers any mixture of ordinary and exact first-E6 components,
including several first-E6 components meeting each other, but not multiple
E6 points on a single component or an unreviewed higher intrinsic profile.
Those classification and marked-component questions remain with Fable.

## 7. Frozen inputs and review handoff

SHA-256 hashes of the source files read (no new Git revision claimed):

* C106 local E6 image/triple adapter, independently reviewed by C107:
  `21c554eb30fcbb02274f373b2791a8536522d3a7db2d2ba694c3f583407390b3`;
  C107 `f0f9f75c40102f483db067214666923e9e5bdc03a9e5a696173be75c78c5d372`.
* C160 intrinsic extension:
  `ba11b760ba12b200651530ff9793262bfe37211548b529ecc1d859bfb8be9f3b`;
  C161 `e253559a4d5049c05fa030d9ec27a78c42922e18955fd802b961eb13f7754472`.
* C162 generic ordinary/first-E6 core geometry:
  `c0a32a71a68b018ea63c831f53a934584ec9731c326e432ae39a62735b24ce6d`;
  C163 `387039c37468286f92fbd9c6e9f7f285688f02f58d192628d6c8256436cee12c`.
* Repaired C168 action/retention gluing:
  `36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`;
  C169 `0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`;
  C170 `b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`.
* C171 mutual-perturbation geometry:
  `677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2`.
* C174 final ordinary arbitrary-contact composition:
  `c4966281a95bacb2709492afd6d102f6ca25a0db7ef811fcf458354f8655daf9`.
* C175/C176 nonmonic adapter and integrated review as read:
  `7313ca1048c8f21e05bd742be964fb69c6d15965feb6dd4f96a1766fe6b938d2` /
  `a27abe543e33cad082f2b8784700bb2721d6f05876ac247184492219f31bbd33`.

MODE / RESULT: AUTHOR COMPOSITION; the arbitrary-mutual-contact source
exclusion extends to mixtures of ordinary and exact first-E6 graph duals,
conditional only on the explicitly retained reviewed component/source
contracts. Fresh review must check §3's equality of knot-group actions
before the root-kernel/triple step, §4's triple-test orbit count, and the
translated E6 charts in §§2,6. No new computation or formal check was run.

NON-CLAIMS: no local T(3,4)=B4 assertion, special-group core embedding,
source over the generic perturbation, global tuple-root factorization,
source Euler descent, higher intrinsic classification or unrestricted JC2.

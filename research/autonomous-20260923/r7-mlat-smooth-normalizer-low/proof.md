# The excess-one transposition carrier has no finite link factors

23 September 2026. AUTHOR-PROOF; independent review required.
Owner: R7 actual-incidence Astra Low worker. This is a route obstruction,
not an exclusion of R7 or a construction of a Keller map.

## Claim and exact carrier

Let F:X=A2 -> A2 be a hypothetical noninvertible plane Keller map, and
pi:Y -> A2 its full finite normalizer, retaining the original X as its
dense open subset. Put Z=Y\X, with every missing component retained.
Assume the reviewed excess-one carrier: E=sum_(x in Z)(d_x-m_i)=1.
Assume the unique positive-excess point x0 has m_i=2 and its image
branch beta has analytic type A_(n-1), namely v^2=u^n with n odd.

**Theorem.** Y is smooth. Consequently every local link discriminant
group is zero, so componentwise MLAT cannot obstruct this carrier by
producing two noncoprime finite link factors, irrespective of the tubular
transport or the number of missing components.

This includes the assigned mu=6, H=S3, A2-cusp cell with a type-(3,4)
Gamma0 and a type-(2,s) partner. The theorem does not infer the global
polynomial type of Gamma0 from its local cusp. It also covers every
admitted A_(3k-1) cusp with k odd, on the same excess-one carrier.

Consumer: retire finite-link placement as an exclusion mechanism **on this
exact carrier**. It does not retire MLAT for other R7 carriers, higher
excess, or other singular branch types. The first checkpoint already has
zero groups, so a global permutation search for their placement is moot.

## Established inputs

1. Theorem A and its scoped review at
   `research/coord-20260922/genus-drop-attack/proof.md` and
   `review-theoremA-sonnet/review.md`: the full missing curves are disjoint
   and unibranch; their normalizations are A1.
2. `research/coord-20260922/bb3-s1s3-excess-one-review/review.md`:
   G3/S1/S3 and L1/L2 are IPWS at their stated source scope. There is one
   x0 with d_x0=m+1=3, every other x in Zi has d_x=m_i, and nu_i=1.
   The x-orbit representation factors through the complement of the one
   image branch C_x, even when other target branches meet its image point.
3. Orevkov 5.2 at the reviewed scope in
   `research/coord-20260922/zero-excess-orevkov/review-opus/review.md`,
   section 1: d_x=m_i makes C_x smooth. This is the existing quoted
   interface; its proof and Stein-model comparison are not re-audited.
4. MLAT and its fresh review in
   `research/autonomous-20260923/lat-multiple-missing-low/`.

No passport is used as a substitute for a normalizer. All statements below
are about the actual pi and its connected local normalization germs.

## 1. Every zero-excess local germ is smooth

For x in Z other than x0, the preceding inputs give d_x=m_i and C_x
smooth. Take analytic target coordinates (a,b) with C_x={a=0}. The local
finite cover away from C_x is connected and its group factors through
pi1(B\C_x)=Z. Its transitive degree-m_i action is therefore the single
m_i-cycle action. The model

    (s,t) -> (s^m_i,t)

has exactly that covering. A finite normal extension across the branch
divisor is unique: it is the integral closure of the analytic target ring
in the function field of the cover. Hence the actual germ (Y,x) is the
smooth model. This includes m_i=1. Extra target branches do not alter the
argument: their meridians act trivially on this particular local orbit,
by L1. At every point of X, Y is smooth because X is the original open A2.

## 2. The positive-excess germ is smooth as well

Write n=2h+1. The knot-group meridians a,b for beta satisfy

    (ab)^h a = (ba)^h b.

Their images on the connected degree-three orbit O_x0 are transpositions.
They must be distinct: if equal, the generated action has an isolated
sheet and is not transitive. Up to simultaneous conjugacy they are (12)
and (23). With c=ab of order three, the relation is equivalent to c^n=1,
so n=3k, with k positive and odd. There is just one such transitive
permutation representation up to conjugacy, since any ordered pair of
distinct transpositions in S3 is simultaneously conjugate to this pair.

Consider the explicit finite analytic map from a smooth plane

    pi_k:(u,z) -> (u,v)=(u,z^3-3u^k z).

It is finite of degree three, since z satisfies the monic cubic
z^3-3u^k z-v=0. Its discriminant is 27(4u^(3k)-v^2); rescaling v gives
the required A_(3k-1) branch. Away from the branch it is a connected
degree-three covering: the complement of an analytic curve in a small
connected normal surface germ is connected. Generic ramification is
simple, so its meridian is a transposition; thus its local action is the
unique transitive S3 action just described. The uniqueness of normal
extension therefore identifies the actual (Y,x0) with the smooth source
(u,z) of pi_k. For k=1 this is the ordinary cubic fold cusp.

The ramification curve is z^2=u^k. It can itself be singular for k>1;
that does not make its ambient normalizer singular. It is essential not
to confuse the target cusp, or a singular ramification curve, with a
surface singularity contributing a finite link discriminant.

Sections 1 and 2 cover every point of the full Y. Thus Y is smooth. QED.

## 3. Incidence table and complete transport scope at mu=6

At the assigned carrier, Gamma0 and Gamma1 each have a single transposition
as generic meridian. A nontrivial inertia cycle comes from one generic
point of a missing curve. Consequently each Gamma_j has exactly one
ramified missing curve Z_j of index two and residue degree one. The
source budget is mu-1=sum_i m_i nu_i+E, so 5=2+2+1 leaves no further
missing curves, including index-one or inactive missing curves. Thus the
**full** complement is Z0 disjoint union Z1.

| Actual source location | Local orbit action | Incident inertia | Global missing class | H1(link;Z) |
|---|---|---|---|---|
| x0 over the cusp branch beta | S3 on three sheets | distinct transpositions (12),(23) in a local frame | Z0 | 0 |
| x in Z0, x != x0 | C2 on two sheets | one transposition | Z0 | 0 |
| x in Z1 | C2 on two sheets | one transposition | Z1 | 0 |
| x in X | trivial one-sheet action | none | no missing class | 0 |

Several rows may occur over the same target point, for example when a
smooth branch also passes through the cusp image. They remain different
source points and local orbits. The entire local target group acts on the
disjoint union of these orbits; the table does not multiply their degrees
or replace them by one orbit.

For completeness, retain every loop in the punctured normalization of
Gamma_j and every tubular longitude. Its action on inertia cycles carries
the unique nontrivial cycle to itself, because there is exactly one such
cycle. In a fixed tube frame with meridian (12), its transport lies in
C_S6((12))=C2 x S4. Its S4 action on fixed sheets is unrestricted here;
we do not acquire it into a smaller subgroup, set it to the identity,
or assert invariance of a common fixed core. Connector changes conjugate
the complete marked action. None can create a singularity of Y or a
nonzero group in the last column. This universal argument covers every
possible complete tubular action of the actual source, without inventing
a particular global monodromy representation.

## 4. Scope and controls

This is a source-conditional obstruction to the proposed MLAT task,
stronger than a passport countercontrol: if any actual Keller source in
this carrier exists, its finite link groups are all trivial. It proves
neither existence nor nonexistence of that source. No fully marked
counterexample to JC2 is offered.

The tube-longitude and fixed-core controls remain valid: longitudes may
act on the four fixed sheets, and no claim here removes that action.
The original-plane hypotheses enter through the reviewed excess-one
structure and Orevkov's surface statement. No three-dimensional control
is declared invertible, and no dimension-free inversion argument is made.

The finite normalizer's smoothness may have other consumers, but MLAT's
finite-discriminant consumer is vacuous. The next distinct attack must
use global smooth-normalizer topology, the original retained plane, or
the complete complement monodromy, rather than searching for nonexistent
surface link factors. No such exclusion is asserted here.

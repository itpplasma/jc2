# No-deficit node germs are cyclic; cusps require different information

19 September 2026. AUTHOR-PROOF; independent review required.
Initial main: fcc19ee2918f1fff8b9777e86399ec4ff3556532, preserving reviews
124--126 and the subsequent key-form scope review 128. This continues the
actual-source survivor approach rather than asserting that missing/retained
coexistence is always impossible. All CAS and gate execution belong to Luna.

## 1. Exact statement at an ordinary node

Let F:A2->A2 be a polynomial Keller map, X=A2 subset Y its finite normal
extension, and D the exact nonproper divisor. Suppose p is an ordinary node
of D, with exactly two smooth transverse analytic branches. Choose target
coordinates U,V at p with D={UV=0}. For each q in pi^-1(p), the connected
finite analytic germ (Y,q)->(A2,p) is, up to analytic isomorphism over the
fixed target, of one of the forms

    U=s^e, V=t,        or        U=s, V=t^e,
    e>=1.                                                   (1)

In particular Y is smooth at every point above this node. On the whole
local sheet set, the two meridian permutations sigma,tau have disjoint
supports. This is an ACTUAL KELLER SOURCE consequence of the retained-sheet
theorem in review 124; it is false for arbitrary finite normal covers.

The conclusion is a classification of compatible node germs, not an
exclusion of nodes or of missing/retained intersections.

## 2. Normal germs and local monodromy orbits

Take a sufficiently small target polydisc and its complement U*=Delta* x Delta*.
The finite map is etale there, because its ramification away from X maps into
D and it is etale on X. A normal complex analytic surface is locally
irreducible. Removing a divisor from a sufficiently small connected normal
germ leaves a connected open set. Thus the connected pieces of the finite
cover over U* correspond to the points q in the central fiber, and their
sheet sets are the local monodromy orbits O_q.

Equivalently, one may use the uniqueness of finite normal extension of a
finite unbranched analytic cover: decomposing the cover into its connected
pieces decomposes the finite normal extension into its local factors. This
is the Riemann--Stein normal-extension statement, not an assumption that Y
itself is smooth. Review this analytic adapter separately from the group
calculation below.

The fundamental group of U* is Z^2. Its generators are positive meridians
of U=0 and V=0. Hence sigma and tau commute, and their generated action is
transitive on each O_q.

By review 124 every q lies on at least one ACTUAL retained prime. At the
generic point of that prime the map is etale, so its ramification index is
one. The usual transverse-disc description of inertia then supplies a fixed
sheet of sigma or of tau in O_q. Tangential covering degrees do not change
this: an index-one prime supplies one-cycles at generic transverse points.

If sigma fixes a sheet o in a transitive orbit of the abelian group generated
by sigma,tau, then it fixes every sheet g(o), since sigma g(o)=g sigma(o)=g(o).
Thus on O_q one of sigma,tau is the identity. The other alone is transitive,
so it is a single e-cycle. In particular their supports are disjoint, even
when the two target branches belong to one globally irreducible curve.

## 3. Recover the analytic germ, not just its permutations

If tau is the identity and sigma is an e-cycle, the connected covering of
U* is classified by the sublattice e Z x Z in Z^2. It is isomorphic over U*
to (s,t)->(s^e,t) on (Delta*)^2. The finite normal extension of this standard
cover is the smooth germ C{ s,t }, with U=s^e,V=t. Uniqueness of the finite
normal extension gives (1). The other case is symmetric. For e=1 both
meridians are identity and the local map is an analytic isomorphism.

This proves smoothness as a consequence; it was not inserted as an input to
the local-monodromy statement.

## 4. What survives, with exact labels

In a factor U=s^e,V=t with e>1, the prime s=0 cannot be retained: its generic
ramification index is e. Thus it is missing. The retained-sheet theorem forces
t=0 to be retained. The two divisors meet at q, and this is COMPATIBLE.
The exact retained ideal of the companion packet 01 is J_k=(t^k).
The trace dual is (e*s^(e-1))^-1 C{ s,t }, and

    t^k in (s^(e*k),t^k) * S^vee

for all k. For every centered valuation,

    v(t)>=min(e*v(s),v(t)).

There is no positive deficit to find here. The symmetric factor is the same.
The R25 separate-cyclic semilocal model therefore survives every assertion.

When e=1, at least one axis is retained. An unramified prime may still be
missing because the open X need not contain every unramified point of Y.
Do not label both axes retained merely from e=1. The residue theorem forbids
both axes being missing through q; it allows exactly one missing axis or none.

A local search attempting to exclude every intersection of a missing and
retained divisor would therefore target a statement contradicted by the
mandatory compatible models. Any further obstruction must use transport,
source global sections, other singularities or infinity.

## 5. Unibranch local periods: the obstruction really disappears

For a reduced plane-curve germ with r analytic branches, its link in S^3 is
a disjoint union of r circles. Alexander duality gives

    H_2(S^3 minus link;C)=C^(r-1).                    (2)

The punctured local complement has the same homotopy type as the link
complement. In particular a unibranch cusp has no ordinary local two-cycle
on which to reproduce the multibranch residue-period contradiction.

This does not assert that its Milnor/Jacobian algebra is zero. That algebra
has a residue pairing for the functions f_U,f_V, but the poles and cycles
there are different. An exact two-form whose primitive has poles only on
f=0 is not automatically a class paired nontrivially by that Jacobian algebra.
A new source-to-pairing map would have to be supplied. Thus the earlier chat
suggestion to replace (f,g) by (f_U,f_V) is NOT a proved or presently justified
unblocking mechanism. Local systems, relative cycles and global transport
remain possible; the ordinary local period is the wrong observable.

## 6. Concrete cubic cusp cover retaining exactly the missing difficulty

Use the finite map of planes

    pi(u,v)=(U=u, V=v^3+u*v).

Its determinant is u+3v^2, and its discriminant pulls back as

    4U^3+27V^2=(u+3v^2)^2*(4u+3v^2).                (3)

The ramified curve E={u+3v^2=0} and the retained companion
C={4u+3v^2=0} are smooth and tangent at the origin. Their intersection
multiplicity is 2. Remove E. The resulting source is

    X'=A2 minus E ~= A1 x G_m,

via e=u+3v^2 and v. The restricted map is etale, but X' is NOT A2: it has
the nonconstant unit e and fundamental group Z. Its degree-three cusp
monodromy uses transpositions (12) and (23). Each fixes a sheet, but no sheet
is fixed by both. The braid relation is satisfied; transitivity is genuine.

This supplies a finite algebra and a global etale near-example, not merely
a permutation shadow. It is not a polynomial Keller counterexample because
of its source and determinant. Any cusp theorem proposed for the actual
source must use something that this X' fails, rather than simply asserting
that a cusp switch is impossible.

Equation (3) is a written polynomial identity, not a claimed CAS run. Luna
should independently replay it and the source isomorphism if it uses the
control in a checker.

## 7. Luna tasks with smaller parents

NN-1 REVIEW: prove the connected-normal-germ/local-orbit correspondence and
index-one fixed-sheet implication with an explicit analytic extension theorem.
NN-2 REVIEW: check the abelian orbit argument and normal extension to (1).
After acceptance this closes the old RS-3 adapter at ordinary nodes.
NN-3 TEST: add degree-uniform cyclic controls, e=1 missing-label cases, and
(3) to the existing topology/trace tests. No enumeration up to arbitrary N.
NN-4 DISCOVER: carry actual retained labels and transports along the global
normalization of D. Determine which cusp or infinity transports can change
these node-local cyclic blocks while keeping the same source algebra.
NN-5 DISCOVER: use a genuine global invariant (source units, source fundamental
group, section algebra or branch-normalization gluing) to distinguish X' from
A2. Passing local traces alone is not enough.

Primary background checked: Hatcher, Algebraic Topology, Theorem 1.38 for
connected covers and Corollary 3.45 for Alexander duality; the normal-extension
framework is described in V.S. Kulikov, On irreducible germs of generic
morphisms, Sbornik Math.217(4) (2026), section 0.1. Only its general normal-
cover extension interface is used here, not its special generic/projective
classification theorems.
https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf
https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf
https://doi.org/10.4213/sm10347e

No full JC2 conclusion, all-singularity classification, gate PASS or historical
novelty claim is made. The mathematical candidate and the classical adapters
require independent review before promotion.

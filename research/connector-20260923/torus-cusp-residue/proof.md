# Smooth one-branch torus-cusp germs: arbitrary local residue degree

23 September 2026. **AUTHOR-PROOF; independent topology/source review required.**
Source snapshot: `itpplasma/jc2@42bdf64d9322c448611fa3f9e0c0bd02578f143f`.
Pre-publication refresh: `1e5f3526dd90cd4f1ed56d4eee5c68669f526500`.
This is an additive contribution. It changes no authoritative proof status.

## 1. Exact contract and result

Let pi:(S,z)->(C^2,0) be a finite holomorphic germ, where S is smooth at z.
Assume its ramification divisor is exactly (e-1)M, e>=2, for one SMOOTH
irreducible curve germ M. Its reduced branch image C has one Puiseux pair
(p,q), 2<=p<q, gcd(p,q)=1. Other unramified components of pi^{-1}(C) are
allowed and need not be smooth. Let k>=1 be the degree of M->C^nu at z,
and let N be the local degree of pi. Thus a generic meridian has cycle
partition e^k 1^a, where a=N-ek. No degree-one hypothesis is imposed on
M->C^nu or on the other preimage curves.

**Theorem LC-k.** There are positive integers alpha,beta satisfying

    alpha divides p OR alpha divides q,
    gcd(alpha,beta)=1,       beta divides e,
    alpha*e = beta*((p+q)*k-1),                         (1)
    N = p*q*k^2*beta/alpha
      = p*q*e*k^2/((p+q)*k-1).                         (2)

The order of the target regular-fibre permutation on the local sheets is
c=k*beta. The surplus on this local summand is

    N-ek = e*k*((p*q-p-q)*k+1)/((p+q)*k-1).             (3)

These are NECESSARY conditions, not a sufficiency/classification assertion.
No global Keller map, arbitrary source realization, or JC2 conclusion is
claimed. The smoothness of BOTH S and the single ramification curve M is
load-bearing. An integral homology-sphere link alone does not suffice.

For an ordinary (2,3) cusp, (2)-(3) become

    N = 6*e*k^2/(5*k-1),   surplus = e*k*(k+1)/(5*k-1).

In particular k=1 recovers the reviewed LC smooth rule N=3e/2. The new
local scope is k>1, including an entire cluster of k ramified meridian
cycles. The existing LC proof/review explicitly assumes one such cycle.

## 2. The actual local cover and its peripheral cycles

Take adapted small links of the finite map. The target pair is the
positive torus knot T(p,q) in S^3; the source link is S^3 because S is
smooth. The link of M is an UNKNOT because M is smooth. Finite-map conical
structure identifies the complement cover with the connected finite
cover of the torus-knot exterior specified by local monodromy. This is
the same link/finite-normal-completion interface used in the reviewed LC.

Write m for a positive meridian and h for the regular Seifert fibre.
On the target boundary torus h has preferred-longitude coefficient one:

    h = lambda * m^(pq).

The centrality of h in the torus-knot group and transitivity of the local
sheet action imply that rho(h) is semiregular: every orbit has a common
length c. Indeed, if a power fixes one sheet, centrality makes it fix all.
The a fixed sheets of m form an h-invariant set, so c divides a.

There are k nontrivial m-cycles, each of length e. The longitude permutes
these cycles in ONE k-cycle: they are the k nearby points of the same
irreducible local ramification curve over C^nu, and its local curve map
has degree k. Since multiplying by m^(pq) does not change the action on
m-cycles, h has the same k-cycle action on their set. Its kth power on one
e-cycle commutes with that e-cycle and is therefore a power of it, of
some order beta dividing e. Consequently

    c=k*beta.                                           (4)

This is the place where k cannot silently be set to one. The peripheral
subgroup <m,h> is transitive on the ek ramified sheets; it corresponds to
ONE source boundary torus, not k independently filled source tori.
The other a sheets give a/c retained boundary tori.

## 3. Extend the lifted Seifert fibration; keep the unknot marking

A finite cover of a Seifert manifold inherits a Seifert fibration. Its
regular fibre maps to h with degree c; the degree of its base-orbifold
cover is n'=N/c. Upstairs cone orders inherited from the two target
exceptional fibres divide p or q.

Fill the boundary tori by the ACTUAL meridian fillings of the finite germ.
On a retained torus, the index of the boundary lattice is c. The filling
m and the lifted fibre h^c have determinant c in the target basis, so
they intersect once upstairs and the filled core is regular.
On the ramification torus, the lattice index is ek. The filling m^e and
h^c have target determinant ec, so their upstairs intersection is

    ec/(ek)=c/k=beta.

The fibration therefore extends over the source link S^3. Its distinguished
M-core is a fibre of multiplicity beta. All other exceptional fibres are
inherited from the p- or q-fibres.

Recall the precise standard S^3 classification: an oriented Seifert
fibration is equivalent, up to orientation sign, to a weighted circle
action with two coprime multiplicities. Nonexceptional fibres are torus
knots of that coprime type; they are unknotted exactly when at least one
multiplicity is one.

It follows that there is AT MOST ONE inherited exceptional fibre:
if beta>1, the distinguished M-core already uses one of at most two
exceptional fibres; if beta=1 and two inherited orders A,B>1 remained,
M would be a regular T(A,B) knot, not an unknot. Let alpha be the remaining
inherited order, or alpha=1 when there is none. Thus alpha divides p or q,
and gcd(alpha,beta)=1. The source fibration has weights (alpha,beta),
with the M-core distinguished. This is stronger than merely requiring
H_1 of the filled cover to vanish.

## 4. Determine N without a branched Euler-scaling assumption

Choose two distinct regular fibres L,L' in the target, away from the
branch knot and both exceptional fibres. They have linking pq. Each
preimage is a union of n'=N/c regular source fibres. Two regular source
fibres have linking of absolute value alpha*beta, with a common sign.
The total oriented preimage links satisfy

    lk(pi^{-1}L,pi^{-1}L') = N*lk(L,L') = N*p*q.        (5)

Here is the transfer justification of (5). Extend the oriented finite
link map over the local ball neighbourhood. Choose transverse spanning
2-chains for L,L' whose mutual intersection points avoid the branch
curve. Pullback chains bound the total unweighted preimage links; at a
mutual intersection away from the branch there are N positive-degree
preimages. The resulting intersection pairing multiplies by N. One may
instead choose the two weighted homogeneous orbit discs of the model
torus branch and transfer their relative classes; the same local
intersection-degree formula gives (5). This is an oriented-branched-cover
linking statement, not an assertion that the original nonproper Keller
map is a covering of a ball.

Every component pair on the left has the same linking sign. Equation (5)
fixes that sign to positive. Therefore

    (N/c)^2*alpha*beta=N*p*q,
    N=c^2*p*q/(alpha*beta)=p*q*k^2*beta/alpha.           (6)

This avoids applying a theorem for UNBRANCHED closed Seifert covers to a
branched completion without checking its fillings. The usual rational
Euler-number computation gives the same value, but is not needed here.

## 5. Determine e from the exterior base Euler characteristic

Remove again the one M-core and the a/c retained regular cores from the
source Seifert S^3. Its base has genus zero, 1+a/c boundary circles, and
at most one cone of order alpha. Its orbifold Euler characteristic is

    2-(1+a/c)-(1-1/alpha) = 1/alpha-a/c.

This formula remains valid at alpha=1. The base cover of the target
D^2(p,q) has degree N/c. Multiplicativity of orbifold Euler characteristic
for that honest exterior cover gives

    c/alpha-a = N*(-1+1/p+1/q).                         (7)

Substitute a=N-ek and (6), then cancel the positive k:

    c/alpha+ek = N*(p+q)/(pq),
    alpha*e = beta*((p+q)*k-1).

This proves (1)-(3). All constructions refer to the same local summand
and its distinguished ramification core. There is no independent
rewhiskering, no new source surface, and no global central-fibre claim.

## 6. A finite arithmetic filter at every normal index

For fixed e,p,q set D = positive divisors of p or of q. A necessary list
of possible k is obtained by looping over r|e and alpha in D and retaining

    k=(alpha*r+1)/(p+q) in Z_{>=1},
    beta=e/r, gcd(alpha,beta)=1,
    p*q*k^2*beta/alpha in Z.

The loop is finite WITHOUT a guessed bound on k; in particular
k <= (max(p,q)*e+1)/(p+q). An empty list excludes such a smooth local germ.
It does not exclude an arbitrary singular-normalizer germ.

For ordinary cusps the first lists are

    e=2: {1}; e=3: {2}; e=4: {1}; e=5: empty;
    e=6: {1,2}; e=7: {3}; e=8: {1,5}; e=9: {2};
    e=10: {1}; e=11: empty; e=12: {1,2,5}.

Necessary arithmetic entries are not all asserted realized. In particular
this is not a replacement for the finite-germ existence problem.

## 7. Exact models and controls

(1) The fold sequence of the reviewed LC realizes k=1, all even e, and
N=3e/2. The rank-one integral models over T(m,(e-1)m+1) give k=1, N=q.

(2) With source variables u,v, the polynomial germ

    P=v^4+u*v,
    Q=v^6+(3/2)*u*v^3+(3/8)*u^2

has Jacobian -(3/4)u^2, a single smooth ramification line, k=2 onto the
ordinary cusp, and local degree 8. Here (e,k,alpha,beta)=(3,2,3,1).
This is NOT covered by a one-meridian-cycle hypothesis.

(3) A higher-residue model is

    P=v^6+u*v^4+(5/8)*u^2*v^2+(3/32)*u^3,
    Q=v^9+(3/2)*u*v^7+(21/16)*u^2*v^5
          +(35/64)*u^3*v^3+(63/512)*u^4*v.

Its Jacobian is (567/16384)u^6; its restriction to u=0 is (v^6,v^9),
so k=3; and dim C[u,v]/(P,Q)=27. The ramification line is smooth and
(e,k,alpha,beta)=(7,3,2,1). This directly refutes extending the special
index-three global bound f<=2 to all indices on local geometry alone.
The model itself is finite, not Keller: its etale locus is u!=0 and
has Euler characteristic zero. Its sole boundary cost is 27, not the
26 permitted for an original-plane degree-27 source.

(4) Cyclic covers of a cusp with a singular source can have integral
homology-sphere links but not S^3. The theorem must not be applied there.
Likewise, several intersecting ramification branches violate the one-M
hypothesis; the S_3 discriminant cover is not a control satisfying it.

## 8. Dependencies, literature, novelty and review gates

Repository predecessor read in full: `research/coord-20260922/w11r3-row8c-cusp-orbit-lemma/{proof.md,review-opus/review.md}`.
Its reviewed theorem assumes global f=1 and hence k=1. That local finite-
normal-completion interface is retained; sections 2-5 redo the peripheral
lattice and filling with k arbitrary. ADM `02-result.md`, D1-D3, provides
only index-two/three exact admission and finite index-four/five tests;
it is not used to infer this all-index result.

Primary background checked: B. Albach and H. Geiges, *Surfaces of Section
for Seifert Fibrations*, Arnold Mathematical Journal 7 (2021), 573-597,
sections 5.6.2 and 7.1, DOI 10.1007/s40598-021-00184-w. These give the
weighted-circle-action S^3 classification, exceptional multiplicities,
and regular torus fibres. The proofs above spell out their use for the
distinguished UNKNOT core and the actual meridian fillings.
S. Yu. Orevkov, *On germs of mappings C^2 -> C^2*, Sbornik Mathematics
217(4) (2026), 572-582, DOI 10.4213/sm10389e, section 1 (A2), assumes
componentwise bijectivity of the full cusp pullback. That theorem is NOT
silently imported when k>1; its conditions differ. Historical novelty of
this numerical consequence has not been certified.

First adversarial review gates: (i) one peripheral orbit of size ek and
c=k*beta; (ii) the upstairs filling intersection beta; (iii) the use of
M smooth to exclude a regular nontrivial torus-knot core; (iv) the transfer
linking formula and its sign; (v) the ORIGINAL source applicability in
the separate global note. Finite checks do not prove these topological
steps. An author cannot independently review this argument.

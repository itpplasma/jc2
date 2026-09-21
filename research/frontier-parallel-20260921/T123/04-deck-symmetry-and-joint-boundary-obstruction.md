# Euler, retained deck symmetry, and simultaneous boundary obstructions

21 September 2026. Independent T123 lane, AUTHOR-PROOFS; fresh review pending.
Source refresh: jc2@f4b236760b4c2ceae459d9d62cb2b89baa73e730.
C/65 and torsion/11 were unchanged since this lane's initial d85e402c pin.
The updated AGENTS.md explicitly records this lane's nonoverlapping scope.
No shared source/graph node is promoted by this file.

## 1. The retained deck obstruction needs T2, not T3

Let G act transitively on a finite sheet set Omega. At one based smooth
point of each component D_i fix its ACTUAL retained sheet subset R_i.
Use common based paths, so other retained tests are the corresponding
G-translates of the R_i. Define

    D_R = {tau in Sym(Omega): tau rho(g)=rho(g) tau for all g in G,
                                tau(R_i)=R_i for every i}.             (1)

Assume the actual local source-to-sheet adapter and stratified source-Euler
identity apply. In particular over each singular stratum a source point
corresponds to one sheet fixed by the entire local group and retained for
every incident analytic branch; omitted isolated points are not allowed.
Then

    |D_R| divides chi(X).                                             (2)

Consequently chi(X)=1 forces D_R=1.

### Direct finite-set proof

The centralizer of a transitive permutation action acts freely on Omega:
if tau fixes w, it fixes rho(g)w for all g, hence every sheet. Therefore
every D_R-invariant subset has cardinality divisible by |D_R|.
Commutation and (1) imply that tau preserves every transported retained
set and the fixed-sheet set of every local subgroup. It therefore preserves
their intersections. Thus all actual local fibre counts, the retained
degrees along smooth divisor strata, and mu=|Omega| are divisible by |D_R|.
The stratified Euler formula is an integral linear combination of exactly
these counts. This proves (2).

This proof does not require a Galois source, a braid-group presentation,
ordinary singularities, or an abstract reverse reconstruction of X. It does
require the full local source-counting adapter just stated. Replacing a
fibre count by a count of non-singleton local orbits would break the proof:
a free deck action on sheets need not act freely on their orbit set.

### Geometric interpretation, under an actual etale source

A commuting sheet permutation is a deck map of the complement cover. It
extends to the finite normalization by integral closure. If it preserves
all retained primes it preserves the actual open source. Such a finite
source automorphism over the target has no fixed point unless it is the
identity: etaleness gives a local inverse at a fixed point, forcing local
identity, hence global identity on the connected source. The finite free
quotient therefore also gives Euler divisibility. This interpretation is
not needed for the direct proof above and does not assert that every
abstract marked record reconstructs a smooth etale source.

## 2. T2 kills central Seifert fibre monodromy at exact scope

Suppose the WHOLE actual target link exterior E is Seifert with orientable
base, its inclusion induces a surjection pi_1(E) -> G, and its regular fibre
h maps into every actual component peripheral image Gamma_i. Then

    chi(X)=1  =>  rho(h)=1.                                          (3)

Indeed h is central in pi_1(E), so its image is central in G. Thus rho(h)
commutes with rho(G). Peripheral invariance of each R_i makes rho(h)
preserve that set. It is an element of D_R, which (2) makes trivial.

The peripheral hypothesis is geometric, not a numerical passport claim.
When the actual boundary torus of each component is carried into its
oriented normal-circle bundle along the smooth end of D_i, the fibre loop
on that torus supplies it. Its slope need not be computed: every torus
loop belongs to that peripheral image. The actual exterior-surjectivity
input is C/74--83; it is not an arbitrary chosen epimorphism.

In particular, in that actual Seifert-exterior situation all regular-fibre
orbits have length N=1. This applies to an irreducible torus-knot exterior
at infinity when its actual inclusion/peripheral identification is supplied.
It does NOT apply automatically to a Seifert subpiece of a general
multi-piece graph manifold: its fibre need not be central in the entire
complement group. Nor does N=1 imply mu=1.

Packet 02's lifted beta formula then becomes beta'=beta modulo alpha'.
Its degree-10 example has N=1 and trivial retained deck group, yet fails
the new T3 twisting test. Thus the new test is not subsumed by (3).
The degree-13 example has N=1, trivial retained deck group, and an embeddable
exterior. It is a residual control, not a source realization.

## 3. Integral compact-core facts, without assuming affineness first

Let W be a compact connected oriented smooth 4-manifold with nonempty
CONNECTED boundary Z. Assume pi_1(W)=1. Then

    H_3(W;Z)=H_4(W;Z)=0,
    H_2(W;Z) is free abelian,
    chi(W)=1+b_2(W).                                                  (4)

Here Z as a coefficient symbol means the integers; the boundary remains Z.
Proof: the long exact homology sequence of (W,Z), using H_1(W)=0 and
H_0(Z)->H_0(W) an isomorphism, gives H_1(W,Z)=0. Poincare--Lefschetz
duality gives H^3(W)=0. The integral universal coefficient sequence then
makes Ext(H_2(W),Z)=0, hence H_2(W) is free since it is finitely generated.
The cohomology sequence of the pair similarly gives H^1(W,Z)=0, so duality
gives H_3(W)=0. Nonempty boundary gives H_4(W)=0. Euler now gives (4).

If chi(W)=1, all reduced integral homology vanishes. Hurewicz, applied to
a first hypothetical nonzero higher homotopy group, and Whitehead for the
finite CW type of W imply that W is contractible. Its boundary is an
integral homology sphere, by the pair sequence and duality.

Thus in this precise compact-core category T1 plus Euler=1 implies
contractibility; T3 is still an additional fundamental-group-at-infinity
condition. No premature quasi-affine=>Stein or 2-complex claim is used.
If the boundary is disconnected, this argument changes: H_3(W) can be
nonzero. Connectedness is a stated premise, not hidden in Euler=1.

This repairs the integral homology bookkeeping needed to replace the
H_2=0 formulation of T2 by the Euler formulation. It does not supply
Fujita, Ramanujam, purity, or the existence of a correctly marked core.
For a contradiction starting from an actual hypothetical Keller source,
the forward source/core direction suffices; the reverse equivalence is
not needed to apply the obstructions in this lane.

## 4. Simultaneous boundary quotient, not just one piece at a time

Suppose the ACTUAL closed connected boundary Z is decomposed along
finitely many disjoint two-sided tori into compact connected pieces with
connected incidence graph Lambda. Select any of its Seifert pieces M_v
with orientable base; let the capped base orbifold be Bhat_v. All selected
pieces have at least one boundary torus. Then there is a surjection

    pi_1(Z) ->> F_(b_1(Lambda)) * (*_v pi_1^orb(Bhat_v)).               (5)

Proof: take the van Kampen presentation with one vertex group per piece,
one edge group per gluing torus, and stable letters off a spanning tree.
Kill every edge-group image and every unselected vertex group. The selected
vertex quotient is pi_1(M_v) modulo all its boundary-torus groups, namely
pi_1^orb(Bhat_v). All edge relations become trivial and the remaining
stable letters freely generate F_(b_1(Lambda)). Boundary inclusions need
not be injective; this is a presentation argument, not an assumption that
the tori remain incompressible after other attachments.

The simultaneous statement requires one genuine disjoint-piece
decomposition. It is invalid to sum obstructions from overlapping choices
of M_v as though they were independent vertices.

For a prime ell let k_(v,ell) count cone orders at v divisible by ell.
Abelianizing (5) over F_ell gives

    dim H_1(Z;F_ell) >= b_1(Lambda) + 2 sum_v g_v
                                  + sum_v max(k_(v,ell)-1,0).         (6)

For one capped base, its cone part is

    (direct_sum_i Z/alpha_i) / <(1,...,1)>.

Modulo ell, only the k_(v,ell) divisible orders survive, with their one
sum relation when k>0. This proves the exact summand in (6). When g=0,
the finite integral order is product(alpha_i)/lcm(alpha_i), consistent
with the same prime-by-prime obstruction.

## 5. A joint T1/T2 Euler lower bound

Keep the hypotheses of (4) and the actual torus decomposition of Z.
The pair sequence identifies

    H_1(Z;Z)=coker[H_2(W;Z) -> H_2(W,Z;Z)].

The second group is H^2(W;Z), free of rank b_2(W). Consequently

    dim H_1(Z;F_ell) <= b_2(W)=chi(W)-1.

Together with (6):

    chi(W)-1 >= b_1(Lambda) + 2 sum_v g_v
                                  + sum_v max(k_(v,ell)-1,0)         (7)

for EVERY prime ell. Hence T1 plus T2 forces the graph to be a tree,
all selected base genera to vanish, and the cone orders at each selected
vertex to be pairwise coprime. These are simultaneous source-Euler
obstructions, not merely an independently stipulated T3 test.

T3 further forces each factor in (5) to be trivial. For instance (2,3,5)
has no abelian obstruction, but its triangle group maps onto A5 via
(12)(34) and (135), whose product has order five. Thus its nontrivial
perfect quotient excludes S^3 although (6) sees no contradiction.
Finally packet 01's beta congruence adds a further T3 obstruction when
exactly two coprime cones remain and (5) is already trivial.

## 6. Exact finite controls and limitations

`check_t123_seifert.py` verifies (6)'s cone rank formula in 24 cases by
Gaussian elimination over F_2,F_3,F_5,F_7, including pairwise-coprime and
repeated-prime orders. Its modular/determinant cases and 13N cover controls
are documented in packet 02.

`check_t123_deck.py` computes the commutant of a transitive finite action by
propagating the image of one sheet. It then filters by all retained sets,
checks closure/inverses and freeness, and checks transported local counts.
For packet 02's 13N family at N=1,5,7,11,13, the computed retained deck group
is exactly <h>, of order N. All tested local counts are divisible by N.
The degree-10 control has retained deck order one. A regular C4 action with
a singleton retained colour reduces its commutant from order four to one,
showing why label preservation may not be dropped. Nontransitive input is
rejected rather than silently applying the one-image algorithm.

Executed with Python 3.13.5, standard library only; both checkers pass
byte-compilation. Deck-checker SHA-256:
`a98ebbda39f99c1132de99a0f386f8f8af22f2b93e786d5d545a189170fe0fff`.
Deck JSON-output SHA-256:
`0f3eae7a164f0fb44e8a9f2e3b24417e4e483c44f18d51368761e7858647e8e5`.
These are synthetic controls and self-checks, not a fresh independent
review or a reconstruction of an algebraic Keller source. No Sage/GAP/Lean
or repository-wide gate was run in this environment.

## 7. Actual universal residual after these results

None of (2), (7), or Theorem S proves that EVERY admissible mu>1 source
violates them. The surviving case includes records with trivial retained
deck group, N=1 when applicable, tree-shaped planar boundary decomposition,
pairwise-coprime cones, and the allowed two-cone beta residues. Even if
each boundary piece individually embeds in S^3, its ACTUAL assembly need
not be S^3; the gluing matrices and source realization remain essential.

The degree-13 example is deliberately kept: it passes the exterior-level
filters, not the complete three tests. Proving its (or every survivor's)
actual source impossible needs a source-forcing argument coupling T1/T2
to the complete gluing. It is not supplied by another declaration that the
three tests are necessary. The universal T123 terminal node remains OPEN.

## Primary inputs and provenance

Classical algebraic topology used in (4)--(7): Allen Hatcher, Algebraic
Topology, Theorem 3.2 (integral universal coefficient theorem, printed
p.195), Theorem 3.43 (Poincare--Lefschetz duality, p.254), Hurewicz Theorem
4.32 and Whitehead's theorem. The first two exact theorem pages were read
in the author's PDF and visually checked in this session:
https://pi.math.cornell.edu/~hatcher/AT/AT.pdf
The source-count interface is C/31 with C/62--67 scope; the actual boundary
and exterior adapters are C/65 with C/69--75 and C/74--83. Their applicable
hypotheses remain explicit. Equations (2), (3), (5), (7), and their
composition are derived here; novelty is unresolved, not asserted.

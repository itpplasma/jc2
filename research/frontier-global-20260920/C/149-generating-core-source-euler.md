# Generating ordinary braid cores force nonpositive source Euler characteristic

21 September 2026. DISCOVER / AUTHOR PROOF, pending fresh independent review.
Scratch only: no repository changes, theorem promotion, or computation claim.
Frozen research source: `fb905c64cfc23f919d5ac600d63f9a67a849a3bd`.

## 1. Result and source scope

For every fixed ordinary monic graph-dual polynomial f of degree n>=4,
there is T_f such that two vertical translates

    D_i={(-f'(t),t f'(t)-f(t)+b_i):t in C},  i=1,2,

with |b_1-b_2|>T_f cannot be the COMPLETE nonproper divisor of a plane
Keller map of generic degree mu>1. This excludes the transitive mixed-root
kernel sector too. It neither assumes nor proves that the tuple root map
is injective, or that the source action factors through it.

The new mechanism uses the FULL retained-label assertion of reviewed C126,
not just its moved-support consequence. For a generating family of h
ordinary braid cores it proves the stronger general implication

    connected cover of degree mu>1 with the stated source interfaces
             ==> chi(X)<=0.                             (T)

The actual plane has chi(X)=1. Neither C4 nor a quotient Euler identity is
needed. For two translates the concrete generation adapter is proved below.
The same construction works for any finite set of pairwise sufficiently
separated translates of this fixed f, when the union has only ordinary
mutual nodes and no triple points. An abstract h-core version is explicit
below; no extension to arbitrary small translation differences is asserted.

Source assumptions are exactly the actual finite-normalization/affine-open
interface of C31 and the full-SNC rational-boundary interface reviewed in
C126. The latter gives, in every common local frame at every ordinary node,

    R_u union R_v=Omega,                                (L)

where R_u,R_v are the ACTUAL retained branch sets. Cardinality, support
disjointness, or an arbitrary abstract permutation action cannot replace (L).

## 2. Abstract marked-core hypotheses

Let D=D_1 union ... union D_h have only ordinary intrinsic nodes/cusps and
ordinary transverse mutual nodes at smooth points, with no triple points.
Each D_i has normalization A1 and the ordinary degree-n_i graph-dual ledger

    r_i=n_i-1>=3,
    c_i=r_i-1,  v_i=binom(r_i-1,2),
    beta_i=c_i+2v_i=(r_i-1)^2.

Let G=pi_1(C2 minus D) act transitively on the actual cover sheets Omega.
Assume genuine subgroups B^(i)~=B_(n_i) in G satisfying:

* They jointly generate G; no commutation between them is required.
* Each contains its component's meridian, every intrinsic local cusp/node
  pair and the actual branch-retention transports, under the ordinary
  literal root marking. In particular, one intrinsic node pair is a pair
  of standard disjoint half twists up to simultaneous conjugation in B^(i).
* The actual peripheral group of D_i contains the full half-twist
  centralizer inside B^(i). Thus the actual retained set extends to a
  B^(i)-equivariant family R_(i,s) for every half twist s in B^(i).
* The actual cusp compatibility and local counts of reviewed C84--85 hold
  in these cores. Those arguments do not require the core action on Omega
  to be transitive.

These are geometric marking hypotheses, not merely isomorphism types or
properties of the images of peripheral groups in a quotient. Section 5
produces them for sufficiently separated ordinary vertical translates.

## 3. An intrinsic Euler contribution counts common retained core sheets

Choose an Artin chain g_(i,1),...,g_(i,r_i) in B^(i). Write R_(i,a) for
the corresponding retained sets and M_(i,a)=Omega minus R_(i,a). Put

    s_i(x)=#{a:x in M_(i,a)},
    T_i=intersection_(a=1)^r_i R_(i,a),
    Q(s)=(s-1)(s-2)/2.

The core's ACTUAL intrinsic Euler contribution is

    E_i=mu*v_i+(1-beta_i)*d_i+sum_(q intrinsic to D_i) n_q
       =sum_(x in Omega) Q(s_i(x)).                     (1)

Here d_i is the actual generic retained degree and n_q the actual retained
fibre count. The identity follows from C64 and C84--85: all cusp pair
intersections have the adjacent-pair cardinality, all node intersections
have the disjoint-pair cardinality, and their numbers equal the respective
numbers of adjacent/nonadjacent pairs in an Artin chain. It remains valid
when B^(i) has several orbits. In particular Q(0)=1 is retained.

Apply (L) at one intrinsic node of D_i. Its pair is simultaneously
conjugate in the core to (g_(i,1),g_(i,3)). The core's equivariant retained
family is the ACTUAL local family, so

    M_(i,1) intersect M_(i,3)=empty.

Every standard disjoint ordered pair is simultaneously conjugate to this
one. Equivariance transports the SET equality, yielding

    M_(i,a) intersect M_(i,b)=empty if |a-b|>=2.          (2)

Thus the missing indices at any sheet form a clique in a path, so
s_i(x)<=2. Since Q(0)=1 and Q(1)=Q(2)=0, equation (1) becomes

    E_i=|T_i|.                                         (3)

Every sheet in T_i is fixed by all core generators, hence

    T_i subset Fix(B^(i)).                             (4)

In fact equality holds: if x is fixed by B^(i), equivariance and conjugacy
of the Artin generators make membership in all R_(i,a) identical. The
alternative that x belongs to none violates (2), since r_i>=3. The weaker
inclusion (4) alone is enough for the contradiction. No classification of
finite braid actions, support-weight theorem, or pure-braid transitivity
is used here.

## 4. The whole-source ledger forces a common fixed sheet

Let N be the number of mutual nodes. The intrinsic data give

    chi(C2 minus D)=1-h+sum_i v_i+N,
    chi(D_i minus Sing D)=1-beta_i-N_i,

where N_i is the number of mutual nodes incident with D_i. Each mutual
node contributes once to N and twice to sum_i N_i. C31's actual-source
Euler identity therefore rearranges, before any quotient, as

    chi(X)=-mu*(h-1)+sum_i E_i+sum_(q mutual) A_q,       (5)
    A_q=mu-d_i-d_j+n_q
       =|Omega minus (R_(i,q) union R_(j,q))|.

The last equality uses the actual ordinary-node local fibre formula
n_q=|R_(i,q) intersect R_(j,q)|. By (L), A_q=0 at every mutual node.
Together with (3), equation (5) is exactly

    chi(X)=-mu*(h-1)+sum_i |T_i|.                       (6)

If a sheet lay in intersection_i T_i, it would be fixed by every B^(i),
therefore by G. Transitivity with mu>1 excludes this. Hence every sheet
lies in at most h-1 sets T_i, and

    sum_i |T_i|<=mu*(h-1).

Equation (6) proves (T). Equivalently, for X=C2 equation (6) would force
sum_i |T_i|=mu*(h-1)+1, so the elementary union bound supplies a common
fixed sheet, the contradiction. For h=2 this reads |T_1|+|T_2|=mu+1.

## 5. Actual cores jointly generate for sufficiently separated translates

Fix an ordinary f of degree n>=4 and write D_0 for its unshifted dual.
Choose a generic a=a_0 so f'(z)+a_0 has n-1 simple critical points with
distinct critical values. The vertical fibre then meets D_0 in r=n-1
distinct points. Choose a closed b-disc containing these points, a basepoint
on its boundary, and a geometric meridian basis of its punctured interior.

The vertical fibre group surjects onto pi_1(C2 minus D_0). More generally,
this holds for any plane curve whose defining equation is monic in b and
generically squarefree in b. Here is the required argument. Away from the
finite discriminant set S in the a-line, the punctures vary locally without
escape, giving a punctured-plane bundle. Its fundamental group is generated
by the fibre group and lifts of a meridian basis of C minus S. Choose a
compact a-disc containing S, a_0 and the basis paths. All b-roots are bounded
over that disc, so a sufficiently large constant b_infty gives a section
over the whole disc. The corresponding lifted base loops are nullhomotopic
in the total complement. The inclusion of the bundle locus into the full
complement surjects on pi_1: loops can be perturbed off the finite set of
vertical complex lines. Thus the fibre group alone generates. Changing the
fibre basepoint conjugates this conclusion.

The discriminant of f(z)+az+b has constant nonzero leading coefficient in
b and b-degree r; divide by that constant to make it monic. Consequently
the preceding argument applies. C79/C82 identify the one-component group
with B_n by its literal root map. Use the r chosen fibre meridians as a
finite generating set of this group. They admit a finite presentation:
start with an Artin presentation, express its generators in the fibre
meridians and the fibre meridians in the Artin generators, and perform the
corresponding finite Tietze changes. Choose nullhomotopy discs for its
finitely many relations in C2 minus D_0.

Enlarge this finite witness by the following actual target data:

* the closed b-disc as an ambient compact set, and its chosen fibre
  meridians in the complement;
* loops in the oriented normal bundle of D_0 representing a finite
  generating set of the full half-twist centralizer (C70/C77), plus their
  based homotopies to words in the presentation;
* small intrinsic cusp/node neighborhoods, their meridian paths and
  actual normalization-branch connectors, with their based homotopies to
  the literal marked core words used by C84/C85.

Only finitely many data are needed. The centralizer is finitely generated
by the reviewed normal-circle/mixed-braid description; singularities are
finite. The compactness argument here is the one independently reviewed in
`/tmp/luna-review-vertical-source-kernel.md`, with the fibre disc and the
relative presentation added specifically to ensure joint generation.
All these data fit in a closed polydisc P={|a|<=A, |b|<=B}; enlarge it
to contain every intrinsic singularity and the chosen fibre disc.

Since a=-f'(t) is proper, there is M such that every point of D_0 with
|a|<=A has |b|<=M. Choose T_f>max(B+M,2B). For translates with
|b_i-b_j|>T_f, D_j misses the translated polydisc P_i=P+(0,b_i):
a hypothetical point in it would give |b_i-b_j|<=B+M.

The translated presentation loops and relator discs therefore define a
homomorphism j_i:B_n -> G. Its i-th literal root projection is the original
marked isomorphism, so j_i is injective. The translated peripheral loops
and intrinsic connector homotopies also survive literally. This produces
the exact core and retained-family hypotheses in section 2. The root maps
of other components extend over P_i and are trivial on its loops; this
fact is consistent with the tuple marking but is not needed in sections
3--4. No commutation of the images j_i(B_n) follows or is asserted.

Now work in the ONE common fibre a=a_0. Its h*r punctures lie in h
pairwise disjoint translated b-discs. Choose a common basepoint outside
those discs and a disjoint system of lasso paths to their boundary
basepoints. The conjugated meridian bases of these discs together form a
geometric free basis of the whole punctured b-line. Define the based cores
by these very paths. Each such basis element belongs to its corresponding
based core by construction. The union discriminant is a product of the
individual monic discriminants, hence is monic in b, so the fibre-to-total
surjectivity argument applies to the union as well. Thus the cores jointly
generate G, with the identical basepaths used for their retained labels.

For two components all mutual intersections are automatically smooth
transverse nodes once the other component misses every intrinsic
singularity: if parameters t,u describe an intersection, equality of the
a-coordinates gives f'(t)=f'(u). The case t=u would force b_i=b_j, which
is excluded. The tangent directions are (-1,t) and (-1,u), hence distinct.
There can be no triple-component points with only two components. For
h>2 one additionally assumes no triple points, as in section 2; the set of
sufficiently separated tuples satisfying this is nonempty and generic.
The proof needs no formula for the number of mutual nodes.

## 6. Evidence, novelty boundary, and remaining adapter

Named dependencies and source hashes:

* C31 actual finite-normalization/source-Euler adapter, reviewed C67:
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
* C79 all-ordinary literal marked B_n, reviewed C82:
  `7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7`.
* C84 actual retained transport, local cusp/node counts and intrinsic Euler,
  reviewed C85:
  `ccc81e2945c81aebe672346620dc44f3450597adda799b0e0d0cca8efad68bc3`.
* C126 independent review of T123/higher-singularities/01 sections 1--3:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
* Original compact-core packet:
  `351cf2291cdc60bd2fc3bac6b87ae1842e0cfd0a27c3c869a1cf345e5b49b003`.
  Its independent scoped review:
  `fa2555a124d0745a29b9390796599d5d96b9a4c7c14e63bf1f0502264e7eed9c`.

MODE / RESULT: DISCOVER; source-labelled fixed-core intersection theorem
and a geometric generation adapter close all sufficiently separated
ordinary vertical translates, in every n>=4 and arbitrary finite h with
the stated ordinary mutual-node hypothesis. Novelty remains unresolved.

FIRST GAP: none in the displayed author proof's scoped implication.
Independent review is required, particularly for the actual-label transfer
in (2), the nontransitive intrinsic identity, the added fibre-presentation
witness, and the monic fibre-to-total generation argument.

SURVIVING CONDITIONAL SUFFIX: once generating marked cores are present,
the contradiction is the exact elementary bound (6), independent of the
mixed-root kernel's action and of C4. The full retained-label separation
is essential: moved-support disjointness alone does not bound s_i(x).

NON-CLAIMS: no actual source has been produced, no finite action has been
classified, no marked product or source factorization is proved, no source
Euler is descended to blocks, and no claim is made for arbitrary small
translation differences or degenerate graph duals. No gate, CAS run, or
formal theorem was executed for this paper-proof packet. No JC2 closure.

NEXT DISTINCT ACTION: fresh independent review of this frozen packet.
Extension from separated to all ordinary translation parameters requires
an independently justified ambient pair transport including infinity;
the coordinator is developing that separate adapter.

# Immersed-source extension: local normalization repair and a canonical-class test

21 September 2026. AUTHOR-PROOF, pending fresh independent review.
API coordinator source pin: 70ce200e2245df4efee33012b6b126dbb4f0937b;
main refreshed for independent review through
09a9dcc0f676ead3d07b7465e78f2243a6c2c343.
Unrestricted JC2 remains OPEN.

## Contract, provenance, and what is new

This note supplies the explicit local lemma requested by C/289 for C/287
section 5. It preserves C/287 sections 2--4.1 and their separate C/288 review.
It also makes an immediate canonical-class consumer of the already reviewed
R30/168 boundary-class lemma explicit. The class-group and ramification
formulas are NOT new claims. No novelty is asserted for their corollaries.

The consumer rules out proposed finite normalizers with torsion canonical
class (in particular normal global affine complete intersections). It does
not prove that an actual unknown normalizer has this property. Smoothness
and a disjoint affine-line boundary alone do not supply it.

Sources read: C/31, C/126, C/201--202, C/262--263, C/287--289, and
research/r30-general-polar-rules/frontier-survivor-gluing-20260919/
168-zariski-main-boundary-class-group.md and its Luna review.
C/126 supplies local missing-branch separation, not the extension lemma below.
C/201--202 supplies the actual finite normalization and absence of isolated
omissions. Every statement refers to that SAME normalization.

## 1. The local cyclic-extension lemma

Let B be a sufficiently small complex analytic coordinate polydisc, let
D=beta union D' be a reduced divisor germ, and suppose beta={x=0} is smooth.
Take a finite normal cover over B whose restriction to B minus D is etale.
Fix one connected local orbit O of its monodromy. Suppose every meridian
of a branch of D' acts trivially on O. Then the normal extension of the
orbit cover is analytically

    (u,v) -> (x,y)=(u^a,v),       a=|O|.

In particular its source is smooth, and the reduced prime over beta is
smooth and maps isomorphically to beta.

Proof. The inclusion B minus D -> B minus beta induces a surjection on
fundamental groups. Its kernel is the normal closure of the D' meridians.
Here is the topological argument, including intersections: paths and
homotopies in the smooth four-real-dimensional B minus beta can be made
transverse to the smooth part of D' and disjoint from its finite singular
locus. A path avoids D'. A nullhomotopy disk meets D' at finitely many
transverse points; deleting little disks around these intersections writes
its boundary as a product of conjugates of small meridians. This proves
both surjectivity and the kernel assertion.

The orbit O is invariant under the local group, so triviality of each
meridian on O implies triviality of every conjugate there. The orbit action
therefore factors through pi_1(B minus beta)=Z. Its transitivity means that
the positive generator is one a-cycle. The standard cover x=u^a,y=v
realizes precisely this connected cover of the punctured polydisc.
Its restriction over B minus D remains connected: deleting an analytic
divisor from a connected smooth local complex surface does not disconnect it.

The original orbit cover and this standard cover thus agree over B minus D.
Both normal finite extensions are its integral normalization over B.
Uniqueness of finite analytic normalization identifies them. This last
step is a uniqueness statement about the given finite normal extensions;
it is not an unsupported assertion that trivial inertia already gives
smoothness. No extra codimension-two component is added. QED.

The case a=1 is included. The lemma is false without the smoothness of beta:
a connected cyclic cover branched over a cusp need not have smooth source.

## 2. Application to an immersed nonproper component

Let F:X=A2 -> A2 be Keller and let pi:Y -> A2 be the finite normalization
in C(X), with X open in Y and M=Y minus X the missing divisor.
Let C_i be a component of the complete nonproper curve. Assume EACH of its
finite analytic branches is smooth; self-nodes, tacnodes, and multiple
smooth branches at one point are allowed.

Fix z in M lying on a missing prime M_j over C_i. C/126 says that z has
one missing analytic branch, whose image is one branch beta of C_i.
On the local orbit O_z, meridians of all other target branches act
trivially. Section 1 applies and gives x=u^a,y=v. The unique prime u=0
over beta is the missing prime in this orbit component. Thus there is no
retained prime over beta IN THIS ORBIT COMPONENT. No claim is made about
other orbit components above the same target branch or point.

This holds at every finite point of M_j. Therefore M_j is smooth and its
map factors through C_i^nu=A1. The factorization follows either from the
normalization universal property or from integral closure on coordinate
rings. The factor map is finite: C[M_j] is finite over C[C_i], contains
the intermediate ring C[t], and the same finite module generators work
over C[t]. The local model shows it is locally an analytic isomorphism,
hence etale. A connected finite etale cover of complex A1 has degree one,
since its analytification is a connected covering of the simply connected
complex line. Consequently

    M_j isomorphic to A1,    degree(M_j -> C_i^nu)=1.

If ALL nonproper components are immersed in this sense, Y is smooth:
points in X are already smooth and every missing point has the displayed
local model. Distinct missing primes are disjoint by C/126.

## 3. Pointwise zero defect and the global index budget

Assume now that all components are immersed. Write a_j for the ramification
index along M_j, J_i for the missing primes over C_i, and

    epsilon_i = sum_(j in J_i) a_j.

These are the missing generic sheet counts, not the ramification indices
of single primes. Let b_(i,y) be the number of analytic C_i branches at a
finite y and n_y=#F^(-1)(y).

Local monodromy orbits are indexed by points of the normal fiber.
A retained point contributes a singleton. A missing point contributes the
single cycle in section 1. Each M_j maps isomorphically to C_i^nu, so it
has exactly one point above EACH normalization branch of C_i at y.
The partition of all mu sheets is therefore

    mu = n_y + sum_i b_(i,y) epsilon_i.

Thus the C/287 defect Delta_y is zero pointwise. Substitution into the
reviewed source-Euler budget, or directly into C/31's stratification, gives

    sum_j a_j = sum_i epsilon_i = mu-1.

This proves C/287 section 5's final budget with the local partition made
explicit. It does not construct a globally generating tuple of local groups.

## 4. Canonical-class consumer, including singular normalizers

The following argument does NOT need the immersed assumption. Retain the
actual normal finite Y, source X=A2, missing prime divisors M_1,...,M_k,
and indices a_j. The reviewed R30/168 lemma states

    Cl(Y) = direct_sum_j Z[M_j].

For clarity, independence uses the whole-plane source: a rational function
whose divisor is supported on M restricts to a unit of C[x,y], hence to a
constant. Surjectivity follows by restricting any divisor to the factorial
open X and subtracting the divisor of a rational function there.

The nonzero rational two-form omega=pi^*(dP_target wedge dQ_target)
has no zero or pole on X, because F is Keller. In codimension one of Y,
the characteristic-zero different has coefficient a_j-1. Thus its divisor
represents the reflexive canonical class:

    [K_Y] = sum_j (a_j-1)[M_j] in Cl(Y).                 (K)

Here target coordinates are independent affine variables; the notation
does not conflate a source differential with an arbitrary chosen volume
form on Y. At codimension-one generic points, Y is regular and the residue
field extension is separable, so the tame different formula applies.
This is exactly R30/168's canonical relation in the free boundary basis.

**Theorem.** If [K_Y] is torsion in Cl(Y), then F is a polynomial automorphism.

Proof. Freeness and (K) force every a_j-1 to vanish. The finite map pi is
unramified at all codimension-one points: on X this is Keller etaleness,
and along M it follows from index one and separable residue extensions
in characteristic zero. Purity of branch locus now makes pi finite etale
everywhere, including possible singular closed points of Y. The purity
hypotheses are normal source, regular target, quasi-finite morphism, equal
local dimensions, and unramifiedness at codimension-one generalizations;
all hold for this finite dominant normalization map. Since Y is integral
and A2(C) is simply connected, its connected finite etale cover has degree
one. Hence pi is an isomorphism.

It remains to check that the original open X equals Y, not just that its
finite normalization has degree one. Since Y=A2 has trivial class group,
the boundary-basis lemma forces k=0; C/201 excludes isolated omitted
points. Hence X=Y. The inverse morphism is polynomial. If its coordinate
polynomials are A(U,V),B(U,V), the two compositions give separately
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V. QED.

In particular, no nontrivial Keller source has a normalizer which is a
normal GLOBAL affine complete intersection in an affine space. For such
a surface the global regular-sequence Koszul resolution computes its
dualizing module as a free module of rank one; normality identifies this
with the reflexive canonical module. Its canonical class is zero.
A merely local complete intersection, a smooth affine surface, or an
invertible canonical bundle does NOT imply global triviality or torsion.

For immersed targets, (K) and section 3 additionally give the bookkeeping
identity sum_j(a_j-1)=mu-1-k. This is not itself a contradiction.

## 5. Exact control: smoothness plus disjoint affine lines is insufficient

For n>=2 let p(z)=product_(i=1)^n(z-c_i), with distinct complex c_i, and let

    Y_n = { (a,b,z) in A3 : a*b=p(z) }.

It is smooth: a singular point would require a=b=0 and p(z)=p'(z)=0.
Let L_i={a=0,z=c_i}; these are disjoint closed affine lines.

Fix c_1 and put q(z)=p(z)/(z-c_1). There is an open immersion
j:A2_(a,t) -> Y_n given by

    z=c_1+a*t,          b=t*q(c_1+a*t).

Its image is Y_n minus union_(i>=2) L_i. On a!=0 its inverse is
t=(z-c_1)/a. Near L_1 its inverse is t=b/q(z), since q(c_1)!=0.
These expressions agree where both are defined, cover the stated image,
and verify both inverse compositions. Thus a proper open A2 with disjoint
affine-line complement in a smooth affine surface really occurs.

This is NOT a Keller counterexample and supplies no finite map Y_n->A2
whose restriction to that open A2 is Keller. In fact Y_n is a smooth
hypersurface with trivial canonical class, so section 4 rules out precisely
that additional finite Keller extension. The control separates the
topological/affine completion facts from the load-bearing finite-map and
volume condition.

## 6. Checked classical input and stopping boundary

Purity was read directly at Stacks Project, Lemma 58.21.4, tag 0BMB:
https://stacks.math.columbia.edu/tag/0BMB
The reflexive canonical/class-group convention was checked at Section
31.30, Lemma 31.30.2, tag 0EBK:
https://stacks.math.columbia.edu/tag/0EBK
The arguments above rederive the needed boundary independence and local
cyclic extension explicitly. No claim of a new classical theorem is made.

Newly repaired scope: immersed missing-prime smoothness, residue degree
one, smooth affine normalization, and zero local defect. New explicit
consumer: torsion canonical class of the actual normalizer excludes it.
Neither a universal local-core generator nor torsion of K_Y for arbitrary
Keller normalizers is proved. The heavy-R1, deep-special-infinity and
arbitrary intersecting-nongraph producer obligations remain OPEN.

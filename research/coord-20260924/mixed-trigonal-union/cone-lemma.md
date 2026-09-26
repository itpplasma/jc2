# Mixed-exponent trigonal cones

24 September 2026. AUTHOR-PROOF; appendix to proof.md.

## Statement and markings

Let s_1,...,s_k>3 be pairwise distinct and coprime to 3. Consider cones
K_i={y^3=c_i(x-a_i)^(s_i)}, c_i nonzero, with distinct a_i, generic
transverse mutual intersections and no triple points. Set L_i=T(3,s_i),
the individual affine cone complement group. Then the deletion map is

    pi_1(C^2 minus union K_i) -> product_i L_i

an isomorphism. Component meridians lie in their labelled factors.
This is the mixed-exponent extension of the reviewed r2-r5 cone argument;
its common covering exponent stays three throughout.

## Connected generic cone stratum

For i!=j, the downstairs graph equation
c_i(x-a_i)^(s_i)=c_j(x-a_j)^(s_j) has degree max(s_i,s_j).
For generic parameters it has that many simple roots, away from a_i,a_j.
Each root lifts to three transverse intersections upstairs. The locus
of these conditions, distinct a_i and no triple points is Zariski open
in (C*)^k x Conf_k(C), hence connected when nonempty. It is nonempty:
for each pair with fixed nonzero c_i,c_j, a multiple root away from the
apices must satisfy

    s_i/(x-a_i)=s_j/(x-a_j).

This gives one possible x and a nonzero algebraic condition on a_i-a_j;
generic centres avoid it. Triple conditions are likewise proper, since
varying the third centre avoids any of finitely many pair intersections.

At projective infinity each branch has primitive orders (s_i-3,s_i).
Distinct s_i give distinct ratios and pairwise infinity contact
min(s_j(s_i-3),s_i(s_j-3)); nonzero leading coefficients prevent change.
The own branch types and all intersections with the infinity line also
remain fixed. The same quoted labelled equisingular triviality used by
R_k and Theorem SE makes the full marked complement constant on this
generic cone stratum, including values with coincident x-coordinates
of distinct ordinary nodes. No only-affine constancy assertion is used.

## Largest exponent and the common cyclic cover

Order s_1=S>s_2>...>s_k. It suffices to choose a generic point with
a_1=0,c_1=1 and c_j=epsilon d_j for j>1, epsilon small. Choose the
nonzero distinct a_j and d_j so the heights e_j=c_j(-a_j)^(s_j) are
nonzero and pairwise distinct and all lower-cone intersections are good.
The finite excluded parameter conditions allow such choices.

Put Y=y^3, D={Y=0}, A={Y=x^S} and B_j={Y=c_j(x-a_j)^(s_j)}.
Let U be the complement of these k+1 graphs. Its x-fibre group surjects
onto pi_1(U) by monic affine van Kampen. The unramified cubic cover away
from y=0 is classified by phi, the D-linking number modulo three. Filling
y=0 gives

    M=ker(Gbar -> Z/3), Gbar=pi_1(U)/<<g^3>>,

where g is a D-meridian. As in the reviewed cyclic-cover proof, the
normal closure of g^3 in ker(phi) equals that in pi_1(U), because every
coset representative is a power of g. All other graph meridians have
phi=0 and lift to the respective cone meridians.

Choose delta>0 so |x|<=delta avoids every lower apex and the lower graphs
are uniformly close to their distinct heights e_j relative to their gaps.
Flatten them by B_j,t=(1-t)B_j+t e_j on this strip. They remain mutually
disjoint and avoid D. Every equation x^S=B_j,t has S simple roots of
size comparable to |epsilon|^(1/S): Rouche gives S roots, and at those
roots the derivative Sx^(S-1) dominates B_j,t'=O(epsilon). There are no
other roots, since s_j<S makes the equation's degree S. Its roots stay
strictly inside the strip; on the boundary |x|^S dominates |B_j,t|.

Thus the strip complement is identified with that of D,A and the constants
Y=e_j. It contains a full regular x-fibre, so its group surjects onto
pi_1(U). The constant-height model has all its x-critical values inside
the strip and has the same group as

    N={Y!=0,e_2,...,e_k; Y!=x^S}.

Project N to B=C minus {0,e_2,...,e_k}. The fibre is C minus S
roots of x^S=Y, with group F_S. The global section x=0 avoids every
removed graph, since Y!=0. It splits the fundamental-group extension
(the base is aspherical), giving F_S semidirect F_k. Let gamma,h_j be
the section lifts of standard base generators about 0,e_j. Each h_j
centralizes F_S: the bundle AND zero section extend over e_j in C*,
so its based monodromy is the identity. Gamma gives the root rotation.

The section loop gamma is NOT a D-meridian: along x=0, both Y and
Y-x^S wind once. To keep the branch filling correctly marked, choose a
genuine positive D-meridian g at a smooth point (x_*,0), x_*!=0, with
a based access path in N. Choose its projected access path as the stem
of the base generator about zero. Its projection is that generator,
so g differs from gamma by a fibre element. Replace gamma by g while
keeping all h_j. Because the base group is free, these chosen lifts
again split its extension. Thus

    pi_1(N)=F_S semidirect <g,h_2,...,h_k>, [h_j,F_S]=1.

The action of g differs from the section rotation by an inner
automorphism of F_S; only invariance of F_S is used below. The strip
identification preserves D meridians, so the image of this g is precisely
the D-meridian in U whose cube must be killed. The h_j are the labelled
B_j meridians: at x=0 they circle e_j, where neither D nor A is present.
No h_j-h_l commutation is asserted.

## Splitting off the largest component

In Gbar let A_0 be the image of F_S and let B_0 be generated by
g^m h_j g^(-m), 0<=m<3 and j>1. The preceding surjection makes A_0
normal in Gbar. For an explicit normality calculation, let

    Q=<g,h_2,...,h_k | g^3=1>=C_3 * F_(k-1).

The kernel of Q -> C_3 sending g to its order-three class and h_j to
zero has Schreier generators g^m h_j g^(-m), m=0,1,2: the transversal
is {1,g,g^2}, and the g transitions give only g^3=1. Hence this kernel
is normal and its image B_0 in Gbar is normalized by g and every h_j.
Every displayed generator centralizes A_0 since h_j centralizes A_0
and A_0 is g-invariant. Thus B_0 is normalized by A_0 as well, and is
normal in Gbar. The images of A_0 and Q generate Gbar, so A_0 B_0 is
exactly M: the quotient is generated by g of order three, and the
D-linking map ensures its order remains three. These are exactly the
meridian normal closures of K_1 and the lower cones, respectively.

Deletion therefore gives M/B_0=L_1 and M/A_0=M_rest. The lower cone
subunion is in its generic stratum, so induction gives M_rest=product_(j>1)L_j.
The natural map Phi:M -> L_1 x M_rest is onto and has central kernel
Z=A_0 intersect B_0. Its map on H_1 is the identity on the k labelled
component meridians, hence an isomorphism Z^k -> Z^k. The central-extension
five-term sequence says Z is the cokernel of

    H_2(M) -> H_2(product_i L_i).

Each torus-knot group has H_2=0, so the target is freely generated by
the pairwise products of meridian classes. A small torus about any mutual
node of K_i,K_j maps to that generator under the deletion maps and to
zero in every other factor: the unrelated components miss that local ball.
Every pair has 3 max(s_i,s_j)>0 nodes. Thus the H_2 map is onto, Z=0,
and Phi is the required labelled product. This proves the induction.

The surjective strip construction retains the full global group via the
central-kernel argument. A computation of the strip alone would not prove
the theorem. Unequal projection exponents would also defeat the initial
common cyclic cover; that mixed-type boundary is not addressed here.

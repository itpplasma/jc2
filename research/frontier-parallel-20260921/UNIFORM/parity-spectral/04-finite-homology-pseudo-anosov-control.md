# Finite-order homology does not supply the geometric spectral bound

2026-09-21. AUTHOR-PROOF / AUTHOR-TESTED; independent review pending.
Pin: de310fe884986dcb74ab62e42901c88fd5359853. Unrestricted JC2 OPEN.
This is an explicit SURFACE countercontrol, not a polynomial pencil, cover
passport, or Keller counterexample. It strengthens the matrix-only warning
in 01--02 and identifies exactly which shortcut the infinity producer must avoid.

## 1. Claim

There is a genus-three oriented surface with one boundary component and two
positive maximal cut multitwists T_A,T_B such that:

* the six cut curves form an integral basis of H_1;
* their geometric intersection graph is connected and the curves fill the
  surface with its boundary replaced by a puncture;
* the action of T_A T_B on H_1 has exact finite order 18;
* T_A T_B is nevertheless pseudo-Anosov on the punctured surface.

Thus integral cycle saturation, connected incidence, positive nodal-type
multitwists, and even FINITE-ORDER homological monodromy do not imply the
geometric spectral bound in 01. Quasi-unipotence is certainly insufficient.

## 2. Exact matrices

Take signed and geometric intersection matrices

    M = [1 1  1]          C = |M| = [1 1 1]
        [1 0  0]                    [1 0 0]
        [1 0 -1],                   [1 0 1].

Then det(M)=1 and det(C)=-1. The skew intersection form J=[0 M;-M^t 0]
is unimodular. With one consistent positive twist convention the two actions are

    T_A = [I M;0 I],       T_B = [I 0;-M^t I],
    T   = [I-MM^t M;-M^t I].

Explicitly,

    T = [-2 -1  0   1 1  1]
        [-1  0 -1   1 0  0]
        [ 0 -1 -1   1 0 -1]
        [-1 -1 -1   1 0  0]
        [-1  0  0   0 1  0]
        [-1  0  1   0 0  1].

Both factors preserve J. Exact determinant expansion gives

    det(zI-T) = z^6-z^3+1 = Phi_18(z).

Alternatively the checker evaluates this with integer Faddeev--LeVerrier
recursion. It also directly verifies T^18=I and T^k!=I for k=1,2,3,6,9,
so the order is exactly 18 without relying on a floating eigenvalue calculation.

The leading principal minors of 4I-M^t M are 1,2,3. In contrast,

    det(4I-C^t C) = -13.

Hence ||M||_2<2 but ||C||_2>2. The signs around the four-cycle cannot be
removed by orienting entire curves differently. There are no pairs of
oppositely signed crossings of the SAME two curves in this example: every
nonzero geometric intersection number is exactly one.

## 3. Explicit oriented surface, not merely a matrix

Start with oriented circles a_0,a_1,a_2,b_0,b_1,b_2. Introduce exactly the six
transverse crossings, in this order:

    e0=(a0,b0,+), e1=(a0,b1,+), e2=(a0,b2,+),
    e3=(a1,b0,+), e4=(a2,b0,+), e5=(a2,b2,-).

Order crossings on each a-circle by b-index and on each b-circle by a-index.
At a crossing e with sign s, specify the oriented ribbon rotation

    (e,a,+), (e,b,s), (e,a,-), (e,b,-s).

Glue each outgoing (e,axis,+) halfedge to the incoming halfedge at the next
crossing on the same oriented circle. This defines an oriented regular
neighborhood R of the immersed union, with each individual core an embedded
circle and curves of the same colour disjoint.

There are six ribbon vertices and twelve ribbon edges. The boundary cycles
of this completely specified rotation system have lengths 10 and 14, hence
R has two boundary components and Euler characteristic -6. Therefore R has
genus three. The checker independently traverses the edge-reversal followed
by vertex-rotation permutation on all 24 halfedges to verify these numbers.

Cap either one of the boundary components by a disk; keep the other as the
surface boundary. The resulting compact oriented surface Sigma has genus
three and one boundary component. The core union is connected. Its complement
consists of a disk region and a boundary-collar region, so after replacing
boundary by a puncture the two multicurves fill Sigma.

Each a_i,b_j pair crosses at most once; a nonzero signed crossing cannot be
removed by isotopy. Thus these representatives are in simultaneous minimal
position and C is their actual geometric intersection matrix. The six curves
have signed intersection matrix J with det(J)=1. Since H_1(Sigma;Z) has rank
six and unimodular intersection form, these classes form an integral basis
(the square of their lattice index is det(J)). Each colour is a disjoint
independent triple of nonseparating curves, hence a maximal cut system.

## 4. Why the surface monodromy is not periodic

For a filling pair of multicurves, Thurston's two-multitwist construction,
in the formulation of Leininger cited in 01, assigns the positive factors
matrices [1 lambda;0 1] and [1 0;-lambda 1], where lambda=||C||_2.
Since lambda>2, their product has trace 2-lambda^2<-2 and is hyperbolic.
The corresponding mapping class is pseudo-Anosov. This proves the final
assertion while its action on H_1 has exact order 18 as computed above.

Primary import: C. J. Leininger, Geometry & Topology 8 (2004), 1301--1359,
Theorem 3.1 and section 5.1, DOI 10.2140/gt.2004.8.1301,
https://arxiv.org/pdf/math/0304163 . Printed pp.1314 and 1321 were read and
inspected as screenshots. No polynomial-realization result is imported.

## 5. Replay and integration boundary

Executed:

    python3 check_signed_surface_control.py

Result PASS. Standard library only; imports the exact determinant/PSD helpers
from check_parity_spectral.py. Checks integral forms, characteristic polynomial,
exact order, Gram minors, crossing signs, all ribbon halfedges, connectedness,
boundary lengths and genus. The input is fixed exact data, not a search output
asserted to be universal. No repository-wide suite or independent review was run.

Checker SHA256:
7979b0365f04cc29f60f86b8b46e87f370c4fd4538a3204a09f14c9631843d84

A genuine polynomial infinity theorem must control the GEOMETRIC mapping
class, not just its homological eigenvalues. Nothing here refutes such a
theorem, C/211's marked spider consumer, or the original JC2 target. This
control is not endowed with an actual finite normalization, retained source
labels, or C4 filling. Novelty of this particular six-curve construction is
unresolved; no new-result priority claim is made.

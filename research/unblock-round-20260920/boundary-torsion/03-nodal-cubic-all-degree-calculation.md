# First plumbing calculation: exact nodal-cubic answer in every degree

20 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF plus EXACT-COMPUTATION-SCOPED; independent review pending.**
Refresh: `3639de37c09e4731bc221df94eb85be1568df3f1`. The concurrent equilibrium review changes no input of this packet.
The user's requested first nodal test is completed here, including an all-degree calculation. This pilot is already excluded by the abelian-complement theorem; it must not be sold as a new nonabelian JC2 closure. Packet 02 supplies a separate all-degree nonabelian link-group theorem.

## 1. The literal curve and its complement

Take

    D: f(x,y)=y^2-x^2(x+1)=0,
    (x,y)=(z^2-1,z(z^2-1)).

D is irreducible and rational, with one ordinary affine node at (0,0), one place at infinity, and parameter degrees (2,3). Its normalization is A^1, with z=1 and z=-1 identified. Thus chi_c(D)=0.

Projection to x is a two-puncture fibration outside {-1,0}. At -1 its braid is sigma, and at 0 its braid is sigma^2. Since B_2 is cyclic, the affine van Kampen relations identify the two meridians. There is no projective infinity relation. Hence

    pi_1(C^2 minus D)=Z,

with generator the component meridian. Every transitive action on n sheets is therefore the cyclic n-cycle action, unique up to relabelling. These are ALL complement representations in every degree. For n>1 the meridian has no fixed sheet, so this pilot already fails the retained-sheet condition C2.

The rest of the packet nonetheless computes the actual boundary invariant requested in the handover, without assuming a plane source.

## 2. Embedded resolution and the exact weighted graph

The projective cubic is Y^2 Z-X^2(X+Z)=0. At O=[0:1:0], set u=X/Y and v=Z/Y. Its branch is

    v(1-u^2)=u^3,

so it is smooth and tangent to L_infinity={v=0} to order three.

Blow up the affine node once. The strict cubic loses four in self-intersection, and the node exceptional N has weight -1 and meets the strict cubic in TWO points. At infinity make three blowups: first the tangency, next the common point of C,L,E1, and finally the common point of C,L,E2. After the second blowup the three tangent directions are distinct, so the third separates them into simple crossings.

Use vertex order

    (C,N,L,E1,E2,E3).

The weights are

    (2,-1,-2,-2,-2,-1),

and the edges are

    C--N twice, C--E3, L--E3, E1--E2, E2--E3.

All vertex genera are zero. There is one graph cycle. The intersection matrix is

    A = [[ 2, 2, 0, 0, 0, 1],
         [ 2,-1, 0, 0, 0, 0],
         [ 0, 0,-2, 0, 0, 1],
         [ 0, 0, 0,-2, 1, 0],
         [ 0, 0, 0, 1,-2, 1],
         [ 1, 0, 1, 0, 1,-1]].

The orders of the rational function f on these divisors are

    h=(1,2,-3,-2,-4,-6),       A*h=0.

The infinity orders follow from adding the orders of the components through each blowup centre. The node order is two. The Smith diagonal of A is (1,1,1,1,1,0). Its free cokernel contributes one generator, and the graph cycle contributes another. Thus the base boundary M has H_1(M;Z)=Z^2, agreeing with Theorem PB for c=1 and chi(D)=0.

## 3. A complete peripheral presentation

Choose a maximal tree containing the first C--N edge. Write c,n,l,e1,e2,e3 for the oriented vertex fibers, and z for the stable letter of the second C--N edge. With positive plumbing edges and the sphere-boundary order fixed as below, pi_1(M) has:

    [c,n]=[c,e3]=[l,e3]=[e1,e2]=[e2,e3]=1,
    [c,z n z^(-1)]=1,
    c^2 n z n z^(-1) e3=1,
    n^(-1) c z^(-1) c z=1,
    l^(-2) e3=1,
    e1^(-2) e2=1,
    e2^(-2) e1 e3=1,
    e3^(-1) c l e2=1.

This follows by presenting each punctured-sphere circle-bundle piece, identifying the two fiber/slope generators at each plumbing edge, and retaining a stable letter for the non-tree gluing. It includes the graph loop, not merely the intersection matrix.

The natural map to the complement group Z sends the generators to

    (1,2,-3,-2,-4,-6,0).

The last zero is a permissible choice, not an assumption about arbitrary longitude data. If the stable letter initially has linking number a, replace it by c^(-a)z. The first vertex fiber commutes with both adjacent node fibers, so this changes none of the displayed relations and normalizes its linking number to zero. The divisorial generators have the fixed orders h above.

Let M_n be the n-fold boundary cover induced by these heights modulo n. The representation extends to the ACTUAL complement group Z. Boundary-only representations not extending to that group are not enumerated as candidates.

## 4. All-degree theorem

Put B=[[0,-1],[1,1]]. Then for EVERY n>=1,

    H_1(M_n;Z) = Z^2 direct_sum Z/n direct_sum coker(B^n-I).       (NC)

Here Z/1 denotes the zero group. Since B^6=I, this gives

    n mod 6 = 1 or 5:  Z^2 + Z/n;
    n mod 6 = 2 or 4:  Z^2 + Z/(3n);
    n mod 6 = 3:       Z^2 + Z/2 + Z/(2n);
    n mod 6 = 0:       Z^4 + Z/n.

In particular, EVERY nontrivial cover has nonzero integral torsion.

### 4.1 Exact Alexander-module proof

Let Lambda=Z[t,t^(-1)] and take the infinite cyclic cover M_infty defined by the height map. Apply Fox differentiation to the twelve relations above and evaluate every group generator at t raised to its height. The cellular boundary of the c-edge is t-1. Therefore the kernel of the first cellular boundary is freely parametrized by the other six edge coordinates; discard the c-column of the Fox matrix to obtain its presentation on that kernel.

Four elementary unit pivots, with zero-based row/column indices in the CURRENT matrix, are

    (6,4): t^6,
    (6,0): -t^(-2),
    (7,2): t^4,
    (8,0): t^7.

At a pivot p=F_ij eliminate its row and column and replace the remaining entries by

    F_ab - F_aj F_ib / p.

These are legal presentation operations over Lambda, since every pivot is a Laurent unit. The remaining 8-by-2 matrix has all first entries divisible by Delta=t^2-t+1 and all second entries divisible by u^2=(t-1)^2. It contains the pure row

    (0,-u^2).

After clearing all second entries with this row, two of the first entries, up to Laurent units, are

    Delta*(t+1)*(t^2+1),     Delta*(t^2+t+1).

Their factors satisfy the explicit Bezout identity

    (t+1)*(t^2+1) - t*(t^2+t+1) = 1.

Thus their generated ideal is exactly (Delta). All other first entries are multiples of Delta. This proves, as a module over the INTEGRAL Laurent ring,

    H_1(M_infty;Z) = Lambda/(t-1)^2 direct_sum Lambda/(t^2-t+1).

The accompanying checker rebuilds the full Fox matrix, verifies the Fox chain identity, performs exactly these four pivots, and verifies every divisibility and the displayed Bezout identity. It does not replace Z by Q.

### 4.2 Passage to n-fold covers

The exact sequence of covering chain complexes for multiplication by t^n-1 gives

    0 -> H_1(M_infty)/(t^n-1)
       -> H_1(M_n) -> H_0(M_infty) -> 0.

Here H_0(M_infty)=Z and t acts trivially, so the sequence splits as abelian groups. In Lambda/(t-1)^2, write t=1+u with u^2=0. Then t^n-1=nu and this quotient contributes Z plus Z/n. In Lambda/(t^2-t+1), the basis (1,t) identifies multiplication by t with B, so quotienting by t^n-1 gives coker(B^n-I). This proves NC.

The six residue classes of n are computed from B^6=I: the cokernel is zero for 1,5; Z/3 for 2,4; (Z/2)^2 for 3; and Z^2 for 0. Combining with Z/n gives the listed invariant factors. This is an all-n proof, not extrapolation from the table.

## 5. Executed table and independent computational characterization

The script `check_boundary_torsion.py` also constructs the finite covering presentation directly. It has n lifts of each of twelve relators and 7n edges; contracting a spanning tree leaves 6n+1 generators. Integral Smith reduction of this matrix gives:

| n | free rank | torsion invariant factors |
|---|---:|---|
| 1 | 2 | none |
| 2 | 2 | 6 |
| 3 | 2 | 2, 6 |
| 4 | 2 | 12 |
| 5 | 2 | 5 |
| 6 | 4 | 6 |
| 7 | 2 | 7 |
| 8 | 2 | 24 |
| 9 | 2 | 2, 18 |
| 10 | 2 | 30 |
| 11 | 2 | 11 |
| 12 | 4 | 12 |

Every row agrees with the separate 3-by-3 reference matrix diag(n,B^n-I), plus the two free factors. The exact execution receipt records Python 3.13.5, SymPy 1.14.0 and the complete script hash. This is author execution and algorithmic cross-checking, not an independent mathematical review.

## 6. The rank test already rejects these covers

The actual n-fold complement cover is the smooth affine surface

    V_n={w^n=f(x,y), w!=0}.

Its fundamental group is nZ, so H_1(V_n)=Z. Its Euler characteristic is n, by multiplicativity from chi(C^2 minus D)=1. A smooth affine surface has a two-dimensional CW model, so H_2(V_n) is free of rank n. Thus maximal boundary rank would be n+1.

But NC gives rank two, except rank four when 6 divides n. For every n>1 this is strictly less than n+1. Hence the nonzero intersection-map rank already rules out a polynomial-plane exterior, exactly as Proposition IR predicts. The torsion rejection is real, but is not a logically independent improvement over that full rank condition.

## 7. Corrections to the proposed uniformity heuristic

1. With one rational component of coprime parameter degrees r<s, only ordinary affine nodes and one infinity branch of characteristic (s-r,s), the number of nodes is NOT a free parameter. Arithmetic genus minus the infinity delta-invariant gives delta=(r-1)(s-1)/2. The pilot (2,3) therefore has exactly one node.
2. For leading degrees having common factor m'>1, the complete higher Puiseux characteristic is still needed. Leading degree data do not determine a resolution graph.
3. Torsion does not generally grow monotonically with covering degree. The torus bundle with monodromy B has n-fold-cover first homology Z plus coker(B^n-I), which is torsion-free for infinitely many n (n=1,5 modulo six, and also with extra free rank when n=0 modulo six). This is a graph-manifold control, not a Keller source.
4. The pilot complement is cyclic. Its successful torsion exclusion does not establish the desired universal nonabelian C1--C5 theorem. Packet 02 instead obtains an all-degree nonabelian exclusion from retained Dehn filling, with a precise meridional-group hypothesis.

## 8. Classical interfaces and limits

Plumbing conventions use the oriented circle-bundle construction in W. Neumann, A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves, Trans. AMS 268 (1981), Sections 1--2. The source's graph definitions allow multiple edges and graph cycles. The concrete weights, height map, group presentation, Fox elimination and all-degree answer are derived here.

The boundary/exterior comparison and integral homology sequence are treated separately in packet 01 and in Cohen--Suciu, Boundary manifolds of projective hypersurfaces, Proposition 2.5, Corollary 2.6. Do not import their ring-doubling conclusions without the additional hypotheses.

Independent review must check the source curve to plumbing presentation, not only rerun the matrix script. A sign or peripheral error shared by two calculations would not be repaired by computational agreement. No unrestricted JC2 conclusion, self-certified PASS, or all-n claim from finite data is made.

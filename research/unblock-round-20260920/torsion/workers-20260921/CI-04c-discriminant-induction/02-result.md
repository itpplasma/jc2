# An admissible unimodular joint-pole skeleton of degree 16

21 September 2026. Astra author packet; independent review pending.
The reader is the coordinator or a referee checking the proposed universal
discriminant implication. The claim below concerns numerical skeletons.

## Exact result

**Counterconfiguration theorem (AUTHOR-PROOF).** There is a reduced
CI-04b numerical skeleton with `mu=16`, 140 boundary vertices, 122 corners,
eight P-pole sections, eight Q-pole sections, one D-type vertex, and one
noncontractible VF cluster, such that every fibre, section, adjunction,
resonance, strict missing-sheet budget, common-slope, genus, signature, and
canonical-square condition in CI-04b holds, and

    det(L) = -1,
    signature(L) = (1,139),
    disc(<A,B_Q>^perp) = 256 = mu^2.

Consequently the proposed implication from those numerical conditions to
`|disc(<A,B_Q>^perp)| != mu^2` is false. The counterconfiguration lies even
in the stronger subcase `b_p>=2` and `b_q>=2`. It therefore survives the
coordinator's correction of the Chau import: only `max(b_p,b_q)>=2` after
lawful tame normalization is justified in general.

The weighted boundary is itself realizable as a smooth SNC
compactification of the affine plane, by the blowups and blowdowns below.
The two labelled effective isotropic divisors have not been shown to come
from polynomial functions or morphisms to `P^1`. No Keller pair is
constructed, excluded, or claimed to be realizable by this argument.

## Provenance and source of the construction

The starting graph is Borisov's First Framework in *Frameworks for
two-dimensional Keller maps*, Electronic Journal of Combinatorics 27(3)
(2020), P3.54, printed pages 5--11, Figures 4--9 and 13--14. The primary
PDF was read at those exact pages, together with the notation on pages
1--4 and the coordinate discussion on page 13:
[published author PDF](https://people.math.binghamton.edu/borisov/documents/papers/Frameworks_EJC_final.pdf).

The published framework supplies the construction idea. The proof here
does not assume that its proposed map exists, or that its numerical
conditions imply the CI-04b conditions. It reconstructs the boundary,
adds two families of pole tails, and checks the resulting integral data.
The contribution of this packet is the explicit adapter and counterexample
to the CI-04b numerical implication; no priority for the framework is claimed.

The immutable target retains `R=C[P,Q]` inside `S=C[x,y]` and the finite
normalization of `R` in `Frac(S)`. Nothing below supplies those rings or
their morphism. Here `L` denotes only a lattice, and `A,B_Q` its two
integer vectors. The boundary is the complete 140-vertex tree in the
certificate, rather than a selected subtree treated as a full boundary.

## Integer certificate

For each vertex the certificate gives the role, self-intersection `w`,
augmented canonical coefficient `lambda`, and pole multiplicities `(m,n)`.
Set `K=sum(lambda-1)E`, `A=sum mE`, and `B_Q=sum nE`. Every edge has
intersection one and every unlisted pair has intersection zero.
The entire closed table is the function `fixture()` in
`verify_counterconfiguration.py`; it uses no search, solver, or generator.
The following description is the same finite certificate in families.

All vertices in this table are corners and have `m=n=t`:

| vertex | w | lambda | t |
|---|---:|---:|---:|
| v2 | -3 | -1 | 27 |
| v3 | -2 | 0 | 3 |
| v4 | -2 | -1 | 6 |
| v5 | -26 | -2 | 9 |
| v6 | -2 | -1 | 1 |
| v7 | -2 | -3 | 2 |
| v8 | -32 | -5 | 3 |
| v10 | -1 | 0 | 45 |
| v11 | -3 | 1 | 18 |
| v13 | -2 | 3 | 9 |
| f1 | -2 | -3 | 36 |
| f2 | -1 | -5 | 45 |

The sixteen corners `h1,...,h16` have the following arrays, in that order:

    w      = (-5,-3,-3,-3,-2,-2,-2,-2,-2,-1,-1,-2,-1,-2,-2,-1)
    lambda = (-7,-12,-17,-22,-27,-32,-37,-42,-47,-52,-39,-19,-26,-9,-11,-13)
    t      = (12,15,18,21,24,27,30,33,36,39,39,27,39,21,30,39).

The central paths are

    v6--v7--v8--h10--h9--h8--h7--h6--h5--h4--h11--h3--h2--h12--h13
      --h1--h14--h15--h16--v5,
    v5--v4--v3,
    v5--f2--f1--v2--v10--v11--v13--v14--v12.

Here `v14` is D-type with `(w,lambda,m,n)=(-1,5,0,0)`; `v12` is its
private VF cluster, with `(-3,2,0,0)`. Thus the D attachment is `v13`,
where `(m,n)=(9,9)`. The VF cluster is the single negative-definite
`[-3]` vertex. It cannot be contracted to a smooth point: a point-blowup
exceptional tree over a smooth point has determinant of absolute value
one, whereas this cluster has determinant `-3`.

The repeated branches have the indicated ranges. Unless specified as a
section, every entry is a corner with `m=n=t`.

* For each `i=0,...,7`, attach `v8--a_i`, where
  `(w,lambda,t)=(-3,-4,2)`. Attach two paths
  `a_i--p_i1--p_i2` and `a_i--q_i1--q_i2`. Their data are
  `p_i1=(-2,-3,1,2)`, `q_i1=(-2,-3,2,1)`,
  `p_i2=(-1,-2,0,2)` of role Ps, and `q_i2=(-1,-2,2,0)` of role Qs.
* For each `i=0,...,4`, attach `v8--b_i2--b_i1--b_i3`.
  In index order 1,2,3, the triples `(w,lambda,t)` are
  `(-3,-4,3), (-1,-9,6), (-1,-3,3)`.
* For each `i=0,1,2`, attach
  `v8--c_i1--c_i2--c_i3--c_i4--c_i7--c_i6--c_i5`
  and `c_i7--c_i8--c_i9`. In index order 1 through 9 the arrays are
  `w=(-2,-2,-2,-4,-2,-2,-2,-2,-1)`,
  `lambda=(-4,-3,-2,-1,0,-1,-2,-1,0)`,
  `t=(3,3,3,3,3,6,9,9,9)`.
* For each `i=0,...,7`, attach `v5--d_i1--d_i2`, with triples
  `(-2,-1,9), (-1,0,9)`.
* For each `i=0,...,3`, attach `v5--e_i2--e_i1--e_i3`.
  In index order 1,2,3, the triples are
  `(-3,-1,9), (-1,-3,18), (-1,0,9)`.

This specifies 140 vertices and 139 edges without any choice of labels
after a determinant calculation.

## Boundary construction and the global identities

The function `source_framework()` in `build_counterconfiguration.py`
starts from one boundary line with self-intersection `1` and `lambda=-2`.
It records every operation. A blowup at a smooth boundary point on `E`
creates a `-1` vertex with `lambda_new=lambda_E+1`; a blowup at a node
creates a `-1` vertex with the sum of the two labels. Parent weights drop
by one. These formulas follow from `K_new=pi^*K_old+E_new` and the total
transform of the reduced boundary. The two blowdowns remove `v1`, then
`v9`, each a `-1` vertex of valency two at that step.

Before the joint tails there are 108 vertices. The eight `a_i` vertices
then have weight `-1`, label `-4`, and pole coefficient `t=2`. At two
distinct smooth points on each `a_i`, perform two consecutive smooth
boundary blowups. The two resulting length-two chains are the displayed
P and Q tails; the root's weight becomes `-3`. No VP or VQ cluster is
introduced. Altogether there are 141 blowups and two blowdowns.

Each operation can be performed on an SNC compactification of `A^2` and
preserves that open subset. On the boundary lattice a blowup adds an
orthogonal `[-1]` summand after an integral basis change, and a blowdown
removes one. Starting from `[1]` therefore gives

    signature(L)=(1,141-2)=(1,139),
    det(L)=(-1)^139=-1,
    K^2=9-141+2=-130=10-140.

The closed fixture was also checked directly, without relying on these
operation counts: rational symmetric elimination gives the same signature
and determinant, and `K` satisfies `K.E=-2-E^2` at all 140 vertices.

## Fibre, resonance, and budget verification

Let `T` be the 106 old corners before the 32 tail vertices are added.
For the explicit positive integer vector `t` in the table, direct
row multiplication gives

    W_T t = sum_{i=0}^7 e_{a_i}.

All `a_i` have `t=2`. At each such root the tail construction changes
the `m` fibre row by `-2*2+1+2=-1`, and changes the `n` fibre row by
`-2*2+2+1=-1`; this cancels that row's former value `1`. The two new
corner rows vanish as well. A terminal P-section has `A.E=1, B_Q.E=0`,
and a terminal Q-section has `A.E=0, B_Q.E=1`. Finally

    (A.v14,B_Q.v14)=(9,9),   (A.v12,B_Q.v12)=(0,0).

These are every row of `(F_A)`, `(F_B)`, and `(Sec)`. Since all sixteen
section pole orders are two, they imply

    A^2=B_Q^2=0,  A.B_Q=16,
    sum_P n_i=sum_Q n'_i=16.

Each section is a leaf, meets a corner with the other multiplicity one,
and has weight `-1=-2/2`. All P-sections are disjoint, all Q-sections are
disjoint, and there is no crossing between the two families. The D vertex
has exactly one corner neighbor and one private VF neighbor.

For every old corner, `rho=lambda+2t>=0` by the integer table. For the
new corners `rho=-3+1+2=0`; the old `a_i` also have `rho=0`.
Thus all corner resonance inequalities hold and every section attachment
has the forced defect zero. The ramification coefficients are

    r_C=m_C+n_C-1+rho_C >= 0,
    r_Ps=r_Qs=1,  r_D=4,  r_VF=1.

The D-type order is `e=5`, satisfying `1<=5<=16-1`. Its attachment has
the common slope `9:9`; there is only one D vertex. The VF label is two,
as required by the VF lower bound. No cap on weights, tree size, or
degree has been used. The per-corner and summed star identities follow
from the already checked adjunction and fibre rows and were separately
multiplied out by the checker.

The genera are nonnegative integers:

    K.A=8*(-3)+9*(5-1)=12=2*7-2,
    K.B_Q=12=2*7-2.

For completeness, the corner form is negative definite directly from
the fibre rows, without an assumed Hodge theorem. Put
`q_i=sum_{Qs attached at i} n'_k`, so `W_C m=-q`. For any real vector `z`,

    z^T(-W_C)z
      = sum_{ij edge in C} m_i*m_j*(z_i/m_i-z_j/m_j)^2
        + sum_i m_i*q_i*(z_i/m_i)^2.

The corner graph is connected, every `m_i>0`, and some `q_i>0`; hence
the right side vanishes only at `z=0`. The sole VF form is `[-3]`.

## A short Schur certificate for determinant minus one

Write `H` for the 138-vertex infinity block obtained by deleting `v14`
and `v12`. Its D attachment is `c=v13`. The following table lists the
determinant of each removable branch and the root diagonal of its inverse.
The roots are the vertices adjacent to `v8` or `v5`.

| branch | copies | determinant | root inverse |
|---|---:|---:|---:|
| a_i with its four tail vertices | 8 | -1 | -1 |
| b_i | 5 | -1 | -2 |
| c_i | 3 | -1 | -1 |
| d_i | 8 | 1 | -1 |
| e_i | 4 | -1 | -2 |
| v7--v6 | 1 | 3 | -2/3 |
| v4--v3 | 1 | 3 | -2/3 |

All these small determinants follow from the displayed branch tables by
leaf elimination. Their product is `9`. Eliminating them leaves one
24-vertex chain with consecutive weights

    (-31/3,-1,-2,-2,-2,-2,-2,-3,-1,-3,-3,-2,-1,-5,-2,-2,-1,
     -28/3,-1,-2,-3,-1,-3,-2),

ending at `c=v13`. The continuants `D_0=1`, `D_1=w_1`,
`D_j=w_j D_{j-1}-D_{j-2}` are

    (1,-31/3,28/3,-25/3,22/3,-19/3,16/3,-13/3,23/3,-10/3,
     7/3,-11/3,5,-4/3,5/3,-2,7/3,-1/3,7/9,-4/9,1/9,1/9,
     -2/9,5/9,-8/9).

Thus `det(H)=-8`, and deleting the terminal root gives the cofactor
`cof_c(H)=5`. The D/VF branch has matrix

    [[-1,1],[1,-3]],

whose determinant is two and whose cofactor at the D root is `-3`.
The determinant formula for two blocks joined by one edge now gives

    det(L)=2*det(H)-(-3)*cof_c(H)=2*(-8)+3*5=-1.

Reviewed CI-04b Lemma 4.1 yields
`disc(<A,B_Q>^perp)=-mu^2 det(L)=256`. An additional direct check forms
the 138-vector integral basis from that lemma and obtains determinant
256 and inertia `(0,138)` using rational elimination.

## First failed implication and surviving mathematics

The failed implication is exactly

    reduced skeleton + all stated numerical identities and budgets
      => nonunimodularity for mu>1.

The proof of S.1--S.4, the identity system, and the determinant formula
are not contradicted. The finite enumeration is also not contradicted:
this configuration has `mu=16`, 140 vertices, and corner weights down
to `-32`, outside its bounds. The corner determinant is `67108864`.

One useful general lemma from the induction attempt survives. If a full
matrix is obtained from the infinity block `H` by attaching private
branches at vertices in a set `T`, then its discriminant group surjects
onto

    G_infinity = Z^(rank H) / (H Z^(rank H) + sum_{c in T} Z e_c).

Proof: project the free vertex group onto the infinity coordinates. The
columns of the full matrix project to columns of `H`, root vectors
`e_c`, or zero. The projection descends to the claimed surjection. A
nontrivial finite `G_infinity` therefore obstructs unimodularity for all
VF choices. What fails is its proposed universal nontriviality. In the
counterconfiguration, `det(H)=-8` and `cof_c(H)=5` are coprime, so this
quotient is trivial: its order divides every maximal minor of `[H|e_c]`,
in particular 8 and 5.

The next actual-source implication must use information beyond these
integers. One precise missing adapter is the existence of simultaneous
polynomial functions with these pole divisors, whose restrictions on the
open plane have constant nonzero Jacobian. A tree that supports two
effective nef isotropic numerical classes does not supply their
base-point-free pencils or a Keller map. A source-specific exclusion
of this configuration would require additional geometry or algebra;
increasing the old search cap cannot repair the universal implication.

## Controls and review boundary

`verify_counterconfiguration.py` checks all 29 named conditions above
using a separately specified closed table and standard-library rational
arithmetic. It accepts the actual automorphism skeleton M1. The prior
`mu=3` local survivor fails exactly the unimodularity and canonical-square
conditions; the old search had stopped at its determinant before testing
`K^2`. Four deliberate mutations (D label, section pole order, VF weight,
and D weight) are rejected by the corresponding independent conditions.

The full command output and hashes are frozen in the handoff. These are
author calculations, not a fresh independent proof review. No claim is
made about novelty beyond the explicit adapter, the existence of the
numerical morphism as a rational or polynomial map, or the unrestricted
Jacobian target. No authoritative status file has been edited by this
worker, and no commit or push has been made.

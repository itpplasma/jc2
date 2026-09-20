# Primitive quartic braid images reduce to affine or almost simple

21 September 2026. **AUTHOR PROOF; no independent review or promotion.**
Astra discovery packet, restricted to group theory. No shared repository edit,
commit, representation enumeration, source reconstruction, or JC2 claim.

Research source: `9d31431809138eac0a7aee10e07fcb833bc45c7e` in
`/home/ert/proj/jc2`. At the final dependency check remote-tracking main was
`0c53cdd1e78322a8b5a13962bcdf748b794602fa`; the seven named dependencies below
were unchanged between those revisions. This packet remains pinned to the former.

## Contract and result

MODE: DISCOVER.

Let `rho:B4 -> Sym(Omega)` have faithful image `G` primitive on a finite set
of size `mu>1`, with marked standard meridians `a,b,c` satisfying

    aba=bab, bcb=cbc, ac=ca.

Write `f=|Fix_Omega(rho(a))|`. The new group-theoretic assertion is:

    If G is neither affine nor almost simple, then f <= mu/5,
    hence mu-3f >= 2.                                      (A)

Thus the necessary canonical-quartic source inequality

    mu-3f <= 1                                             (E)

forces a primitive image to be affine or almost simple. The newly covered
families are all simple-diagonal, compound-diagonal, and product-action
images, with no bound on degree or on the simple groups. The regular normal
perfect cases were already covered by C/34 and are explicitly reused below.
No Burau hypothesis, fold-stabilizer lattice condition, or special matrix
realization is used.

ESTABLISHED INPUTS: the braid presentation and elementary finite-group
arguments; the classical O'Nan--Scott structural theorem, imported at the
exact scope recorded below. C/22--23 establish the source C4 reductions but
are not required for (A). C/32 remains an independent author input.

FIRST SOURCE GAP: C/31's affine-open/source-Euler construction remains author
evidence; unrestricted geometric source coverage remains open. For the
group-theoretic reduction itself, no additional implication is proposed
without a proof below. This is not an independent audit of these proofs.

FALSIFIERS: a primitive Cartesian action whose normal generator fixes every
coordinate; or a diagonal element of order greater than two exceeding the
derived fixed-coset bound. Neither is inferred from finite samples.

## 1. Two elementary preliminaries

The braid generators are conjugate: `(ab)a(ab)^-1=b`, and similarly
`(bc)b(bc)^-1=c`. Consequently the normal closure of `rho(a)` in `G` is `G`.
In particular `rho(a)` is nonidentity when `mu>1`.

If `rho(a)^2=1`, conjugacy makes all three generator squares trivial.
The action then factors through the Coxeter quotient `B4/(a^2,b^2,c^2)=S4`.
That group is solvable. Such an image cannot contain a nontrivial perfect
subgroup, and in particular cannot be a nonaffine O'Nan--Scott case.

Every proper subgroup `C` of a finite perfect group `Q` has index at least
five: its transitive coset action at index at most four would have a
nontrivial perfect image inside solvable `S4`. Hence a nonidentity
automorphism of a finite perfect group fixes at most one fifth of its
elements. Its fixed elements form a proper subgroup.

## 2. Normally generated primitive product actions

Suppose `G <= Sym(Delta) wr S_l` in product action on `Delta^l`, where
`l>=2` and `m=|Delta|>=5`. Let `p:G -> S_l` be the coordinate projection.
If `p(rho(a))=1`, normal generation implies `p(G)=1`. But then every group
element preserves the partition by the first coordinate, which has `m`
parts of size `m^(l-1)`. This is a nontrivial invariant partition,
contrary to primitivity. Thus `p(rho(a))` moves a coordinate.

For an arbitrary product-action element `g=(h_1,...,h_l;pi)`, each cycle
of `pi` contributes the fixed points of the ordered product of its `h_i`.
One chosen coordinate determines all others around that cycle; consistency
requires that chosen value to be fixed by that ordered product. In
particular, if `c(pi)` is the number of cycles including singletons, then

    |Fix(g)| <= m^c(pi).

A nonidentity `pi` has `c(pi)<=l-1`, so

    fpr(rho(a)) <= 1/m <= 1/5.                           (B)

The O'Nan--Scott PA and CD cases have precisely such product embeddings,
with almost-simple or simple-diagonal base actions. In either case `m>=5`:
the base permutation group contains a nontrivial perfect subgroup and
cannot embed in `S_m` for `m<=4`. This proves (A) for both types.

The normal-generation hypothesis matters. A base-only 3-cycle on one
coordinate of `{1,...,5}^2` fixes `10/25` points, whereas a coordinate swap
fixes `5/25`. The former does not normally generate a group with nontrivial
coordinate projection.

## 3. Simple-diagonal actions: count cosets, not tuples

Let `T` be nonabelian simple, `n=|T|`, `r>=2`, `N=T^r`, and
`D={(t,...,t):t in T}`. The simple-diagonal action is on `Omega=D\N`,
of degree `n^(r-1)`. Its group normalizes `N`.

If `g` has no fixed point there is nothing to prove. Otherwise conjugate
by `N` so that `g` fixes `D`. Its conjugation automorphism of `N` preserves
`D`. An automorphism of `T^r` permutes the simple direct factors and acts
on each by an automorphism of `T`; preservation of `D` forces those
component automorphisms to coincide. Thus on left cosets it has the form

    [t_1,...,t_r] -> [alpha(t_{pi^-1(1)}),...,alpha(t_{pi^-1(r)})],

where `alpha in Aut(T)` and `pi in S_r`. A permutation centralizing the
transitive group `N` and fixing `D` is identity, so this description loses
no nonidentity point-stabilizer element.

A coset is fixed exactly when there is a common `u in T` such that

    alpha(t_{pi^-1(i)}) = u t_i for all i.               (C)

This common multiplier must not be set to one without justification.

Case 1: `pi=1`. Use the unique representative with `t_r=1`; (C) forces
`u=1`. Since `g` is nonidentity, `alpha` is nonidentity. Therefore

    |Fix(g)|=|Fix_T(alpha)|^(r-1),
    fpr(g)<=5^(-(r-1))<=1/5.                            (D)

Case 2: `pi!=1` has a fixed coordinate `j`. Normalize `t_j=1`, again
forcing `u=1`. For each remaining cycle of `pi`, choose one coordinate;
the rest are determined and may or may not satisfy the closing equation.
There are at most `n^(c(pi)-1)` fixed cosets. Consequently

    fpr(g)<=n^(c(pi)-r)<=1/n<=1/5.                      (F)

Case 3: `pi` has no fixed coordinate and `r>=3`. Work first with all
representative tuples. Choose `u`, then one seed coordinate per cycle of
`pi`. Equation (C) determines each remaining coordinate, with possible
additional closing restrictions. There are at most `n^(c(pi)+1)` pairs
`(u,(t_i))` satisfying (C). For each tuple the multiplier `u` is unique.
Every fixed coset has exactly `n` representative tuples. Dividing by `n`
therefore gives at most `n^c(pi)` fixed cosets, and

    fpr(g)<=n^(c(pi)-r+1)<=1/n<=1/5,                    (G)

because `c(pi)<=floor(r/2)` and `r>=3`. Changing representative merely
changes `u` and does not affect this division.

Case 4: `r=2` and `pi` swaps the coordinates. On the representative
`(t,1)`, the action is `t -> alpha(t)^-1`. Its square is `alpha^2`.
For the meridian `g=rho(a)`, the first preliminary gives `g^2!=1`: a
solvable quotient of `S4` cannot contain `N=T^2`. Thus `alpha^2!=1`, and

    Fix(g) subset Fix(g^2)=Fix_T(alpha^2),
    fpr(g)<=1/5.                                       (H)

This completes the diagonal proof, including the outer-automorphism and
factor-permutation cases. The involution restriction in (H) is real:
for `T=A5`, the plain swap acts by inversion and fixes `16/60>1/5` points.
It cannot be the meridian of a B4 image containing the diagonal socle.

## 4. Regular perfect cases and completeness

The remaining regular cases use the existing C/34 argument. If `Q` is
perfect, normal, and regular on `Omega`, and `g` fixes `o`, identify
`Omega` with `Q` by `q -> q.o`. The action of `g` becomes its conjugation
automorphism of `Q`. It is nonidentity if `g` is nonidentity; otherwise
`g` would fix every point. Its fixed subgroup has index at least five,
so `fpr(g)<=1/5`. A derangement already has ratio zero. This is precisely
the hypothesis of C/34's theorem, not just its later fold-kernel corollary.
It covers the nonabelian regular minimal normals in HS, HC, and TW.

The imported O'Nan--Scott alternative is: affine; almost simple; regular
nonabelian minimal normal subgroup; simple diagonal; or product action
with almost-simple or simple-diagonal base. The last three alternatives
are excluded by the preceding arguments. Each nonaffine alternative has
a nontrivial perfect subgroup, so `mu>=5`. Therefore the uniform ratio
bound yields `mu-3f >= 2mu/5 >= 2`, proving (A).

This enumeration of structural alternatives uses a classical theorem;
it is not derived from the bounded controls or from the braid presentation.

## 5. Source bridge and arbitrary transitive refinements

For the actual complete canonical quartic, its normalization is `A1`
and its affine singularities are two cusps and one node. Thus
`chi(A2\D)=1` and `chi(D_reg)=-3`. The general stratification formula of
C/31 gives

    1=mu-3d+sum_q n_q,   0<=d<=f,   n_q>=0.

It implies (E). Only nonnegativity of the actual singular-fiber counts
is needed: none of the explicit C/30 local-subgroup transports or C/21
peripheral words enters this particular implication. The source must
still have the actual meridian-marked B4 identification, and C/31's
general affine-open argument remains a separate author dependency.

For any equivariant surjection of transitive finite B4 sets
`Omega -> Lambda`, with fiber size `e`, fixed points map to fixed points,
giving `f_Omega<=e*f_Lambda`. Hence the C/37 refinement inequality is

    |Omega|-3f_Omega >= e*(|Lambda|-3f_Lambda).

Every transitive refinement of a primitive quotient covered by (A) is
therefore excluded by (E), irrespective of whether that quotient has
an independent geometric realization. In particular every nonaffine
primitive quotient of a surviving canonical-quartic source action must
be almost simple. This assertion needs no inheritance of C4, the full
fold condition, or C/32's abelianization lattice.

## 6. Classical source and exact local evidence

CLASSICAL-IMPORTED: M. W. Liebeck, C. E. Praeger, J. Saxl,
*On the O'Nan--Scott theorem for finite primitive permutation groups*,
J. Austral. Math. Soc. A 44 (1988), 389--396,
[DOI](https://doi.org/10.1017/S144678870003216X).
The actual primary text was read at the following scope: Section 1,
pp. 390--391, definitions III(a) and III(b), including the common
point-stabilizer automorphism and the product-action base types; and
Section 2, p. 392, the completeness theorem. The regular-normal clause
is also explicit in III(c) and in the start of the proof on p. 392.
[Primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9286080793AA683DFB749077A44F9305/S144678870003216Xa.pdf/on-the-onan-scott-theorem-for-finite-primitive-permutation-groups.pdf).
The imported theorem was not independently reproved in this packet. Its
published proof invokes Schreier's theorem on solvability of outer
automorphism groups at pp. 394--395; no claim that the full classical
import is independent of finite-simple-group classification is made.

As a second primary statement, Burness--Liebeck--Shalev,
*Generation and random generation: from simple groups to maximal subgroups*,
Adv. Math. 248 (2013), 59--95, Section 10, author PDF p. 30, gives exactly
the four-way split into almost simple, regular minimal normal, simple
diagonal, and product with almost-simple/simple-diagonal base. This
paragraph and its named hypotheses were read directly.
[Author PDF](https://www.ma.ic.ac.uk/~mwl/maxgenfinal.pdf).

The new fixed-point arguments are elementary rederivations/application
arguments; novelty is unresolved. They use no external fixed-point-ratio
bound, case-by-case list of simple groups, or Burau image theorem.

Exact bounded controls are in `/tmp/astra-nonaffine-primitive-check.py`.
They implement permutations of A5 and the action on normalized actual
diagonal cosets, then count fixed points directly. Python 3.14.7;
command: `python3 /tmp/astra-nonaffine-primitive-check.py`; exit status 0.
Captured output: `/tmp/astra-nonaffine-primitive-check.log`.

    r=2: 188 non-involutive actions; maximum fpr=1/12
    r=3: 720 actions; maximum moving-coordinate fpr=1/60
    r=2 coordinate swap involution: fixed=16/60
    r=3 pure 3-cycle: fixed=21/3600
    r=3 coordinate swap with fixed coordinate: fixed=60/3600
    r=4 double swap with no fixed coordinate: fixed=960/216000
    Product degree 25: moving swap fixed=5; base-only 3-cycle fixed=10

The r=2 actions are induced by all 120 S5-conjugation automorphisms and
both coordinate permutations, omitting those whose actual permutations
square to identity. The r=3 check uses all 120 times 6 actions. These
are finite consistency and mutation controls, not B4 image enumeration
or an independent mathematical review.

SHA-256 of checker:
`a2e9ee50b7903cf1a26a5b8424c1ccc8158f2e42e9fae289375d465d51052a80`.
SHA-256 of log:
`75eb57703d775380e86e345674bf90448c5844c2c9c49a1031a3fa396959197a`.

Frozen dependency Git blobs, in `research/frontier-global-20260920/C/`:

    C/22 539ae1b4b19fed8321cbaab6920b0fab3ea01738
    C/23 6f9ffe1761a5a174e32bdd3f17b8c03ef3423349
    C/31 37ce02085f094335ab722588d6bbdecd57178d13
    C/32 db9d84b55d82c7d4060590c270ca63b8d97aa7ad
    C/34 b338e29509571b2b7b710dc50caa309fa8abf1a7
    C/37 1e3879a3d532326e09ded7661a9500f295034c0d
    C/40 b1230adfe378334583315058e57d7103e3ceb0cb

## Handoff

RESULT: PA/CD/SD exclusion in every degree, completing the nonaffine
O'Nan--Scott reduction to almost-simple images when combined with C/34.
SURVIVING CONDITIONAL SUFFIX: a universal almost-simple exclusion, plus the
separate affine lane and source adapters, would advance the quartic case.
NON-CLAIMS: almost-simple exclusion; affine exclusion; C4 for all braid
actions; universal canonical-quartic exclusion; unrestricted JC2; review.
NEXT DISTINCT ACTION: fresh independent audit of the product normal-
generation step, the common multiplier count, the r=2 square argument,
and the exact O'Nan--Scott/source applicability; continue the distinct
almost-simple lane rather than enumerate more product/diagonal degrees.


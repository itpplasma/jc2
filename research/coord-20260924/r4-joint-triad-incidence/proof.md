# Six special-fibre incidence passports for the R4 triad

24 September 2026. Author packet for independent mathematical review.
Base: `77291e665180ccd32f81d5e533704990a0483823`.
Status: AUTHOR-PROOF of a necessary incidence reduction. R4 remains open.

The reader is a source-geometry reviewer. The purpose is to bound the
complete special-fibre incidence problem before seeking its missing global
obstruction. This packet neither constructs a compatible original source
nor excludes any of the six surviving incidence passports.

## Carrier and reviewed inputs

Work with the actual degree-eleven original-plane Keller source in the R4
`f=2,r=4` carrier, complete support `D union D'`, and precisely the missing
primes `E(3,2), E'(2,1)`. Put `u=y o F`, `v=x o F`. The three-polar adapter
supplies polynomials `A,B,W=B-A` on the original plane with

```
(A,B)=1,  ABW!=0,  B J(u,A)-A J(u,B)=ABW,
t=B/W,   C(u,t)=C(a,b),   du nowhere zero.
```

Use the actual proper surface `Z` obtained by normalizing
`A1_u x P1_v` in the source field, with three disjoint polar sections.
The reviewed residue adapter proves that every finite fibre is connected,
reduced, of arithmetic genus zero, and every irreducible component meets
the source and carries at least one of the three polar marks. Its incidence
graph is a tree of smooth rational components, allowing a seminormal triple
point. All intersection points lie outside the smooth source fibre.

The residue basis `alpha0=dt/t`, `alpha1=dt/(t-1)` extends to these fibres.
Its marked residue vectors are `(1,0),(0,1),(-1,-1)`, and on the source
`du wedge alpha0=A da wedge db`, `du wedge alpha1=B da wedge db`.

The reviewed five-horizontal theorem retains exactly the three polar
sections and the two irreducible degree-four missing curves in
`A1_u x P1_t`. If `s` vertical fibres are omitted from the open image of
`X minus V(ABW)`, and `n` counts irreducible factors of `ABW`, it proves
`n=4+s`. These hypotheses retain the actual mate and both finite missing
primes; they are stronger than the abstract triad alone.

Exact dependencies, including reviews, are hashed in `freeze.json`.

## The incidence reduction

Let `a` count fibres with two irreducible components, `b` those with three
components forming a chain with two nodes, and `c` those with three
components meeting at one seminormal triple point. Then

```
c=s,       a+2b+2s=4,       n=4+s<=6,       s<=2.
```

The complete list of unlabelled count passports is

| a | b | s | n |
|---|---|---|---|
| 4 | 0 | 0 | 4 |
| 2 | 1 | 0 | 4 |
| 0 | 2 | 0 | 4 |
| 2 | 0 | 1 | 5 |
| 0 | 1 | 1 | 5 |
| 0 | 0 | 2 | 6 |

These counts leave the assignment of the polar labels, pole orders,
intersection positions, and the two degree-four boundary curves open.

## Residue calculation on every component

At most three components occur, since each carries a distinct polar mark.
For one component the three marks lie on one smooth projective line.
For two components there is one ordinary node, and the marks distribute
as `(1,2)`. For three components there is one mark on each; the incidence
tree is either a chain with two ordinary nodes or one triple point.
The arithmetic-genus-zero and seminormal assertions rule out additional
intersections, self-intersections, and cycles.

For a component `C`, consider the two restrictions of `alpha0,alpha1` on
its normalization. Their rank is the rank of their residue vectors at
all polar marks and intersection branches on `C`: a meromorphic
differential on `P1` with these simple poles is uniquely determined by
its residues. At an ordinary node the branch residue vector is the sum
of the marked residue vectors on the opposite side of the cut. At a
triple point the branch residue is the negative of the marked vector
on that component. Residues on each component sum to zero.

A terminal component carrying one mark has just two distinguished
points. The restriction space has rank one, with ratio fixed by its
marked residue vector. A mark labelled `0`, `1`, or `infinity` therefore
gives respectively `B=0`, `A=0`, or `W=0` on its source open. Each such
component is exactly one component of `V(ABW)`.

A component with three distinguished points has residue vectors of
rank two. In every case here these are the three vectors
`(1,0),(0,1),(-1,-1)`, possibly permuted. Choose a projective coordinate
taking their points to `0,1,infinity`; the differentials become
`dt/t` and `dt/(t-1)` up to the induced mark permutation. Their ratio
is nonconstant. Each of the three combinations defining `A,B,W` has
two simple poles and no zeros away from the distinguished points.
Consequently this component contributes no component to `V(ABW)`;
its source open is nonempty and its image under `(u,t)` is nonconstant.

It follows that an irreducible fibre contributes zero triad components;
a two-component fibre contributes one; a three-component chain
contributes two (its ends); and a triple-point fibre contributes three.
In the chain the middle component survives in the open image. Precisely
the triple-point fibres have all source components in `V(ABW)`, so
precisely those whole vertical target fibres are omitted. Thus

```
n=a+2b+3c,     s=c.
```

Combining with the reviewed complete-boundary equality `n=4+s` gives
the asserted equation and the six nonnegative integer solutions. No
assumption that vertical omissions vanish is used.

## First gap and falsifiers

The missing implication is an incompatibility between one of these six
actual marked incidence configurations and the simultaneous embeddings
of the two degree-four missing curves with the actual mate. The residue
rank calculation places no restrictions on those embeddings sufficient
to prove such an incompatibility. In particular, a count passport is
not a constructed boundary or a Keller source.

The closest three-hyperbola plane control has an extra contracted
affine line and an extra horizontal section, so it fails the original
triad identity and the complete five-horizontal input. The abstract
degree-eleven line-cover passport lacks this plane realization. Neither
is an exact compatible control for the present carrier.

A falsifier of this reduction would be a fibre at the reviewed exact
contract whose residue restrictions have ranks different from those
computed above, or whose whole vertical omission differs from the
all-components-contracted criterion. An arbitrary smooth family without
the three-polar residue extension does not meet that contract.

The finite checker independently computes the residue ranks by cutting
marked component trees, then lists the admissible count passports.
It verifies the finite combinatorics, not the reviewed source adapters.
The proof is specific to rational curves in a surface and makes no
claim about the three-dimensional normalization control.

## Novelty check

The registry, atlas, route ledger, five-horizontal proof and review, and
the earlier complete-divisor balance were checked. `n=4+s` is already
reviewed and is reused here. The added assertion is the identification
of omitted vertical fibres with triple-point fibres, together with the
component classification yielding six passports and `s<=2,n<=6`.
No new contradiction, no-go theorem, or source construction is claimed.

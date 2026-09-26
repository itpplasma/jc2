# Unequal-r cone diagnostic: `(3,4)` and `(4,5)`

24 September 2026. **AUTHOR-PROOF; exact topology scope, review pending.**

## Claim and scope

Let

```text
C = {y^3 = x^4},             E_λ = {y^4 = λ(x-1)^5},
X_λ = C² \ (C ∪ E_λ),        λ ≠ 0.
```

For `λ^3 ≠ 16^16/15^15`, the two curves meet at 16 distinct transverse
affine nodes, and the labelled deletion map is an isomorphism

```text
Δ: π1(X_λ) → π1(C²\C) × π1(C²\E_λ)
   ≅ T(3,4) × T(4,5).
```

Positive meridians of `C` and `E_λ` go to the corresponding labelled factors.
Thus their component-meridian normal images commute in the full affine
complement. This is a topology diagnostic, not a claimed Keller carrier.

## Exact intersections and complete infinity link

Parametrize `C` by `(x,y)=(t^3,t^4)`. Its intersections with `E_λ` are the
16 roots of

```text
t^16 - λ(t^3-1)^5 = 0.
```

The polynomial and its derivative have a common root only at `t^3=16` and
`λ^3=16^16/15^15`. Away from that value all 16 roots are simple. Their
`x=t^3` coordinates are distinct: if two roots have the same `x`, they are
related by a cube root of unity, and substitution in the equation forces
them equal. At a common point the tangent slopes are `4y/(3x)` and
`5y/(4(x-1))`; equality forces `x=16`, which is excluded by the same
parameter condition. The apices are separate and are not among these nodes.

In projective coordinates near the common infinity point, put
`u=X/Y`, `v=Z/Y`. The two labelled branches and the line at infinity have
germs

```text
C:     v = u^4,
E_λ:   v = λu^5 + O(u^9),
L∞:    v = 0.
```

The contacts with `L∞` are 4 and 5; the mutual infinity contact is 4. Hence
the 16 finite nodes plus the infinity intersection of multiplicity 4 exhaust
the projective Bezout number `4·5=20`. This infinity link is retained in the
deformation below; Oka–Sakamoto is applied only to an auxiliary affine
arrangement, not to `C ∪ E_λ`.

## The lcm-12 cover and its labelled filling map

Use `ρ(x,y)=(x,Y=y^12)`. The base arrangement is

```text
D: Y=0,       A: Y=x^16,       B: Y=λ^3(x-1)^15.
```

With `ζ=i`, `η=exp(2πi/3)`, its full affine preimage is

```text
H: y=0;
A_j: y^3=ζ^j x^4,             j∈Z/4;
B_k: y^4=η^k λ(x-1)^5,         k∈Z/3.
```

Let `U=C²\(D∪A∪B)` and `V=ρ^{-1}(U)`. Then `V` is the regular
12-cover classified by `φ:π1(U)→Z/12`, with a positive `D`-meridian sent to
1 and `A,B` meridians sent to 0; `π1(V)=ker φ`. The deck generator
`y↦exp(2πi/12)y` sends `A_j↦A_(j+1)` and `B_k↦B_(k+1)`.
There are four irreducible components over `A` and three over `B`; each
`A_j→A` has generic degree 3 and each `B_k→B` generic degree 4.

The base infinity data are also retained. The projective closures of `A,B`
meet at `[0:1:0]`; there, in `u=X/Y,v=Z/Y`,
`A: v^15=u^16` and `B: v^14=λ^3(u-v)^15`, with branch orders `(15,16)`
and `(14,15)`. Pulling the second equation back to `u=t^15,v=t^16` gives
intersection multiplicity 224. Their finite intersection number is 16,
so `16+224=16·15`. The line `D` meets `A,B` only at their affine apices
with multiplicities 16 and 15; its infinity point `[1:0:0]` is separate.

The selected source complement is obtained by filling `H,A_1,A_2,A_3,
B_1,B_2` in `V`, retaining `A_0,B_0`. If `μ_H, μ_Aj, μ_Bk` are based
positive meridians of those named components in `V`, the exact quotient is

```text
π1(X_λ) = ker φ / << μ_H, μ_A1, μ_A2, μ_A3, μ_B1, μ_B2 >>.
```

The cover has no suppressed components. For every `j,k`, `A_j∩B_k` consists
of 16 nodes above the roots of `x^16=λ^3(x-1)^15`; each such node has a
unique `y` because `gcd(3,4)=1`. The 12 label pairs are one orbit of the
simultaneous deck shift. Within the deck families, distinct `A_j,A_l` meet
at `(0,0)` with multiplicity 12 and distinct `B_k,B_l` at `(1,0)` with
multiplicity 20. The
added line `H` meets these families at those apices with multiplicities 4
and 5.

At infinity the full preimage has `H` at a separate infinity point and, at
`[0:1:0]`, all seven labelled branches

```text
A_j: v=ζ^j u^4;       B_k: v=η^k λu^5+O(u^9).
```

Their pairwise contact orders are 4 for two `A` branches, 5 for two `B`
branches, and 4 for an `A`/`B` pair. The formula above gives the required
labelled deletion/filling map, but its kernel is not evaluated by copying
S10's common-exponent Schreier argument: all seven deck components, their
apices, and the 12 label pairs remain present until the six stated fillings
are imposed.

## Full affine braid presentation

It is enough first to take `λ=ε` with `0<|ε|` sufficiently small (for
example `ε=10^-100`). Set
`δ=1/20` and on `|x|≤δ` deform the four `E_ε` sheets by

```text
y^4 = B_s(x),       B_s(x)=ε((1-s)(x-1)^5-s),       0≤s≤1.
```

Here `|(x-1)^5+1|<0.277`, so `0.723|ε|≤|B_s|≤1.277|ε|` and `B_s`
never vanishes. On `|x|=δ`,
`|B_s|^3<δ^16` for small `ε`; Rouché gives exactly 16 roots of
`x^16=B_s(x)^3` inside the disk. At each root
`|x|=Θ(|ε|^(3/16))`, so `16x^15` dominates `3B_s^2 B_s'` for small
`ε`; all roots stay simple. The two branches
are transverse since equality of their slopes would require
`16B_s=3xB_s'`, impossible from `|B_s|≥0.723|ε|`, `|B_s'|≤6.078|ε|`,
and `|x|≤δ`. Each root has one `y`, so the 16 node critical values remain
distinct. These coarse bounds hold, for example, at `ε=10^-100`: the
derivative comparison is
`3(1.277)^2(6.078)|ε|^3 < 16(0.723)^(45/16)|ε|^(45/16)`.
The cusp of `C` stays at `x=0`; there are no other events in this disk. At
`s=1`, the four sheets are the four horizontal lines `y=c_j`, `c_j^4=-ε`.

The auxiliary arrangement `C ∪ ⋃_{j=0}^3{y=c_j}` has degree 4 and degree 4
factors, with exactly 16 distinct affine transverse intersections and no
intersection at infinity between those two factors. Oka–Sakamoto therefore
identifies its natural deletion map with

```text
π1(C²\C) × π1(C²\⋃{y=c_j}) = T(3,4) × F(b_0,b_1,b_2,b_3).
```

The displayed deformation is a relative labelled braid isotopy of the
actual `(3,4)` cusp plus the four `(4,5)` sheets over this disk: it preserves
all 16 node tori and the cusp, and moves no singularity through the boundary.
Consequently the complete van Kampen relators from `x=0` and the 16 nodes
make the `C` meridian factor commute with each of the four `E_ε` sheet
meridians, with no relation among the four sheet meridians yet.

All 16 cross nodes lie in `|x|<δ`. In a disk about `x=1`, the three `C`
sheets are separated from the four `E_ε` sheets; along the corridor between
these disks the two sets remain in disjoint `y`-disks. The only remaining
finite braid event is the `(4,5)` cusp at `x=1`. Its four-strand monodromy is
the positive Coxeter braid `δ_4^5`, where `δ_4=σ_1σ_2σ_3`; the Artin
van-Kampen quotient on the `b_j` is `T(4,5)`. It acts trivially on the
separated `C` block. Thus the full affine presentation splits as

```text
G = < a_1,a_2,a_3,b_0,b_1,b_2,b_3 |
      R_(3,4)(a), R_(4,5)(b), [a_i,b_j]=1 for all i,j >
  ≅ T(3,4) × T(4,5).
```

Here `R_(p,q)` is the Artin van-Kampen set obtained by fixing every free
meridian under the braid `(σ_1⋯σ_(p-1))^q`; its quotient is the complement
group of `y^p=x^q`. The GAP reconstruction is in `gap_reconstruct.g` and
records the two component braid relator counts, 12 cross commutators, and
`H_1(G)=Z²`. It is an algebraic reconstruction of the stated Artin
presentation; it does not certify the geometric disk isotopy.

The factor groups are normally generated by their positive meridians. The
two natural deletion maps are therefore precisely the projections in this
presentation, and the normal meridian images are `T(3,4)×1` and
`1×T(4,5)`. No finite quotient with noncommuting component normal images
can exist for this cone pair.

As a homology cross-check, `H_1(G)=Z²` and group homology
`H_2(G;Z)=Z`, since each torus-knot group has `H_2=0`. The space itself has
`H_2(X_ε;Z)=Z^16`: the one-point compactifications of the two components
are spheres meeting at the 16 affine points and the common infinity point,
and Alexander duality applies. Each positive node torus maps to the same
cross-factor generator in group `H_2`; the sixteen space classes must not
be confused with sixteen group-homology generators.

The small-`ε` computation gives a nonempty open parameter sector. For every
`λ≠0` with `λ^3≠16^16/15^15`, the finite nodes remain distinct and
transverse and the full labelled infinity link retains the same branch
orders and contacts. The parameter complement is connected, so the same
marked group presentation holds throughout that exact generic class.

## Frontier record

**MODE / RESULT:** DISCOVER — exact unequal-`r` marked product proved for
the generic `(3,4),(4,5)` cone pair; independent review pending.

**CLAIM AND SCOPE:** the labelled deletion map is `T(3,4)×T(4,5)` for
`λ≠0`, `λ³≠16^16/15^15`.

**EVIDENCE:** exact 16-node and infinity calculations; explicit lcm-12
cover/filling labels; relative braid isotopy to the 16-node auxiliary
arrangement; Oka–Sakamoto on that auxiliary arrangement only; separate
Artin presentation and GAP abelianization reconstruction.

**FIRST GAP:** none for this topology theorem. The generic unequal-`r`
cover/filling kernel itself was not evaluated; the direct braid argument
settles this exact pair without it.

**SURVIVING CONDITIONAL SUFFIX:** if an actual Keller source admits exactly
these two components and the full C126/C168–C170 retained-source interfaces,
the reviewed one-active argument can consume the commuting normal images.

**NON-CLAIMS:** no Keller source admission, no general unequal-`r` theorem,
no shared-slope or arbitrary-contact extension, and no unrestricted JC2
conclusion.

**NEXT DISTINCT ACTION:** fresh independent review of the disk braid
isotopy, full infinity marking, and the two labelled deletion maps; then
test a different unequal-`r` pair only if the review closes these bridges.

**PROVENANCE:** working base `de4c2a107186eeec260021c83740fa3a409a2290`;
the S09/S10 proofs, reviews, freeze, and mathematical-contract inputs were
checked against `strategy-round/source-manifest.json`. The task source round
is based at `0993a6938316401812e1a04fd3f74966e276080c`; hashes for this
author packet are recorded in the adjacent `freeze.json`.

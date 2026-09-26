# Connected pencil fibres impose an actual-source monodromy condition

26 September 2026. **AUTHOR-LEVEL — genuine narrowing; independent review pending.**
Consumer: `ROW8C_GEOM_CONSUMPTION`; assigned capsule: `nodal-monodromy`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

**New delta.** For the same polynomial Keller source, the pullback of the
m=9 cubic pencil has geometrically connected generic fibre. Consequently
monodromy of the *complete punctured target pencil fibre* is transitive on
all `mu` sheets. This uses the polynomial source and exact everywhere-nonzero
Jacobian, and does not assume descent to the three-component complement.
The reviewed degree-216 action fails this condition if proposed as the
whole descended source action: its fibre subgroup has 24 orbits of size 9.
The condition remains compatible with both retained-prime groupings, as an
explicit degree-27 control below shows. No m=9 exclusion is asserted.

## Frontier and unchanged source

The newest capsule result and independent review already settle the kernel
criterion for `j: U -> W`: source descent holds exactly when the actual
meridians of every extra nonproper component act trivially. Reproving that
criterion or recounting the marked target group is dominated work. The
unresolved source-to-action implication pursued here is different: **which
pencil-fibre orbit partitions can an actual plane source admit?**

Keep `F=(P,Q): X=A^2 -> A^2`, `det DF=c in C*`, the same field extension
of degree `mu`, and the same finite normalizer `X -> Y -> A^2`. All target
coordinates below are in the already reviewed common affine target frame.
Let

`H(X,Y)=Y^2-X(X-3/4)^2`, `h=H(P,Q)`,

`D0={H=0} union {H=-1/16} union Gamma3`,

`U=A^2 \ S`, `W=A^2 \ D0`, where `S` is the complete actual nonproper set.

For generic `t`, write `C_t={H=t}` and `V_t=C_t \ S`. This retains every
intersection with every extra component of `S`, not only the four points
cut out by `Gamma3`. Source and target infinity are not filled implicitly.

## The source theorem

**Theorem.** More generally, let `F:A^2_C -> A^2_C` be any polynomial map
with everywhere nonzero Jacobian, and let `K` be a nonconstant target
polynomial with finite critical locus. Then `k=K o F` has geometrically
connected generic fibre. Equivalently `C(k)` is algebraically closed in
`C(x,y)`. For the finite cover over the complete nonproper complement, its
restriction to a generic punctured `K`-fibre is connected. Its monodromy on
the `mu` sheets is therefore transitive.

**Proof of the polynomial assertion.** The chain rule and invertibility of
`DF` give `Crit(k)=F^{-1}(Crit(K))`. An everywhere invertible differential
makes `F` quasi-finite, so this is a finite set.

Here is a proof of the needed scalar-polynomial lemma, including its
infinity condition. Resolve the rational map `k:P^2 --> P^1` only above
source infinity, obtaining a smooth projective rational surface `Z` and a
proper morphism `f:Z -> P^1`. Its Stein factorization is

`Z --g--> C --r--> P^1`,

where `C` is a normal projective curve, `r` is finite, and `g` has
geometrically connected fibres. A line in the original affine plane on
which `k` is nonconstant induces a nonconstant map from its projective
normalization `P^1` to `C`. Riemann--Hurwitz gives `C=P^1`.

Put `T=r^{-1}(infinity)`. The unchanged affine source `X` maps into
`C \ T`, since `k` is polynomial. If `T` contained distinct points `p,q`,
a rational coordinate with divisor `p-q` would pull back to a nonconstant
unit on `A^2`. That contradicts `C[x,y]^*=C*`. Thus `T` has exactly one
point. Choose that point as the infinity of `C`: then `g|_X` is a
polynomial `g0`, and `r` is a one-variable polynomial `R`. Hence

`k=R(g0)`.

If `deg R>1`, choose a root `alpha` of `R'`. The nonconstant polynomial
`g0-alpha` has a nonempty zero curve, and `dk=R'(g0) dg0` vanishes along
that curve, contradicting finiteness of `Crit(k)`. Therefore `deg R=1`.
The generic projective fibre is smooth and geometrically connected, hence
geometrically irreducible. Passing back to `X` removes finitely many points
from it; vertical boundary components are avoided by choosing generic `t`.
The affine generic fibre is consequently geometrically connected as well.
This also proves the stated constant-field assertion.

The proper Stein factorization used here is
[Stacks Project, Theorem 37.53.4, tag 03H0](https://stacks.math.columbia.edu/tag/03H0).
The theorem and proof were read on 26 September 2026. Its required proper
map and locally Noetherian base are the resolved `Z -> P^1_C`; no properness
of the original Keller map is assumed. The argument above supplies the
additional rationality, unit, and critical-locus steps.

**Proof of the covering assertion.** Choose `t` outside the finitely many
exceptional values just used and outside values of vertical components of
`S`. The smooth connected affine curve `k^{-1}(t)` loses only finitely many
points on deleting `F^{-1}(S)`: quasi-finiteness rules out a curve over any
point of the finite set `{K=t} intersect S`. Its complement is still
connected. It is exactly the degree-`mu` finite étale cover of
`{K=t} \ S` obtained by restricting the original source cover. Connected
covers have transitive monodromy. This proves the theorem. QED.

For the actual m=9 pencil, `H_Y=2Y` and
`H_X=-(X-3/4)(3X-3/4)`; its critical locus is the two reviewed nodes
`(3/4,0),(1/4,0)`. Thus every hypothesis holds for the original source.
No finite jet, replacement source, termination cutoff, or retained-prime
genus assumption enters the proof.

## Consequence for descent and the reviewed hostile action

Choose a common basepoint in `V_t` and transport it to the existing target
frame. Let `G_t` denote the image of `pi_1(V_t)` in `pi_1(U)`. The exact
necessary source condition is

`rho_U(G_t) acts transitively on the mu sheets`.                 (CT)

If `rho_U = bar_rho o j_*`, this implies transitivity of the marked-fibre
subgroup of `pi_1(W)`, generated in the reviewed frame by the two handle
loops `a,b` and the four finite puncture meridians `c_1,...,c_4`. The infinity
meridian is their boundary word; it is retained and adds no independent
generator. Indeed, deleting the extra finite points gives a surjection
`pi_1(V_t) -> pi_1(C_t \ D0)`. Thus the extra-component issue does not
invalidate (CT), but it remains essential when applying it to `W`.

In the reviewed 216-sheet action all `c_i` are identity, and `a,b` translate
the `F_3^2` coordinate of `F_3^2 x {1,...,24}` while fixing the second
coordinate. Its marked-fibre group has exactly 24 orbits, each of size 9.
It cannot equal a descended actual-source action. This preserves its fully
reviewed status as a **target-group** countermodel. If its stated generator
images occur merely as partial data before descent, additional source
meridians could connect those orbits; that case is not excluded.

For comparison, every actual irreducible target curve has a retained
preimage divisor: its nonconstant defining polynomial remains nonconstant
under the dominant `F`, and an étale pullback is generically reduced.
Consequently its meridian has a fixed sheet. This is only a necessary
condition; a fixed sheet need not be retained. The 216 action also fails
this weaker test at both nodal meridians. To establish that (CT) is a
strictly different discriminator, replace its 24-label factors by
`A=(123), B=(124)` on four labels. The resulting transitive degree-36
representation has three fixed sheets at each nodal meridian, yet its
fibre subgroup has four orbits of size 9. Thus adding fixed sheets does
not repair the missing connected-fibre condition.

## A repair that passes (CT), and the next source obstruction

A stronger control uses the order-27 Heisenberg group

`N=F_3^2 x F_3`, `(v,z)(w,t)=(v+w,z+t+det(v,w)/2)`.

Let `a,b` act by left translations by `((1,0),2),((0,1),1)`, respectively.
Let `gamma0,gamma-` act by `(v,z) -> (T0 v,z),(T- v,z)`, with the reviewed
matrices `T0(x,y)=(x-y,y)`, `T-(x,y)=(x,x+y)`. These are group automorphisms.
Direct multiplication gives all four reviewed semidirect relations. In
particular `[a,b]` translates the central coordinate by one, so `a,b`
generate a transitive regular action on all 27 labels. Pull the unmarked
representation back to `W`; then every `c_i` acts trivially. Each nodal
meridian has nine fixed sheets. Thus this control passes (CT) and the
fixed-sheet condition.

The nodal subgroup has three singleton orbits and three eight-element
orbits, one of each kind at each central coordinate. On each eight-element
orbit the seven words

`gamma0, gamma0, gamma0^2, gamma-, gamma-, gamma-, gamma-`

have type `1^2 3^2`; their inverse product at infinity has type `2^1 6^1`.
Thus each such residue-cover datum has total ramification `7*4+6=34` and
`2g-2=-16+34`, giving `g=10`. Select the required index-three cycles either
in one eight-element orbit or in two different such orbits. Both prime
allocations and the double-root square survive this local test, with all
unselected cycles and infinity included. This is still an abstract marked
allocation, not actual prime identification or a verified `epsilon_B`.

**The second, universal source condition.** Put
`H_s=pi_1(F^{-1}(U))`, identified with the sheet-stabilizer subgroup of
`pi_1(U)`. Filling the actual retained divisors back into `X=A^2` gives

`H_s / <<actual retained source meridians>> = pi_1(X) = 1`.       (SF)

The kernel statement follows by perturbing nullhomotopy disks to meet the
smooth divisor locus transversely; each intersection contributes a
conjugate meridian. Singular points have real codimension four and can be
avoided. Since `F` is étale on `X`, each retained meridian lifts a target
meridian with cycle length one, not a higher power.

There is a rigorous permissive test for a candidate descended action:
form its sheet-stabilizer subgroup and fill **every** fixed-sheet lift of
every target-component meridian. Actual retained markings are a subset,
so a nontrivial resulting quotient rejects the candidate. Filling missing
unramified sheets as well only weakens this rejection test; it never
identifies fixed sheets as retained. If descent holds, `H_s` surjects onto
the candidate stabilizer, so omitted extra components do not invalidate
this necessary quotient test.

**Exact falsifier of the 27-sheet repair.** After filling all the `c_i`
lifts, its stabilizer is computed in the reviewed unmarked presentation
on `a,b,gamma0,gamma-`. The Schreier graph has 27 vertices and 108 directed
generator edges. Its four relators lift to 108 cell boundaries. Fill all
18 fixed-sheet nodal meridians. The certificate in
`verify_fibre_orbits.py` assigns integral weights to 36 edges, zero to all
others, and checks:

- every lifted relator has total weight zero;
- every one of the 18 filled meridians has weight zero;
- zero-weight edges connect all vertices;
- an edge of weight one therefore closes to a loop of period one.

This defines a surjection of the resulting quotient group onto `Z`.
It violates (SF). Thus the 27-sheet repair is also impossible as a whole
**descended** plane-source action, although it passes (CT) and both root
allocation tests. The certificate uses the right action `v.g=rho(g)^-1(v)`;
this fixes the word/composition convention. A deliberately changed edge
weight fails the relator test. No numerical approximation or finite-search
cutoff is used. The exact computation proves this finite representation's
failure only; the universal statements are the source theorems (CT),(SF).

## Scope, first gap, and next action

**Result:** two necessary conditions obtained from the same entire source:
connected generic-pencil monodromy and triviality after retained-divisor
filling. They reject the reviewed 216 control and a fibre-transitive
27-sheet repair, respectively. The 36-sheet control separates the first
condition from merely adding fixed sheets. One compact script reproduces
all finite assertions in under one second; the declared limit was 120 s.

**First unresolved implication:** neither (CT) nor (SF) computes the actual
extra-component inertia or proves that it is trivial. They do not establish
that every action satisfying the complete actual-source conditions fails,
and they do not determine the seven actual based residue-loop words. The
source descent question and unrestricted retained-prime grouping remain
open. Extra-component inertia may join blocks or prevent descent entirely.

**Surviving conditional suffix:** the reviewed complete marked target
presentation, all seven local index-three claims (including the square at
the double root), retained/missing distinctions, and complete residue and
infinity ledgers remain unchanged. If descent is established, apply both
(CT) and (SF) before using target-action controls. Neither the target braid
identity nor a nontrivial target action alone supplies the source adapter.

**Strongest next discriminator:** derive the joint source filling subgroup
from the actual polynomial factors of the pullbacks of the *complete*
nonproper divisor, with common based access paths, and either obtain a
nonzero quotient character after all allowable fixed meridians are killed
or prove the full quotient trivial. A nonzero character is already enough
to reject an exact candidate; vanishing abelianization is not enough to
prove (SF). For a universal exclusion this must be uniform in every allowed
actual action, rather than another finite action census.

**Why the next action changes:** target representations must now meet two
source-global conditions before they can serve as hostile controls for a
source theorem. The known degree-216 example remains valid only for its
reviewed target-group claim; it cannot dispose of these new implications.
This does not justify restarting the target-group census.

**Cross-profile transfer:** the theorem for `K o F` applies to every actual
polynomial pencil whose target critical locus is finite, in either m=7 or
m=9. In particular it applies to any target linear coordinate. Condition
(SF) needs no pencil. This is a necessary-condition transfer, not an m=7
exclusion and not a transport of the m=9 cubic equations to another source.

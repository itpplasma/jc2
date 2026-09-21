# Fresh vertical proof audit: generic ordinary graph-dual unions

VERDICT: REPAIR (scoped; central exclusion is valid after two explicit
source-text repairs below).

## Freeze and scope

Candidate reviewed: `/tmp/codex-generic-union-exclusion.md`, SHA-256
`7b073d0267d0eaef23cf5d678eb00efe3169dc7b4a42be84f372b3954167cca7`.
The preceding diagonal-removal review is
`/tmp/luna-review-generic-union-root-product.md`, SHA-256
`782f15915a20027fbbce8e6afb8cdb47590966f9cdcc1d8f6b733d6295431af7`.
The frozen research checkout is `fb905c64cfc23f919d5ac600d63f9a67a849a3bd`;
the earlier repair base is `783d36cd3b7cb1f2e4272cdec5853f6043210aab`.

Reviewed source blobs at `fb905c64` include:

- C122 directional line lemma: `1b68d4abd6fbe0f9695fd0862ff766668c1bc395`;
- C79 all-ordinary marked family: `5cd6dae8c9cf61e620639a599f54bb2e0fe02ac1`;
- C82 review: `ca642812dd05fa6ea7dadfa6bd39a99336c32971`;
- C86/C89 intersection ledger/review:
  `efa1c2ba28152158c3543e7377b294d95ba3f87c` /
  `d7da054cd20134c1d42097da293a60ff19840b88`;
- C140/C141 total-kernel theorem/review:
  `c43fafc1e6326fdb7309f0bc28a842a53a30bc76` /
  `d18fe4884854ae79b87a12c396c188ccc23aacd0`.

Scope is exactly `n>=4`, `h>=2`, monic degree-`n` graph-dual components,
ordinary cusps/nodes, `f_i''` squarefree, degree-((n-1)) pair differences,
maximal transverse smooth mutual intersections, and no triple or intrinsic-
singularity collisions.  No vertical-translate/lower-difference stratum,
peripheral product, higher-degree, or unrestricted JC2 claim is reviewed.

## First bad bridge and repair

The first compressed bridge is candidate lines 64--75: the assertion that the
selected member is outside C122's directional bad divisor needs the exact
generic (t)-degree and the no-escape argument written out.  It is repairable
under the stated hypotheses; no new hypothesis is needed.

Fix λ=β/α with α nonzero and use

    u=α l,  v=t+β l,  t=v-λ u.

For one component, the line resultant/discriminant is degree `n` in `l`.
Equivalently, on the normalization its equations are

    T_i(x)=(x+λ)f_i'(x)-f_i(x)=t,
    l=-f_i'(x)/α.

`T_i` has degree `n` with fixed leading coefficient `n-1`, and the `l`
leading coefficient of the component discriminant is a fixed nonzero multiple
of `α^n`.  Thus the product has exact monic degree `hn` in `l`; the excluded
direction `α=0` is the one with only `n-1` roots per component.  This is the
requested `hn`, not vertical `h(n-1)`, count, and prevents affine `l` roots
escaping to infinity.

For completeness, the reduced discriminant support in the transverse
parameter `t` has generic degree

    N = h*((n-2)*(n-3)/2 + (n-2) + 1)
        + binom(h,2)*(n*(n-2)+(n-1)).

Indeed, each ordinary component contributes its
`(n-2)(n-3)/2` nodes, `n-2` cusps, and one smooth tangency for generic
`λ`; each pair contributes exactly
`n(n-2)+(n-1)` finite mutual intersections by C86/C89.  A generic `λ`
separates all these values, as well as all component/pair events.  The
assumed transverse/no-triple locus makes every event a distinct affine root.
The component critical polynomial has fixed leading term, and C86's
normalization pullback has nonzero leading term while
`deg(f_i-f_j)=n-1`; hence no one of these events escapes to `t=infinity`.
The selected member therefore has exactly `N` distinct finite roots, so the
generic leading coefficient of the reduced `t`-discriminant is nonzero there.
This is the precise C122 `S`-avoidance argument missing from the compressed
paragraph.  Calling these objects “resultants” is harmless after replacing
that word by “component discriminants/parametric resultants.”

## Universal product and diagonal removal

The algebraic change `Q_i=f_i+uz+v` is invertible and identifies

    Y ~= (UConf_n(C))^h x C^2,

with the literal tuple root map and component meridians in their respective
factors.  Hence `pi_1(Y)=B_n^h`.  Equality of two embedded graph-dual images
must be read on a dense generic smooth set: the tangent slope
`dv/du=-t` recovers the same parameter there, giving
`f_i'=f_j'` and `f_i=f_j` as polynomial functions, not merely at one point.
Thus the equal-image locus is exactly `f_i=f_j`, a linear codimension-`n`
diagonal.

After deleting the union `Delta` of these diagonals from both `Z=Poly_n^h`
and `Y`, the removed sets have complex codimension `n>=4`.  General position
for loops and filling discs gives

    pi_1(Z^o)=1,       pi_1(Y^o)=pi_1(Y)=B_n^h.

The same codimension argument preserves the factor meridian marking.  C122
is applicable over the smooth simply connected quasi-affine base `Z^o`: its
proof uses base simple connectedness, meridian normal generation, connected
vertical divisor opens, and the monic outer `l` section, not affineness of the
base.  The distinct irreducible graph-dual components imply that no whole
`t`-line lies in the reduced `l`-discriminant.  The repaired degree/event
paragraph above puts the specified member outside its bad divisor.  Therefore
the fixed complement has the marked isomorphism

    pi_1(C^2 minus union_i D_i) ~= product_i B_n.

## Intrinsic node marking and source composition

For `n>=4`, each ordinary degree-`n` graph dual has
`(n-2)(n-3)/2 >= 1` intrinsic ordinary nodes.  At one such node of `D_i`,
the literal polynomial `f_i+uz+v` has two distinct double roots.  Small
branch meridians exchange the two disjoint root pairs, hence are simultaneously
conjugate in the `i`-th factor to `(sigma_1,sigma_3)`; all other tuple factors
are trivial because no other component passes through the node.  This is the
actual root-local marking required by C140, not an abstract pair shortcut.

C140--C141 then gives transitivity of `K=ker(nu)` on the source sheets, but
only with its reviewed actual-source C4 condition: the point stabilizer is
normally generated by retained target-meridian lifts.  The universal basic
source review derives C4 for every actual affine Keller source (review blob
`d0d4c37fd334350640eb5e5ce26c85e05f86ead0`; the reviewed packet hash is
`28ae0218c966344d526db25b4c24a152fbd9966a926069b2a40bcf011b2aa322`).
The candidate must explicitly cite this import; “any hypothetical actual
Keller source” alone hides a load-bearing premise.  This is documentation of
an already reviewed necessary source condition, not an added theorem
hypothesis.

With that sentence inserted, `nu` is the marked tuple-root isomorphism, so
`K=1`; C140 transitivity forces the sheet set to be a singleton.  Every
generic degree `mu>1` actual Keller source is therefore excluded in the
stated union locus.  No H*, peripheral saturation, Euler descent, or
retained-set equality is used.

## Conditional suffix and reopening

After inserting the explicit `N`/no-escape paragraph and the C4 source import,
the candidate is PASS for the exact scope above.  The diagonal repair is
correct, the `hn` direction is the right one, and the node-to-C140 composition
is faithful.  Reopen if the tuple map is only surjective, if an intrinsic node
meets another component, if C4 is withdrawn for the actual source, or if a
lower-difference/vertical/tangent/triple stratum is silently included.

No repository or authoritative research file was edited.

## Addendum: repaired source v2

Repaired candidate: `/tmp/codex-generic-union-exclusion-v2.md`, SHA-256
`bca57de614c94346690d5dd84d43b1acb80694096d2e08f77a55e779c98727d9`.

The v2 repair explicitly gives the reduced transverse bifurcation degree

    N=h*((n-2)(n-3)/2+(n-2)+1)
      +binom(h,2)*(n(n-2)+(n-1)),

identifies the one generic smooth tangency per component from the tangent
slope `-t`, and states that the maximal pair counts and fixed ordinary
infinity types exhaust the finite events, so no event escapes.  It also
explicitly imports the reviewed universal actual-source C4 theorem before
using C140--141.  These are the two repairs requested above; the source
contract is universal for actual affine Keller sources and adds no theorem
hypothesis.

UPDATED VERDICT: PASS (scoped).  The marked product isomorphism and actual
intrinsic-node marking now compose with C140--141 to force the total
tuple-root kernel to be transitive; its independently proved injectivity
makes it trivial, hence excludes every `mu>1` source in the exact stated
`n>=4, h>=2` maximal-intersection ordinary locus.  No peripheral or JC2
promotion is made.

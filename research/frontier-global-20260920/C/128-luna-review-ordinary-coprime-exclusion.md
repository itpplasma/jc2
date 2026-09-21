# Independent audit: ordinary coprime sector composition

VERDICT: REPAIR

The non-graph-dual composition is mathematically sound conditional on the
named directional member repair and the clean universal-space packet.  The
graph-dual algebra is also correct.  One load-bearing exception must be
stated with its exact input: C/84--85 starts at `r>=3` (`n>=4`), so the
`r=2` cusp cannot be attributed to that review or to the author-level B3
packet.  It is excluded by the separately recorded theorem-level Chau
1999 result for a complete nonproper curve homeomorphic to `C`.  The older
universal-review path in the composition is stale; the clean packet below is
the exact replacement.

## REVIEWED SCOPE

- `/tmp/codex-ordinary-coprime-exclusion.md`, SHA-256
  `92ca782aacea384cd9a52356e7d56033f367d8880f18f68718991cfd7370a801`.
- `/tmp/codex-universal-affine-cusp-groups.md`, SHA-256
  `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`.
- `/tmp/codex-directional-member-repair.md`, SHA-256
  `e527f1a0f382c4b8e76c952c7e7becc57140945930964a18e95e582b34b23f1c`.
  This remains a named conditional dependency, as requested; it has not been
  silently promoted here.
- Research inputs read through immutable commit
  `62b4856d72efc1c272d82b0ad31f078727e33656`.
  The exact frozen C/84 and C/85 hashes are respectively
  `ccc81e2945c81aebe672346620dc44f3450597adda799b0e0d0cca8efad68bc3` and
  `7a9aff45e6b0fc2d0e24319c3459c985ab8f5d225bc8e10d17001bc20f4061be`.
- Frozen literature statement registry SHA-256
  `d9d1a0024018d2d0026e89759144a835440ec7cab0779814de8319d0147dea37`;
  the relevant entry is `AUDIT-CHAU99-VIT-T11` (Chau 1999, Theorem 1.1).

## FIRST BAD BRIDGE

The first unsupported literal bridge is the sentence that the “reviewed
complete torus-knot/link-sector exclusion” handles the graph-dual exception
when `r=2`.  Frozen C/84--85 explicitly has `n>=4`, hence `r=n-1>=3`.
The frozen torsion/08 B3 argument is author-level and finite/all-degree
claims there are not the independent review being consumed.

Exact repair: if `r=2`, the relation below makes the transformed divisor a
cuspidal cubic, hence a curve homeomorphic to `C`.  Apply the recorded Chau
1999 Theorem 1.1: for a polynomial Keller map, the restriction over the
complement of a complete nonproper locus homeomorphic to `C` is an
unbranched covering and the map is bijective.  Thus this case is excluded
for generic degree greater than one.  Do not cite C/84--85 or the B3 packet
as the reason for this `r=2` step.

The composition also names
`/tmp/luna-review-universal-cusp-groups.md` and its old review as the
universal input.  That is a stale path for this composition.  Use the clean
packet `/tmp/codex-universal-affine-cusp-groups.md` above; it gives the exact
`Z(w,a,b)` and `Y` used by the directional repair and explicitly avoids the
false old member-wise quantifier.

## EVIDENCE

### 1. Exact equality of the two universal affine spaces

The clean packet fixes `w,a,b` with degrees `c,r-1-c,s-1-c`, leading
coefficients `1,r,s`, integrates to zero-constant `p_0,q_0`, and defines

    Y = { (z,u,v) : Res_x(p_0(x)-u, q_0(x)-v) != 0 }.

The directional repair uses the same coefficient data and the same two
translation constants.  For a target direction `(alpha,beta)` with
`alpha != 0`, put `lambda=beta/alpha`, `u=alpha*l`, and
`t=v-lambda*u`.  Then

    Res_x(p_0-u,q_0-v)
      = Res_x(p_0-alpha*l, q_0-lambda*p_0-t)

up to the harmless resultant sign/leading scalar.  Since `s>r`, the shear
`q_0 -> q_0-lambda*p_0` preserves the fixed leading coefficient of `b`.
Thus the directional `F(z,t,l)` is the same universal incidence divisor in
an invertible affine target coordinate system, not a different quotient
space.

### 2. Universal group input is sufficient and correctly scoped

The clean packet's corrected fibre lemma only uses a parameter subspace that
contains a whole fibre over a point off the reduced bifurcation support.  Its
line-arrangement witness gives a quotient of `Z^r`, and irreducibility of the
resultant support gives `H_1=Z`; hence

    pi_1(Y^(r,s,c)) = Z

for every cell except `s=r+1,c=r-1`.  This is a universal-space statement,
not a claim that every physical member surjects.  The old false member-wise
Lemma S is not used below.  The Hattori input is the primary theorem and
general-position definition recorded in the clean packet.

### 3. Actual member lies in the same cell

For coprime degrees, the normalization field degree
`[C(t):C(p,q)]` divides both `r` and `s`, so it is one.  An ordinary cusp
contributes one simple common zero to `gcd(p',q')`; a node contributes none.
Therefore, for `c` ordinary cusps,

    w=gcd(p',q') is squarefree of degree c,
    p'=w*a, q'=w*b, gcd(a,b)=1.

Independent nonzero target scalings make the leading coefficients `r,s`
without changing the complement or Keller property.  The actual curve is
therefore a point of the exact `Y^(r,s,c)` coefficient space, not merely a
sampled closure.  The gcd/open ordinary conditions are not imposed on the
universal space and need not be used in its group computation.

### 4. Directional member bridge, kept conditional

For `alpha != 0`, `q_0-lambda*p_0` has fixed degree `s`, and the resultant
is monic after normalization in the fibre coordinate `l`.  The reduced
discriminant support has no whole `t`-line: birationality leaves only finitely
many self-intersection values, while the degree-`s` projection has finitely
many critical values.  The affine quotient base is simply connected, and
monicity prevents puncture escape at infinity.

For an ordinary member, with
`delta=(r-1)(s-1)/2`, a generic `lambda` avoids singular-point pairs,
tangent/singular coincidences, bitangents, and repeated tangencies.  The
event values are then distinct and their number is exactly

    (delta-c) nodes + c cusps + (s-1-c) smooth tangencies.

The fixed coprime infinity pair and `alpha != 0` exclude an event at infinity.
Consequently the member coefficient point is outside the line lemma's
leading-coefficient/discriminant bad locus, so the directional inclusion

    (A^2 minus actual member) -> Y^(r,s,c)

is an isomorphism on fundamental groups.  This is precisely the separate
directional repair, and this audit does not promote it before its fresh
review verdict.

### 5. Non-graph cells imply the actual Keller contradiction

If `(s,c) != (r+1,r-1)`, the universal group input and the conditional
directional bridge give `pi_1(A^2 minus D)=Z`.  If `D` were the complete
nonproper set of a polynomial Keller map of generic degree `mu>1`, the
reviewed abelian-complement theorem applies to this actual complete divisor:
an abelian target complement forces `mu=1`.  The composition uses no
generic-member-to-special-member inference and no fixed-`b` conclusion.

### 6. Graph-dual algebra is exact

When `s=r+1,c=r-1`, `a` is constant and `b` is linear, so

    q'=(lambda*t+nu)*p',    lambda != 0.

Choose `f'=-p`.  Integration gives
`q=(lambda*t+nu)p+lambda*f+constant`; therefore the invertible affine target
change

    U=u,
    V=-(v-nu*u)/lambda + constant

sends the parametrization to

    (U,V)=(-f'(t), t*f'(t)-f(t)).

Its determinant is `-1/lambda`, so it preserves Keller status, generic
degree, completeness of the nonproper set, and the marked complement up to
the induced affine isomorphism.  Since `deg(f)=r+1` and `f''=-p'` has
`r-1` simple zeros, the ordinary hypothesis gives the squarefree all-ordinary
graph-dual scope required by C/84--85 when `r>=3`.

### 7. Graph-dual exclusion by dimension

For `r>=3`, C/84--85 excludes exactly this squarefree all-ordinary graph-dual
family under the reviewed retained-normal-generation condition C4, which an
actual Keller complete-cover source supplies.  The target affine change above
transports the source to the C/84 normal form.  No claim is made for
nonsquarefree or nonordinary graph-dual degenerations.

For `r=2`, `f` is cubic and the transformed curve is the ordinary cuspidal
cubic, homeomorphic to `C`.  The exact Chau 1999 input is the correct
all-degree exclusion for a complete nonproper locus; this is independent of
the author-level B3 finite/index computations.

## CONDITIONAL SUFFIX THAT SURVIVES

After the exact Chau citation is inserted and the directional repair receives
its separate verdict, the composition proves the stated ordinary coprime
sector: every non-graph ordinary member has cyclic complement and is excluded
as a complete nonproper Keller divisor; the graph-dual members are excluded
by C/84--85 for `r>=3` and Chau for `r=2`.

## NON-CLAIMS

- No claim for nonordinary or coincidence strata, noncoprime degrees,
  non-birational parametrizations, reducible nonproper sets, or members on a
  directional bad locus.
- No use of the old member-wise Lemma S, no deduction about every fixed
  `b`-slice from a global group, and no promotion of the directional repair
  before its own review.
- No unrestricted JC2 conclusion.

## REOPENING CONDITION

Replace the stale universal citation by the clean packet, state the
`alpha != 0` directional bridge with its reduced-support/no-escape and exact
event-count hypotheses, and cite Chau 1999 explicitly for the `r=2` cusp.
Then recheck the final chain after the separate directional review; no other
mathematical gap was found in the ordinary-coprime composition.

## V2 REPAIR VERIFICATION (SCOPED)

The repaired composition is now recorded at
`/tmp/codex-ordinary-coprime-exclusion-v2.md`, SHA-256
`34d86488b948520e898eeef57e0e49751348f6d5f85274be85e651a76864d3ce`.
It replaces the stale universal citation by the clean exact packet
`/tmp/codex-universal-affine-cusp-groups.md` (SHA-256
`766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`),
whose `Z(w,a,b)` and resultant `Y` are the same coefficient space used by
the directional adapter.  The affine substitution
`(u,v)=(alpha*l,t+lambda*alpha*l)` with `alpha != 0` verifies this identity.

The graph-dual calculation is explicit: `q'=(lambda*t+nu)p'`, `f'=-p`,
`q=(lambda*t+nu)p+lambda*f+C`, and
`V=-(v-nu*u-C)/lambda` has determinant `-1/lambda`.  For `r=2` the image
is a cuspidal cubic homeomorphic to `C`; the repaired composition now cites
the precise frozen registry entry `AUDIT-CHAU99-VIT-T11` (Chau 1999,
Theorem 1.1), rather than C/84--85 or the author-level B3 computations.
The directional repair remains explicitly conditional and was not promoted
by this verification.

## FINAL DEPENDENCY-COMPOSITION VERDICT (SCOPED)

The directional dependency is now independently reviewed PASS in
`/tmp/luna-review-directional-member-repair.md`, SHA-256
`3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345`,
against source v2
`/tmp/codex-directional-member-repair-v2.md`, SHA-256
`ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528`.
Its two wording repairs are present in that source: the bundle is explicitly
`U^o -> Z minus S`, and the finite-bitangent argument uses the characteristic-
zero field calculation.  The independent review finds no unsupported bridge
in the directional adapter's stated ordinary-coprime scope.

The universal dependency is independently reviewed PASS in
`/tmp/luna-review-universal-cusp-repair.md`, SHA-256
`2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0`,
with the standalone source hash `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`.
Its scope is the full affine `Y(w,a,b)` incidence space only; the composition
uses no old member-wise Lemma S quantifier.  The exact v2 composition audited
above is `/tmp/codex-ordinary-coprime-exclusion-v2.md`, SHA-256
`34d86488b948520e898eeef57e0e49751348f6d5f85274be85e651a76864d3ce`.

FINAL VERDICT: PASS (SCOPED).  With these reviewed dependencies, the repaired
composition has no remaining unsupported implication in the ordinary,
coprime, complete-divisor claim: non-graph cells transfer the universal
`Z` group to the actual member and invoke the reviewed abelian-complement
consumer; graph duals are handled by C/84--85 for `r>=3` and by the precise
Chau `AUDIT-CHAU99-VIT-T11` theorem for `r=2`.  This does not promote source
state and does not enlarge any of the non-claims above.

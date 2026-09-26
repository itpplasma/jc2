# Fresh independent review: row-8c connector-orbit join

## Frozen inputs

- Base commit: `7e771a3bb2d6b3e99b7909bad40830cfdc673d8c`.
- Candidate `result.md`, SHA-256:
  `c2b73950d65887462af452169cf82f5cbbda75587f07316758081cc2a766cbc6`.
- Candidate patch SHA-256:
  `af4dad8488fa7c54f10fa09ad684cfbe391a09bead89782b0a44f4c856e0dc4b`.
- Checker SHA-256:
  `e79d751ae1309e74621ae978cb63efed55fb2629a8daff06d866abd31c63e599`.
- Freeze and source manifest are the files at the pinned base; the manifest
  SHA-256 is `560dc5d96cc005067824629904caa0c469758b05a9f830e4849eafd13b5a16ac`.
- Reviewed dependencies read: G18 subset continuation and review; row-8c
  connector-frame result; split actual-source adapter; odd-orbit parity
  theorem and its independent review.

## Verdict

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

**REVIEWED CLAIM:** The displayed permutations give an exact transitive
seven-sheet action of the local `T(2,7)` cusp group. One meridian has three
orbits, cycle type `(3)(3)(1)`, and the other conjugate meridian joins those
orbits. The selected one-meridian budget is saturated at
`b(S)-1=u+K_S=2` for the stated `mu=7,u=0,w=6,Delta=0` profile. Nevertheless,
the full transitive action has odd-orbit parity defect two, so it is rejected
by the reviewed one-cusp actual-normalizer link condition. It is therefore a
valid abstract obstruction to inferring source compatibility from the
listed orbit/cost data alone.

This is **not** an actual Keller-source countermodel, does not establish that
the minimal budget profile is realized by a Keller pair, and does not exclude
all affordable augmented frames or all row-8c sources.

**FIRST UNSUPPORTED BRIDGE:** None in the exact displayed-action calculation
or its conditional parity rejection. The broader degree-seven classification
lemma stated as the next target is not proved by this packet; the finite scan
is corroboration only. Applying the local-link conclusion requires the
reviewed contract: this action must be the connected local sheet orbit over
one full cusp branch, with no omitted active local branch.

## Independent reconstruction

Use the stated right-action convention (apply the left factor first). Direct
permutation multiplication gives

```text
a = (1 2 3)(4 5 6),    b = (2 4 7)(3 5 6)
c = ab = (1 4 6 7 2 5 3),    order(c)=7
```

Consequently `c^7=1`, so the central element `h=c^7` has seven singleton
blocks; these blocks are invariant under `a`, `c`, and `x=c^3a`. The cusp
relation is `c^3a=bc^3`, equivalently `b=c^3ac^-3`. The cycle lists are

```text
a: (1 2 3)(4 5 6)(7)       z(a)=3
b: (1)(2 4 7)(3 5 6)
c: (1 4 6 7 2 5 3)         z(c)=1
x=c^3a: (1 7)(2)(3 4)(5)(6), z(x)=5
```

The `a`-orbits are `{1,2,3}`, `{4,5,6}`, `{7}`. The `b`-cycles connect
these three sets, so `<a,b>` is transitive. The selected-set cost is exactly
`b(S)-1=3-1=2`; its two nontrivial 3-cycles give `K_S=2`, and `u=0`. The
single fixed point is the minimum core `|A_*|=1+u=1`. These are precisely the
reviewed subset-bound equality values. The conjugating path `c^3` is not
silently treated as an added connector loop; the example only shows that the
abstract full cusp action can join the selected orbits while retaining those
selected-set equalities.

Since the center blocks are singletons, the reviewed odd-orbit formula yields

```text
z(x0)+1-z(a0)-z(c0) = 5+1-3-1 = 2.
```

The reviewed theorem says this value must be zero for an actual connected
odd local cusp orbit in a plane Keller normalizer under its one-cusp source
contract. Thus the displayed abstract action fails that source condition.
The implication used here is conditional and correctly applied; it does not
construct a source action.

## Dependency and checker assessment

The budget arithmetic is consistent with the cited reviewed results: in the
same-image case the split contribution forces `mu>=7+u`; at equality,
`u=0`, the single active component has `w=6`, `Delta=0`, and no extra
positive-index contribution fits. The distinct-image lower bound `mu>=9+u`
is only used to distinguish that case. These facts identify the lowest
abstract profile; they do not prove source realization.

Replayed the frozen checker with
`timeout 120 python3 research/coord-20260924/row8c-connector-orbit-join/check.py`;
it exited zero. It verifies the explicit relation, conjugacy, cycle types,
selected and full orbits using BFS and union-find, and the parity defect. Its
280-candidate scan fixes `a` by conjugacy, checks `k` through a full product
order period, and finds 36 relation hits, all with product order seven and
defect two. This bounded scan is not used as proof of the all-`n` or even the
full degree-seven classification statement.

## Scope preserved

The packet validly narrows the abstract connector/cost question: those
necessary cost equalities and a transitive cusp-group join do not by
themselves ensure compatibility with the actual plane-normalizer link. The
precise surviving work is the unproved classification target and source
admission for this or any other connector profile. No inference to an actual
Keller counterexample, a general row-8c exclusion, Q54 admission, or JC2
resolution is supported.

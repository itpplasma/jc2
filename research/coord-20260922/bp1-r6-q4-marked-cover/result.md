# Q4 degree-nine marked-cover check: first global gap

**Result:** the tacnode and other local branch constraints pass an exact
degree-nine permutation compatibility check. This supplies no global cover.
The first unresolved bridge is the full affine-complement Zariski–van Kampen
presentation, whose actual connector-conjugated braid relators have not been
computed. No conclusion about existence or nonexistence of a transitive
degree-nine action follows.

## Frozen inputs and scope

- Worktree base: `ac36b41d138a18c1bd7b271cf16a739c26e01915`.
- Q4 source proof SHA-256: `c2cfa9f567adc4aa95da10eab73e3554a18d45a78e482f88013b4fe09375776d`.
- Q4 independent review SHA-256: `17a728a6f42ce3519ecd6342965d32ec8300099b541929e6caca235513ece1c4`.
- The reviewed Q4 result covers all eleven embeddings of the degree-11 orbit:
  two ordinary cusps, eight nodes, one ordinary tacnode, no triple point, and
  the nonnegative hypothetical `I=2`, `(a,f)=(2,1)+(2,1)`, `mu=9` scalar
  ledger. It does not realize actual missing primes or a global cover.

The source-count ledger gives generic branch meridian type
`2^2 1^5`: each of the two index-two primes contributes a transposition, and
the other five sheets are retained. At a node or tacnode, branch separation
requires the moved supports for the two local target branches to be disjoint.

## Exact local compatibility witness

In `S_9`, let

```text
alpha = (1 2)(3 4),   beta = (5 6)(7 8),
gamma = (1 5)(2 6)(3 7)(4 8).
```

Both branch meridians have type `2^2 1^5`; their moved supports are disjoint,
each has size four, and sheet 9 is retained on both. They commute, as required
at a node. They are conjugate by `gamma`, so irreducible-component meridian
conjugacy alone gives no contradiction. The node/tacnode local orbit partition
is `2+2+2+2+1`, matching `n_y=1`. The local tacnode has two-point braid
`sigma^4`; the Artin action
`sigma(a,b)=(aba^{-1},a)` exchanges this commuting pair, and `sigma^4` fixes
it. At either cusp the local `B_3` relation `aba=bab` is satisfied by assigning
the local fibre meridians `(1 2)(4 5)` and `(2 3)(5 6)`. They act on two
three-sheet missing orbits and three retained singleton orbits, matching the
reviewed cusp count `n_y=3`; they satisfy `aba=bab` and are conjugate. The
checker verifies these identities exactly, reusing the node pair at all eight
nodes.

Run:

```sh
python3 research/coord-20260922/bp1-r6-q4-marked-cover/tacnode_common_frame.py
```

The resulting local permutation subgroup is not transitive: it fixes sheet 9.
That is permitted for a local group. A global transitive action would need the
remaining global monodromy to connect that sheet. The witness uses a common
label frame for each local branch pair; it does not claim the source's actual
connector paths identify these local frames in this way.

## First missing global relation

The projection in the reviewed curve model has twelve distinct critical
`x`-values: the fold, two cusp values, eight node values, and the tacnode
value. For a base fibre with four meridians `g_i`, the full affine complement
requires the actual connector-conjugated Zariski–van Kampen relations

```text
g_i = beta_j(g_i),   i=1,...,4,   j=1,...,12,
```

where `beta_j` are the braids along the chosen geometric basis. The first
missing relation is the tacnode relator `g_i = beta_tac(g_i)`: its local braid
is `sigma^4`, but the actual base-fibre-to-tacnode connector conjugator is not
known. The other eleven braids are also absent. None of the global `beta_j` or
relators has been produced, so there is not yet a global representation to
test for transitivity or compatibility with the actual source labels.

I ran the reused bb7 exact stage 1 at the real Q4 root
`11.8539415175582`, with a 120-second timeout. It timed out with exit 124 and
no buffered output. One instrumented run narrowed the first expensive step:
the exact degree-11 polynomial, number field, and implicit resultant were
ready in `0.033` seconds; the process then spent the full bound before
completing Sage's algebraic-closure coefficient conversion and producing the
discriminant-point configuration. No braid segment began. Reproduction script
and its compact log are `stage1_q4_instrumented.sage` and
`stage1_q4_instrumented.log`. This is one exact embedding only and gives no
all-eleven conclusion.

## Controls and route boundary

- bb5's reviewed `pi_1 = Z` theorem excludes parameters outside its explicit
  exceptional set `E`; Q4 is one of the exceptional factors and is outside
  that theorem's scope.
- bb7's Galois-transport argument was reviewed, but its computed Q2 verdict
  covers Q2 only. Its proof marks Q4 uncomputed. No Q4 finite-quotient result
  is inferred here.
- The hostile Q3 source filter uses its finite triple point to obtain a
  negative retained count. Q4 has no triple point, so that contradiction does
  not transfer. The reviewed `I=2` scalar control already permits `c=2` for
  two isolated cusps and smooth double points; the Q4 tacnode has two smooth
  branches and contributes no extra term to that ledger.

**First gap returned:** obtain the actual Q4 basepoint-to-critical-value
braids (or an exact relation among them that contradicts the required
degree-nine source action). Until then the complete-complement admission
question remains OPEN. No graph, PLAN, registry, or ledger state was changed.

# Independent Luna Max review — Q4 local marked-cover check

## Freeze

- Review base: `ac36b41d138a18c1bd7b271cf16a739c26e01915`; `origin/main`
  matched at review time.
- The packet is untracked and has no tracked worktree patch.  Its frozen
  `SHA256SUMS` digest is
  `760ea3cd64ad101b1cdc25a18ddb3646a3c6b151eef38dd4aa01a8cf72fd32c3`;
  `sha256sum -c SHA256SUMS` passed every listed entry.
- The listed Q4 source-filter proof and review are included in that freeze.

## Verdict

**PASS-WITH-SCOPE.**  The stated degree-nine *local* compatibility witness is
correct.  It verifies the cusp, node, tacnode, cycle-type, conjugacy, and local
orbit conditions.  It supplies no representation of the complete affine
complement and no marked Keller source.

**FIRST BAD BRIDGE:** extending a local common-label tuple in `S_9` to a
homomorphism of the complete affine-complement group by treating the local
`B3`, commutator, and `sigma^4` identities as the actual
connector-conjugated Zariski–van Kampen relators.  The packet does not compute
those connectors or relators.  This is the first unsupported extension; it is
not a defect in the packet's explicitly local claim.

## Independent permutation reconstruction

I represented permutations as pointwise maps on `{1,...,9}`, built from
cycle notation, and checked equations directly (including inverses and orbit
search), independently of `tacnode_common_frame.py`.

- Node/tacnode frame:
  `a=(1 2)(3 4)`, `b=(5 6)(7 8)`, and
  `g=(1 5)(2 6)(3 7)(4 8)`.
  Both meridians have type `2^2 1^5`, their moved supports are disjoint,
  `ab=ba`, and `gag^-1=b`.  The generated orbits have sizes
  `2+2+2+2+1`, with sheet 9 fixed.
- Cusp frame:
  `c=(1 2)(4 5)`, `d=(2 3)(5 6)`, and
  `h=(1 2 3)(4 5 6)`.
  Pointwise calculation gives `cdc=dcd`, `hch^-1=d`, both cycle type
  `2^2 1^5`, and generated orbit sizes `3+3+1+1+1`.  Reusing this
  checked frame at both cusps verifies both local `B3` requirements.
- For the tacnode, the Artin action is
  `T(a,b)=(aba^-1,a)`.  Since `a,b` commute, `T(a,b)=(b,a)`, hence
  `T^4(a,b)=(a,b)`.  Reusing the node pair at each of the eight nodes gives
  the required disjoint commuting pair and partition at every node.

The packet's local labels therefore establish common frames *within each
local branch pair*.  They do not establish that the actual geometric
connector paths put all cusp, node, and tacnode pairs in one global frame.
The explicit fixed sheet 9 also shows why this local subgroup is not a
transitivity test.

## Upstream and global boundary

The independently reviewed Q4 source-filter result supports the finite carrier
for all eleven embeddings: two ordinary cusps, eight ordinary nodes, one
ordinary tacnode, no finite triple point, and a nonnegative hypothetical
(I=2), two-prime scalar ledger.  That upstream review explicitly constructs
no actual primes, complete cover, or Keller source.  It is sufficient context
for the local branch counts, not a global marked-cover premise.

The packet's plain exact Zariski–van Kampen run produced no output before its
120-second timeout.  The instrumented run reached the degree-eleven field and
implicit resultant in (0.033) seconds, then timed out before discriminant
points or any braid segment was produced.  Thus no actual twelve
connector-conjugated braids, complete group presentation, transitive degree-
nine action, or all-eleven transport is available.  In particular, no Keller
source conclusion follows.

## Conditional suffix and reopening

Conditionally, if an exact Q4 Zariski–van Kampen computation supplies global
connectors whose induced action agrees with these local frames, the witness
shows that these finite local tests alone do not obstruct the carrier.  The
route can be reopened only with those actual global relators (and then an
independent transitivity/all-eleven check); a source conclusion additionally
needs the actual prime marking and cap/filling hypotheses.

## Non-claims

No global complement-group verdict, transitive cover, all-eleven marked action,
actual Keller nonproper divisor, or resolution of Q4/R6/JC2 is proved here.

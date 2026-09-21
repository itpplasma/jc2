# Independent audit: R1 fold-inclusive packet

## Freeze and provenance

Review mode: `REVIEW` / proof-audit.  The audit was run in the shared checkout
at `main` commit

```
41a2251af436807b7227b9a41a3c5834eb3d6bbe
```

The packet itself is unchanged at this revision.  It has 70 tracked files;
the sorted SHA-256 manifest of those files has digest
`7bbacf72f3548e1e561e56d734ff5ac64d06e387f84aa410dfaf500c3f1ea2c3`.
The packet's README records an older author starting/final HEAD.  The current
HEAD is the review freeze; the intervening current-main changes do not alter
the packet files.

Reviewed files: `01-target-and-bridge.md`, `02-result.md`, `README.md`, the
frozen word/GAP inputs, and the packet scripts.  The review writes only this
subdirectory.  Existing unrelated worktree changes were not touched.

## Verdict

**VERDICT: REPAIR.**

The finite Artin-word identities, the tube-frame meridian calculation, and the
wrong-frame warning are sound at their stated model scopes.  The paragraph in
2.3(a) contains a false shorthand about node values, but it has an exact
source-faithful repair: use the full projection discriminant (including node
values), choose the standard arms in its complement, and use the compact
vertical transverse tube over the lifted path.  The fresh independent review
of the inherited W1 tube model (current blob
`e6a0c2b8522e6b5f54a48fb6da76366b5765305a`) reconstructs this adapter and
checks that its extension is fold-safe.  With that repair, Theorem 2 is
**PASS WITH SCOPE** for products of geometric-basis loops and the stated
finite Zariski--van Kampen presentation.  It still does not supply the
universal fold-clean-chain producer.

### Scope table

| Claim | Audit result |
|---|---|
| Lemma F, a smooth fold group in an actual normal tube maps to `<g_0>` and `g_0` lies in every actual bad local group | **PASS WITH SCOPE**, conditional on the C/284 normal-tube hypotheses and the stated smooth branch points in the local balls |
| Fold Artin identities `(x.beta,y.beta)=(xyx^{-1},x)` | **PASS** for the frozen word files; independently replayed below |
| Fold-inclusive chain/F2 finite free-group bookkeeping | **PASS WITH SCOPE** as a computation in the frozen Artin/ZvK model; the GAP index claims were not independently replayed here because no GAP executable is exposed |
| Wrong-frame control | **PASS** as an exact `S_3` permutation control |
| Theorem 2, identifying the displayed words with actual C/284 tube groups | **REPAIR / PASS WITH SCOPE** after the full-discriminant and compact-tube repair below |
| Theorem 3 transport on strata | **AUTHOR / CONDITIONAL**; it inherits the same actual-path adapter and its stated parameter range also needs tightening |
| Individual `G=Z` and index-one exclusions | **MODEL-SCOPE ONLY** until the frozen braid presentation is independently certified as the actual complement presentation and the relevant tube adapter is proved |

## First bad bridge

The paragraph at `02-result.md:201--214` says that, along the lifted arms and
small circles, noncritical `x` implies that all fibre points are smooth points
of `C`, then declares the vertical circles a C/284 normal tube and invokes the
transport identity

```
K_t(tube) = c K_t^(j') c^{-1}.
```

The first sentence is false as written.  The same packet has already stated at
`02-result.md:148--151` that ordinary node values are **not** critical values
of `p` on the normalization.  At an ordinary node, the two normalization
points can both satisfy `p' != 0`; their common `p` value is regular for the
normalization projection while its image on `C` is singular.  Thus “`x` is
noncritical” does not imply that all points of the fibre are smooth points of
the plane curve.  The packet's U4 separates node values from the `p'` values,
but this needs to be made explicit: the geometric-basis arms and their small
loops must be chosen in the complement of the full finite discriminant,
including node values.

Over this node-avoiding compact lift, `p' != 0` gives a vertical transverse
complex line.  A uniform small radius gives an embedded circle tube, and the
relative fibrewise isotopy to the chosen oriented normal tube at the endpoints
identifies its meridians with the Artin cocycle (modulo the right meridian
power already in the local group).  This compact-tube construction is
reconstructed in the fresh W1 review cited above and is fold-safe: the fold
centre is avoided and only the half-twist loop remains.  The repair should be
stated explicitly in this packet before treating Theorem 2 as source-faithful.

The finite scripts alone would not prove this map: `fold_chain.py` and the GAP
files calculate subgroups in a free-group Zariski--van Kampen model.  The
repaired compact-tube argument is the extra source adapter; a finite quotient
or a correct permutation fingerprint by itself cannot replace it.

## What survives

### Lemma F

For a smooth fold, a sufficiently small local complement is cyclic and its
positive meridian is the fibre circle of the actual normal tube.  Pulling the
oriented circle bundle back along an interval gives an annulus, so conjugation
along any path *already in that tube* sends the local meridian to the base
meridian.  The same argument at a smooth point of a unibranch local ball puts
the base meridian in each bad local group.  Therefore, conditional on the
actual C/284 frame,

```
K_fold = <g_0>,       g_0 in K_bad,
```

and the fold consumer has zero additional retained-set deficit.  This also
correctly explains why a node cannot be substituted for a fold.

### Finite word identities and controls

The independent oracle in this directory implements the right Artin action
without importing `freegrp.py` or `fold_chain.py`.  It parses the literal DATA
assignments and checks all 23 frozen word files, 35 fold pieces, and 70 fold
identities.  It also checks the positive central meridian assumption used by
the cocycle extraction, reproduces the tube/wrong-frame group orders `(2,6)`
and the transitive wrong-frame orbit, and passes a deliberate in-memory
word-mutation negative control.  Command and output:

```
python3 -B review-luna-41a2251a/independent_oracle.py
PASS: 23 DATA files, 35 fold pieces, 70 Artin identities; central cocycle assumptions hold
PASS: independent frame control tube/wrong group orders=(2, 6), orbit=[1, 2, 3]
PASS: deliberate fold-word mutation falsifies the first fold identity
```

The packet checker was also run on the frozen nonabelian `R295` data:

```
python3 fold_chain.py R295_straight_m4_3_words.py all
```

It independently reports `(F1)` true for the fold, all five chain orders
hypertree/covered, `(F2)` true, and fibre index 1 for `H_all`; the bad-only
and bad-through fibre subgroups have rank 4 and are not full-index in
`F_5`, as the packet predicts.  This is useful finite evidence for the
fold-inclusive chain mechanism, not an actual-source certificate.

The frozen tube-word generator also produces literal words for `R295`, but
its GAP checks are finite/model checks.  No GAP binary is available in this
review environment, so no new claim is made about its reported coset tables.

## Theorem 3 and scope issues

The transport idea is plausible only after an actual isotopy theorem has been
supplied: the family must carry the chosen base, all local disks, and the
normal-tube connector paths with the same marked sheet action.  Constancy of a
braid factorization in an abstractly identified free group does not by itself
provide that marked C/284 adapter.  The packet correctly labels this part
AUTHOR in its non-claims, so it cannot currently promote the listed strata.

There is also a literal quantifier issue in 4.1.  `Lambda_{n,s,k}` is stated
for every `0 <= k <= n-1`, while the irreducibility/nonempty argument at line
379 uses `k <= s-1` (a degree-`s-1` polynomial `q'` cannot vanish at more than
`s-1` distinct roots).  The theorem should either restrict to
`0 <= k <= min(n-1,s-1)` or explicitly declare the remaining strata empty.
The later listed examples obey the restriction; this does not repair the
actual-tube gap.

## Exact repair required

The precise textual repair to Theorem 2 is to supply the following (the
inherited W1 review supplies the general compact-tube adapter; `R295` remains
the right fold-inclusive replay target):

1. Let `Delta` contain the `p'` critical values **and** all node values.  Give
   arms and local loops in `A^1_x \ Delta`, with a proof that their lifted
   compact set lies in `C^o` and that the selected local endpoints are the
   C/284 endpoints.
2. Construct an embedded disk/circle bundle around that lifted compact set in
   the actual complement, with a uniform radius/separation argument, and give
   a relative isotopy to the one fixed oriented normal tube `P` of C/284.
3. Track the endpoint meridians and the Artin cocycle through that isotopy,
   including pure-braid effects; prove the literal equality between the
   displayed `c X_t^(j') c^{-1}` and the actual tube-whiskered local image.
4. Re-run the chain-to-GAP index-one composition only after this map is
   certified.  The dirty Hurwitz controls should remain in the review because
   they show that arbitrary re-basing is not harmless.

With this adapter in hand, Lemma F plus the finite fold-chain induction gives
the claimed implication `FOLD-CLEAN-CHAIN => (EXISTS-BAD)` for the member or
stratum actually covered.  Until the node-avoidance wording is repaired in
the packet, Theorem 2 is `PASS WITH SCOPE` by the inherited review rather
than a clean proof as written.  In either case the universal fold-clean-chain
producer is still open, so H_A is not closed.

## Conditional suffix and non-claims

The following suffix survives conditionally: if a geometric basis and base
sheet satisfy the fold-inclusive chain index-one statement **and** the four
actual-path obligations above, the bad tube groups generate the required
image because fold groups collapse to the base meridian and that meridian is
already in every bad group.  The C/284--285 common-fixed-sheet contradiction
then applies.

This review does not certify a universal producer, arbitrary/non-generic fold
strata, the all-complex continuation, a Keller source, or unrestricted JC2.
Low-index finite actions and the wrong-frame control are falsification and
scope controls, not all-degree source proofs.

**FIRST BAD BRIDGE:** the unqualified sentence in Theorem 2(a) identifying
`p`-noncritical fibres with smooth points of `C`; the exact repair is to work
in the complement of the full discriminant and invoke the compact marked
vertical-to-normal-tube adapter.

**REOPENING CONDITION:** if the inherited W1 adapter is not accepted at
integration, provide a marked, node-avoiding, relative normal-tube
construction and cocycle proof for one frozen nonabelian member, followed by
an independently replayed exact presentation/index certificate.

# Independent review: `R25_GLOBAL_BRANCH_MONODROMY_CONSUMER`

20 September 2026. **REPAIR — conditional consumer interface only.** This
review audits the C0 consumer and its immediate same-map inputs. It does not
edit `PLAN.md`, `docs/proof-graph.yaml`, or any promotion/frozen state, and it
does not claim unrestricted JC2.

## Frozen packet

The worktree was clean at

```text
HEAD = origin/main = c9091447fbb65ddc26ce751feb2bc7b1b93ef32d
```

The reviewed graph inputs were frozen by these SHA-256 digests:

| input | SHA-256 |
|---|---|
| `docs/proof-graph.yaml` | `33884378eb5b1085fbeb5f0b7e930bb8a095056be60ddb5628e6d1c89703eb01` |
| `docs/history/proof-graph-r25-global.yaml` | `5a8510dccf3c422cbb950e3d1ffc8b423c914599c32c0c68472c9beb5a5d7120` |
| `13-local-finite-flat-node-saturation.md` | `396f5aef94fb1a34253a3e515f70b2727c41aa03bfdc000836694104292bd94f` |
| `14-nodal-complement-branch-forcing.md` | `b4efc9028f8bc6517c5028f37f4f412e5ce51e71c5ad59219ac407a2409190e6` |
| `15-local-jet-saturation-and-global-monodromy.md` | `7b84acb8799d7197c08c77d27c4ff449dc120ac59f23f51825769a8109fee635` |
| `16-other-component-normal-closure-transitivity.md` | `488d351a94f21c05f306542000230aa9bb5cb2583b2e8766261b1c69fe995807` |

## Replays

The named exact controls were rerun:

```text
python3 research/r25-terminal-algebraization/check_nodal_complement_control.py
  9/9 PASS
python3 research/r25-terminal-algebraization/check_node_meeting_control.py
  11/11 PASS
python3 research/r25-terminal-algebraization/check_local_artin_sheet_filter.py
  R25 local Artin sheet filter: 6 families PASS for m=1..24
python3 research/r25-terminal-algebraization/check_three_branch_infinity_filter.py
  R25 three-branch infinity filter: all 18 odd-inertia rows PASS
python3 research/r25-terminal-algebraization/check_selected_component_pullback.py
  7/7 PASS
python3 research/r25-terminal-algebraization/check_terminal_saturation.py
  97/97 PASS; terminal_verdict=OPEN
```

The checker hashes are:

```text
check_nodal_complement_control.py       d87631c6a2ccd31fb5bebb0e66f30b00c5e80d31cd541a3d871474bb2208a1c8
check_node_meeting_control.py            dad033f54cc75bcae54889568cbd08b51fca5220ca7c279ba923b8f741370a3d
check_local_artin_sheet_filter.py        edde2fa3b684a32a860d3abaabf9d151afc092e5567e2ad1f8bf2ed9312bccc3
check_three_branch_infinity_filter.py    440d8a1708e9074796160cfbd8526216bbf89ec07d6d94a72f0440ad8bfa7620
check_selected_component_pullback.py     b5d5462043bd45ceceb74796b1ce2384be0c6a3708bedcd363b428d89193373d
check_terminal_saturation.py              d0ac5a238d9e9fe93ccb30da3c5b6dcee77d1e797f86353208ff6d4f076c49fa
```

These controls check displayed algebra/permutation identities only. In
particular, `check_nodal_complement_control.py` does not prove the affine
Zariski--van Kampen calculation, and the Artin/infinity checker does not prove
that its braid model is realized by the complete same-map divisor.

## What the immediate inputs establish

1. The local finite-flat packet realizes arbitrary smooth branch germs with
   prescribed positive ramification and the stated companion intersections.
   It is a saturation control: local length gives only
   `mu >= 2(delta-1)` and no contradiction.

2. The selected nodal cubic has affine complement group `Z` at the displayed
   van-Kampen scope. Together with the actual finite-normalization support
   bound, this forces at least one additional branch component. The affine
   disjoint level-cubic control correctly prevents promoting this to a finite
   target intersection.

3. In the isolated-node branch, finite unit companion jets beyond their common
   value are locally arbitrary. The only same-map relation obtained there is
   that the two local nodal meridians differ by an element of the normal
   closure of the other components.

4. With the actual finite normalization hypotheses, note 16's group argument
   is valid: if `q:Gamma -> Z` fills the other components and
   `N_other=rho(ker q)`, the selected meridian has a fixed sheet by the strict
   support bound. Its orbit on the `N_other`-orbit set is therefore a fixed
   point of a transitive cyclic action, so `N_other` is transitive. A
   non-selected generic inertia is nonidentity but fixes a sheet, hence this
   transitive kernel image is nonabelian. The abstract `S_(2e)` model shows
   that these constraints remain jointly consistent at permutation level.

## First unsupported bridge

The graph node currently says:

```text
Use the special same-map infinity/boundary relation to force degree one
or to specify an exact constructive candidate sufficiently rigid to test.
```

No such relation, presentation, or source-boundary transport has yet been
derived. The first unsupported implication is therefore

```text
some same-map infinity/boundary relation
  => degree one, or an exact source-realizable finite candidate.
```

The existing local controls, target-only cubics, support arithmetic, and
abstract `S_(2e)` action do not supply this implication. In particular,
nonabelianity and the support inequality do not contradict the required
transport: the abstract control realizes both. Treating the filled-selected
quotient as the infinite cyclic kernel would also be invalid; the required
words are the Reidemeister--Schreier conjugates
`m_0^k m_a m_0^(-k)`.

## Exact repair to the consumer contract

The node is a legitimate open consumer after making its interface explicit:

```text
Assume an explicitly verified relation in the fundamental group of the
complete actual same-map branch divisor, together with its lift to the
actual sheet monodromy and source-boundary maps. If that relation forces
rho(ker q) to be intransitive or abelian, it contradicts note 16's
transitive/nonabelian kernel theorem and eliminates the hypothetical mu>1
case. Otherwise the output must be a complete finite branch-cycle/braid
passport plus the polynomial normalization and source-boundary constraints;
it is only a constructive candidate, not a contradiction.
```

Thus the consumer does not itself produce degree one. Degree one follows only
after the first branch of this disjunction is proved, or after every exact
candidate in the second branch is rejected by an actual source calculation.

## Verdict and boundary

```text
VERDICT: REPAIR
REVIEWED SCOPE: C0 consumer, notes 13--16, same-map monodromy interface,
  and the named finite controls above.
FIRST BAD BRIDGE: an unspecified same-map infinity relation is treated as
  though it already forces degree one or a source-realizable candidate.
CONDITIONAL SUFFIX: an actual relation yielding an intransitive/abelian
  cyclic-kernel image contradicts note 16; an exact surviving passport can
  be handed to a source reconstruction test.
NON-CLAIMS: no actual common-infinity braid has been computed; no candidate
  has been realized in C[x,y]; no degree-one theorem or JC2 result follows.
REOPENING CONDITION: derive the complete same-map Zariski--van Kampen/
  splice/Reidemeister--Schreier relation and prove its effect on the actual
  source-labelled monodromy, or supply a fully checked source realization.
```

No PLAN, proof-graph, or promotion edit was made.

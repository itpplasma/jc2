# Independent review: row-8c correction-word control

Date: 2026-09-24

## Frozen inputs and verdict

- Base: `77291e665180ccd32f81d5e533704990a0483823` (`main` at review time).
- `result.md` SHA-256: `3ed472f8689f9fa7626e36aee95dd7c432c9044d87e56772d5ffc8e62ba22f78`.
- `candidate.patch` SHA-256: `a642e678fc04fe3699c8a5419b160f26f66176ff9c97ef7358c1f063d4f51f5b`.
- Both hashes agree with `freeze.json`.

**VERDICT: PASS-WITH-SCOPE (`INDEPENDENT-PASS-WITH-SCOPE`).**

The finite presentation and permutation action validly refute the abstract
inference that a correction in the normal closure of meridians fixing a
selected cluster must itself fix that cluster. This remains true with the
stated peripheral relation, transitive action, linking vectors `(6,5)` and
`(6,6)`, and both compared elements preserving the selected cluster.

**Scope boundary:** This is an abstract group-action countermodel only. It
does not realize the group as an algebraic complement, does not satisfy or
refute the full actual-source/C/126 geometric package, does not locate a Q54
fibre word, and yields no row-8c or JC2 conclusion. The result states these
limits correctly.

## Independent algebra check

Use the ordinary rightmost-first convention for permutation products. The
assignments give

`c m c^-1 = n`, `d m d^-1 = n^-1`, and `e n e^-1 = n^-1`.

Thus the six-sheet image of

`l=(c m c^-1)(d m d^-1)n^4(e n e^-1)`

is `n n^-1 n^4 n^-1=n^3=1`. In particular `[l,m]=1` holds in the action.
The image is transitive: `m,n` act transitively on `S,T`, and `c` exchanges
the triples. Each displayed tube factor fixes `S` pointwise: the two
conjugated `m` factors have image `n` or `n^-1`, and all five `n` puncture
factors act on `T` only.

The abelian map is well-defined because the sole defining relation is a
commutator relation. It gives `L(l)=(2,5)` and `L(h)=(6,5)` for `h=l m^4`.
With `delta=c n c^-1`, we have `rho(delta)=m`, `L(delta)=(0,1)`, and
`eta=delta h` has `L(eta)=(6,6)`. Since `rho(l)=1` and `m^3=1`, the
restrictions to `S` are

`rho(h)|S=m`, `rho(delta)|S=m`, and `rho(eta)|S=m^2`.

Both `h` and `eta` preserve `S`, but their restrictions differ. Also
`eta h^-1=delta=c n c^-1` exactly, so the difference belongs to
`<<n>>`. The generator `n` fixes `S` pointwise, whereas this conjugate acts
there by the nontrivial 3-cycle `m`. Killing `n` makes the two elements equal
in the quotient; it imposes no equality on their already-defined actions
before filling. This verifies the claimed normal-closure counterexample.

The optional second-tube extension is numerically consistent as stated:
its displayed factors have images `m,m^-1,m^-1`, so its longitude image is
`1`; its linking vector is `(5,2)`, and adjoining `n^4` gives `(5,6)` and
restriction `n` on `T`. No simultaneous complement relation is supplied,
and the packet explicitly declines to infer one.

## Relation to the reviewed geometry and controls

The reviewed nodal-transport proof and its Luna review establish the
component-knot identity `rho(h_C)|S_M=rho(m_C)|S_M` under the actual Keller
source, Theorem A, and C/126 hypotheses. Their connector system proves
triviality for the specific whiskered section punctures. It does not say
that every conjugate of a meridian trivial on `S_M` is trivial there. The
packet's `c` sends `S` back to `T` under inverse transport, where `n` acts
nontrivially, accurately exhibiting the missing transported-set condition.
The review of the nodal result also leaves identification with a Q54/full-link
fibre outside scope.

The reviewed full-link control has component fibre vector `(6,5)` and common
weighted-loop vector `(6,6)` in its two-cubic Kummer example; the reviewed
fibre-adapter result likewise treats action transfer as requiring cluster
preservation and pointwise triviality of the based difference. The model
matches those numerical vectors but not those geometric carriers. The
linking match therefore demonstrates that abelian linking cannot repair the
abstract inference, while the full-link mismatch continues to forbid
silently identifying the actual component fibre with that particular
weighted loop. Neither control supplies this model's action as an actual
source action or names its `eta` as the Q54 fibre.

**First unsupported broader bridge:** identifying any actual Q54 fibre or
source-preserving correction word with the model's `eta`/`delta`, or applying
the model as a counterexample to the actual C/126 connector statements.
Those identifications are absent, and the candidate correctly leaves them
open.

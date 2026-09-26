# G10d — Surface criticality does not force a degree-one boundary map

24 September 2026. **AUTHOR-PROOF / exact scope correction; no status promotion.**

## Claim and disposition

The inference in G10c-v2 that the G10b survivor forces
`deg(P|E)=1` is not supported by the cited Le–Weber result. G10b says that
`E` lies on a one-component bamboo and that the surface morphism
`P:X_P -> P1` has no critical point on `E`. This is distinct from saying
that its restriction `P|E:E -> P1` has no critical point. A smooth surface
morphism may restrict to a ramified map on a curve.

This does not refute G10b, construct an actual Keller source, or show that
higher degree occurs in a minimal compactification of a polynomial pencil.
It identifies a missing implication in the G10c adapter and states the
minimum repair. The G10c numerical assignment with `deg(P|E)=1` remains a
permitted formal specialization and still suffices for its narrow claim that
the displayed scalar equations alone have a consistent assignment. It does
not show that degree one is necessary or that all branch assignments glue.

## Exact source statement

In Le–Weber (1994), printed p. 379, the paper distinguishes a dicritical as
non-equisingular when the restriction `phi|D` has a critical point, from
strongly non-equisingular when `phi` itself has a critical point on `D` (or
the bamboo has more than one component). The proposition proof explicitly
says it produces a critical point of `phi` itself, “not its restriction.”
The Main Theorem's degree-one obstruction applies only to a *strongly*
non-equisingular common dicritical. In G10b, `E` is not strong: its bamboo
has one component and the surface map has no critical point on it. The
strong common dicritical supplied separately by Le–Weber is `D`, not `E`.
Thus the degree-one clause places no restriction on `P|E`.

## Exact countercontrol to the disputed implication

Let `X=P1_z x P1_t`, let `phi:X -> P1_z` be projection, and let `E` be the
smooth graph of `t |-> t^2`, defined in homogeneous coordinates by
`Z U^2 = W T^2` for `z=[Z:W]`, `t=[T:U]`. Projection is a smooth morphism
everywhere, so it has no surface critical points on `E`. But
`phi|E(t)=t^2` has degree two and is ramified at `0` and `infinity`.
Therefore “no surface critical point on `E`” does not imply that the
restriction is unramified or degree one, even for a global morphism on a
smooth projective surface and a smooth rational divisor.

This is a falsifier of the logical implication, not a model of a Le–Weber
minimal compactification of a polynomial pencil and not an actual Keller
source. Polynomial-pencil geometry might supply an additional theorem, but
none is in G10b or the cited Le–Weber statement.

## Minimum repair to the G10c statement

1. Replace “the noncritical map `P|E:P1->P1` has degree one” by: “the
   surface morphism has no critical point on `E`; write
   `d_E=deg(P|E)>=1`, which is not bounded by this Le–Weber condition.”
2. Keep the full target-polar identity
   `mu = sum_{C in H_P} q_C d_P(C)`. The contribution of `E` is
   `q_E d_E`; it equals `q_E` only in the explicitly chosen specialization
   `d_E=1`. Apply the symmetric correction to `E'` in `H_Q`.
3. Label the G10c table as a **formal scalar assignment** choosing
   `d_E=d_E'=1`, not a forced profile or global realization. Preserve its
   arithmetic calculation as conditional evidence; do not use its
   degree-one sentence as a consequence of G10b.

With those edits, the table's narrow scalar-only no-go survives: its
`d_E=d_E'=1` values satisfy the stated G08 scalar equalities and Le–Weber
coefficient/degree restrictions, so those scalar restrictions alone do not
arithmetically contradict that specialization. The table remains neither a
simultaneous global surface construction nor an actual-source admission.

## Frontier record

- **Terminal target:** unrestricted plane JC2; unchanged and open.
- **Established here:** exact distinction between criticality of `phi` on a
  surface and criticality of `phi|E`; the degree-one inference is invalid
  without an added hypothesis.
- **First gap:** whether the special polynomial-pencil/minimal-model
  conditions impose a separate bound on `deg(P|E)` or a joint E/D
  obstruction. This packet proves neither.
- **Strongest countercontrol:** the smooth projection and degree-two graph
  above; it falsifies the abstract differential implication but not the
  stronger polynomial-pencil statement.
- **Checkpoint:** a valid repair of G10c must retain `d_E` in the target-polar
  sum, or prove a new source-specific lemma forcing `d_E=1`.
- **Surviving suffix:** G10b's actual-source necessary profile and G10c's
  formal scalar satisfiability at the chosen degree-one assignment; no
  conclusion about existence of a Keller source or G09 follows.

## Provenance

Read the canonical primary PDF `literature/le-weber-1994.pdf`, printed pp.
378–379; SHA256
`a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`.
Base commit: `eda429d19935a4e1aae6192c3c98057ce0e1236f`.
Inputs at that base:

- G10b result SHA256 `22be379e76a0c4d072625cd0c62411e20a535507aceb36812cb585a09db97e07`;
- G10b review SHA256 `a437201328efd12a67962f198e42b39e9ca39d88cc1adf671d248e1640102274`;
- G10c-v2 result SHA256 `29b95a0aacc5a3787777d32cfba6a9df44cf455f5cef7c1097c673debfa57a8c`;
- G10c-v2 review SHA256 `8c88f072c82db469918534a43443722db557a09b2f97fc2d98ac2fcde2b2ab74`.

This is an author audit packet only; it makes no authoritative status or
repository-plan edits. Fresh independent review is needed before changing
the status or scope of G10c-v2.

# R20 wave, 17 September 2026

Six bounded workers launched in parallel, one per live item of `PLAN.md`, plus
two audits. Each works in its own directory and writes an exact checker with an
independent oracle; none commits. The controller integrates, gates and pushes.

| Directory | Question | Item |
|---|---|---|
| `r20-compositeness/` | The top D-adic equation with all lower terms; classify `E_{s-1}` from `J(D,E)=0`; can `delta_r(P)` be composite? | 1 |
| `r20-kaliman-transfer/` | Does irreducibility of `P`'s fibres transfer to `D`, and is Kaliman compatible with the RNS normalization? | 1, 5 |
| `r20-residue-ab/` | The `A<B` Liouville coefficient `[tau^(B-A)]X`: contradiction, relation, or nothing? | 2 |
| `r20-dicritical/` | Build the limit curve at a repeated face; is it dicritical; do its degrees meet Chau's `(m r, m s)`? | 4 |
| `r20-residue-rank/` | Rank experiment on the residue pairing `Lambda_gamma(h(P) delta Q)=0` - does the rank saturate or climb? | new |
| `r20-prior-art-residue/` | Is the slope-one residue closure new, or already published? | audit |

Every worker was given the same standing controls: the identity map must stay
consistent, the rational bracket-one control has poles and must not be excluded
by a polynomiality-blind argument, and any argument that also works at `r=1` is
wrong because that is the classically reducible case.

Outcomes are integrated into `docs/proof-graph.yaml` at the scope each packet
actually reaches. A negative result - a rank that saturates, a transfer that is
blocked, a prior-art collision - is a real outcome and is recorded as such.
